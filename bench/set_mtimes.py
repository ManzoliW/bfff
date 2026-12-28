#!/usr/bin/env python3
"""Give a tree unpacked from a release tarball realistic, reproducible mtimes.

A release tarball stamps every file with the same mtime, which leaves two things
untested: fff's mtime tie-break in the fuzzy ranking and its newest-first grep order.
This simulates a checkout (files written in path order, 2000 per second) followed by
later edits to about one file in ten, at times derived from a hash of the path.

    bench/set_mtimes.py CORPUS_DIR
"""
import hashlib, os, sys

BASE = 1_760_000_000  # 2025-10-09T08:53:20Z
root = sys.argv[1]
rels = []
for d, dirs, files in os.walk(root):
    for f in files:
        rels.append(os.path.relpath(os.path.join(d, f), root).encode("utf-8", "surrogateescape"))
rels.sort()
edited = 0
for i, rel in enumerate(rels):
    h = int.from_bytes(hashlib.sha256(rel).digest()[:8], "little")
    t = BASE + i // 2000
    if h % 10 == 0:
        t = BASE + 3600 + (h >> 8) % (60 * 86400)
        edited += 1
    os.utime(os.path.join(os.fsencode(root), rel), (t, t), follow_symlinks=False)
print(f"{len(rels)} files, {edited} with a later edit time", file=sys.stderr)
