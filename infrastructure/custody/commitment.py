#!/usr/bin/env python3
"""Candidate SRES evidence commitment helper. Offline; no GitHub or signing access."""
import argparse
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import secrets
import sys

SCHEMA = "sres-evidence-commit-v1"
DOMAIN = b"SRES-EVIDENCE-COMMIT-V1\x00"
HEX = re.compile(r"[0-9a-f]{64}\Z")


def digest(path):
    with open(path, "rb") as stream:
        h = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def read_record(path, fields):
    # These are tiny fixed-format records, not arbitrary data.
    with open(path, "rb") as stream:
        raw = stream.read(4097)
    if len(raw) > 4096:
        raise ValueError("oversized record")
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    if not isinstance(obj, dict) or set(obj) != set(fields) | {"schema"}:
        raise ValueError("wrong record fields")
    if obj["schema"] != SCHEMA:
        raise ValueError("wrong schema")
    for key in fields:
        if not isinstance(obj[key], str) or not HEX.fullmatch(obj[key]):
            raise ValueError("invalid field")
    return obj


def write_new(path, obj, mode):
    # Refuse overwrite (including symlink at destination); incomplete output
    # after interruption is invalid and must not be accepted.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    with os.fdopen(fd, "w", encoding="ascii", newline="\n") as stream:
        stream.write(json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def commitment(opening):
    return hashlib.sha256(
        DOMAIN + bytes.fromhex(opening["nonce"]) + bytes.fromhex(opening["payload_sha256"])
    ).hexdigest()


def seal(payload, opening_path):
    opening = {
        "schema": SCHEMA,
        "nonce": secrets.token_hex(32),
        "payload_sha256": digest(payload),
    }
    write_new(opening_path, opening, 0o600)


def anchor(opening_path, anchor_path):
    opening = read_record(opening_path, ("nonce", "payload_sha256"))
    write_new(anchor_path, {"schema": SCHEMA, "commitment": commitment(opening)}, 0o644)


def verify(payload, opening_path, trusted_anchor_path):
    opening = read_record(opening_path, ("nonce", "payload_sha256"))
    trusted = read_record(trusted_anchor_path, ("commitment",))
    return (
        hmac.compare_digest(digest(payload), opening["payload_sha256"])
        and hmac.compare_digest(commitment(opening), trusted["commitment"])
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command, names in [
        ("seal", ("payload", "opening")),
        ("anchor", ("opening", "anchor")),
        ("verify", ("payload", "opening", "anchor")),
    ]:
        child = sub.add_parser(command)
        for name in names:
            child.add_argument(name, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "seal":
            seal(args.payload, args.opening)
        elif args.command == "anchor":
            anchor(args.opening, args.anchor)
        elif not verify(args.payload, args.opening, args.anchor):
            print("FAIL: commitment mismatch", file=sys.stderr)
            return 1
        print("OK")
        return 0
    except (OSError, ValueError, UnicodeError, RecursionError):
        # No private paths, opening or hash in diagnostic output.
        print("FAIL: invalid input or I/O error", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
