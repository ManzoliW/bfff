#!/usr/bin/env python3
"""Gives every file of a corpus a modification time derived from its path, so that a corpus
unpacked from an archive (one mtime for all files) exercises the ordering by mtime.
usage: mtimes.py CORPUS_DIR"""
import os, sys, zlib

root = os.path.abspath(sys.argv[1]).encode()
for folder, _, names in os.walk(root):
    rel = os.path.relpath(folder, root)
    for name in names:
        path = os.path.join(folder, name)
        if os.path.islink(path):
            continue
        # like a checkout with history: most files share their folder's last change
        h = zlib.crc32(rel + b"/" + name)
        when = 1690000000 + 7919 * (zlib.crc32(rel) % 2500 if h % 3 else h % 9000)
        os.utime(path, (when, when))
