#!/usr/bin/env python3
"""SRES-authored deterministic validator (does not execute upstream code).

Checks that FILE_REGISTER.tsv matches the pinned upstream tree exactly:
same path set, blob id, mode, byte size and newline count, no duplicates.
Usage: validate_file_register.py <clone-of-rocq-skills> <FILE_REGISTER.tsv> [SHA]
Exit 0 = match, 1 = mismatch.
"""
import subprocess, sys
repo, tsv = sys.argv[1], sys.argv[2]
sha = sys.argv[3] if len(sys.argv) > 3 else "11cbe8807e6e572530bd56905e65b6861ec47dd3"
tree = {}
for line in subprocess.check_output(["git", "-C", repo, "ls-tree", "-r", "-l", sha], text=True).splitlines():
    left, path = line.split("\t", 1)
    mode, typ, blob, size = left.split()
    assert typ == "blob", (path, typ)
    n = subprocess.check_output(["git", "-C", repo, "cat-file", "blob", blob]).count(b"\n")
    tree[path] = (blob, mode, size, str(n))
rows = [r.rstrip("\n").split("\t") for r in open(tsv, encoding="utf-8")]
hdr, rows = rows[0], rows[1:]
idx = {k: hdr.index(k) for k in ("path", "blob", "mode", "bytes", "lines")}
paths = [r[idx["path"]] for r in rows]
errors = []
if len(paths) != len(set(paths)):
    errors.append("duplicate paths in register")
if set(paths) != set(tree):
    errors.append(f"path sets differ: missing={sorted(set(tree)-set(paths))} extra={sorted(set(paths)-set(tree))}")
for r in rows:
    p = r[idx["path"]]
    if p in tree and (r[idx["blob"]], r[idx["mode"]], r[idx["bytes"]], r[idx["lines"]]) != tree[p]:
        errors.append(f"mismatch {p}: register={(r[idx['blob']], r[idx['mode']], r[idx['bytes']], r[idx['lines']])} tree={tree[p]}")
total = sum(int(v[2]) for v in tree.values())
print(f"sha={sha} tree_entries={len(tree)} register_rows={len(rows)} total_bytes={total} errors={len(errors)}")
for e in errors:
    print("ERROR", e)
sys.exit(1 if errors else 0)
