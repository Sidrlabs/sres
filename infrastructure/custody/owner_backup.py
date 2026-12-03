#!/usr/bin/env python3
"""Owner-local Git-only encrypted backup and recovery candidate. No uploads."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

import commitment as c


def run(args, capture=False):
    return subprocess.run([str(x) for x in args], check=True,
                          stdout=subprocess.PIPE if capture else None).stdout


def git(repo, *args, capture=False):
    return run(["git", "-c", "core.hooksPath=/dev/null", "-C", repo, *args],
               capture=capture)


def gpg(*args, capture=False):
    return run(["gpg", "--no-options", "--no-auto-key-retrieve", *args],
               capture=capture)


def fingerprint(value):
    value = value.upper()
    if not re.fullmatch(r"[0-9A-F]{40}", value):
        raise ValueError("use an independently checked 40-hex OpenPGP fingerprint")
    return value


def refs(repo):
    raw = git(repo, "for-each-ref", "--format=%(objectname) %(refname)", capture=True)
    if not raw:
        raise ValueError("empty reference inventory")
    return raw


def head(repo):
    raw = git(repo, "symbolic-ref", "HEAD", capture=True)
    if not raw.startswith(b"refs/heads/"):
        raise ValueError("expected symbolic branch HEAD")
    return raw


def pack(target, folder, names):
    with tarfile.open(target, "x:", format=tarfile.PAX_FORMAT) as archive:
        for name in names:
            path = folder / name
            if not path.is_file() or path.is_symlink():
                raise ValueError("non-regular input")
            archive.add(path, arcname=name, recursive=False)


def unpack(source, folder, names):
    # No extractall, paths, symlinks, devices or duplicate members.
    seen = set()
    with tarfile.open(source, "r:") as archive:
        for member in archive:
            if member.name not in names or member.name in seen or not member.isfile():
                raise ValueError("unexpected archive member")
            seen.add(member.name)
            with archive.extractfile(member) as inp, (folder / member.name).open("xb") as out:
                shutil.copyfileobj(inp, out)
    if seen != set(names):
        raise ValueError("incomplete archive")


def verify_signature(anchor, signature, key):
    status = gpg("--batch", "--status-fd", "1", "--verify", signature, anchor,
                 capture=True).decode("ascii", "replace")
    entries = [line.split() for line in status.splitlines()
               if line.startswith("[GNUPG:] VALIDSIG ")]
    # VALIDSIG includes signing fingerprint and (for OpenPGP) primary fingerprint.
    bad = {"BADSIG", "ERRSIG", "EXPSIG", "EXPKEYSIG", "REVKEYSIG", "NO_PUBKEY"}
    if any(line.startswith("[GNUPG:] ") and line.split()[1] in bad
           for line in status.splitlines()):
        raise ValueError("invalid or expired signature")
    if len(entries) != 1 or len(entries[0]) != 12 or entries[0][-1] != key:
        raise ValueError("signature not bound to expected primary key")


def recover(cipher, anchor, signature, key, workspace):
    verify_signature(anchor, signature, key)
    with tempfile.TemporaryDirectory(prefix="sres-recovery-", dir=workspace) as tmp:
        tmp = Path(tmp)
        gpg("--output", tmp / "outer.tar", "--decrypt", cipher)
        unpack(tmp / "outer.tar", tmp, ("payload.tar", "opening.json"))
        if not c.verify(tmp / "payload.tar", tmp / "opening.json", anchor):
            raise ValueError("commitment mismatch")
        unpack(tmp / "payload.tar", tmp, ("repository.bundle", "refs.txt", "HEAD.txt"))
        recovered = tmp / "recovered.git"
        run(["git", "init", "--bare", recovered])
        git(recovered, "bundle", "verify", tmp / "repository.bundle")
        git(recovered, "fetch", "--no-tags", tmp / "repository.bundle", "+refs/*:refs/*")
        expected_head = (tmp / "HEAD.txt").read_bytes()
        target = expected_head.decode("utf-8").rstrip("\n")
        if not target.startswith("refs/heads/"):
            raise ValueError("invalid HEAD")
        git(recovered, "check-ref-format", target)
        git(recovered, "show-ref", "--verify", target)
        git(recovered, "symbolic-ref", "HEAD", target)
        git(recovered, "fsck", "--full", "--strict")
        if refs(recovered) != (tmp / "refs.txt").read_bytes() or head(recovered) != expected_head:
            raise ValueError("restored reference inventory mismatch")


def create(mirror, output, key, workspace):
    if output.exists() or output.is_symlink():
        raise FileExistsError("backup destination exists")
    if git(mirror, "rev-parse", "--is-bare-repository", capture=True) != b"true\n":
        raise ValueError("a local bare mirror is required")
    git(mirror, "fsck", "--full", "--strict")
    before, original_head = refs(mirror), head(mirror)
    with tempfile.TemporaryDirectory(prefix="sres-backup-", dir=workspace) as tmp:
        tmp = Path(tmp)
        (tmp / "refs.txt").write_bytes(before)
        (tmp / "HEAD.txt").write_bytes(original_head)
        git(mirror, "bundle", "create", tmp / "repository.bundle", "--all")
        git(mirror, "bundle", "verify", tmp / "repository.bundle")
        if before != refs(mirror) or original_head != head(mirror):
            raise ValueError("mirror changed while creating backup")
        pack(tmp / "payload.tar", tmp, ("repository.bundle", "refs.txt", "HEAD.txt"))
        c.seal(tmp / "payload.tar", tmp / "opening.json")
        c.anchor(tmp / "opening.json", tmp / "anchor.json")
        gpg("--local-user", key, "--armor", "--detach-sign",
            "--output", tmp / "anchor.asc", tmp / "anchor.json")
        verify_signature(tmp / "anchor.json", tmp / "anchor.asc", key)
        pack(tmp / "outer.tar", tmp, ("payload.tar", "opening.json"))
        gpg("--batch", "--trust-model", "always", "--no-encrypt-to",
            "--recipient", key, "--output", tmp / "evidence.gpg",
            "--encrypt", tmp / "outer.tar")
        recover(tmp / "evidence.gpg", tmp / "anchor.json", tmp / "anchor.asc", key, workspace)
        output.mkdir(mode=0o700)
        for name in ("evidence.gpg", "anchor.json", "anchor.asc"):
            with (tmp / name).open("rb") as inp, (output / name).open("xb") as out:
                shutil.copyfileobj(inp, out)
                out.flush()
                os.fsync(out.fileno())
        # A failure before this point is NOT a complete backup; run verify
        # again on each actual independent copy. Never overwrite existing output.


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("create", "verify"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--workspace", required=True, type=Path,
                         help="existing owner-controlled encrypted staging directory")
        cmd.add_argument("--key", required=True, type=fingerprint)
        cmd.add_argument("--encrypted-workspace-confirmed", required=True, action="store_true",
                         help="owner attestation, not a cryptographic disk check")
    make = sub.choices["create"]
    make.add_argument("--mirror", required=True, type=Path)
    make.add_argument("--output", required=True, type=Path)
    make.add_argument("--git-only-confirmed", required=True, action="store_true",
                      help="owner confirms all required evidence is in Git, no external objects")
    verify = sub.choices["verify"]
    verify.add_argument("--cipher", required=True, type=Path)
    verify.add_argument("--anchor", required=True, type=Path, help="independently retained anchor")
    verify.add_argument("--signature", required=True, type=Path)
    args = parser.parse_args()
    try:
        workspace = args.workspace.resolve(strict=True)
        if not workspace.is_dir() or workspace.stat().st_uid != os.getuid() or workspace.stat().st_mode & 0o077:
            raise ValueError("workspace must be owner-only")
        if args.command == "create":
            create(args.mirror.resolve(strict=True), args.output.absolute(), args.key, workspace)
        else:
            recover(args.cipher.resolve(strict=True), args.anchor.resolve(strict=True),
                    args.signature.resolve(strict=True), args.key, workspace)
        print("SRES_LOCAL_BACKUP_CHECK=PASS")
        return 0
    except (OSError, ValueError, subprocess.CalledProcessError, tarfile.TarError, UnicodeError):
        print("SRES_LOCAL_BACKUP_CHECK=FAIL; no acceptance", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
