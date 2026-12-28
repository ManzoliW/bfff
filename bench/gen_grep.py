#!/usr/bin/env python3
"""Random plain-text grep queries sampled from a corpus's own file contents."""
import os, random, re, sys
root, paths_file, count, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
paths = [p for p in open(paths_file, encoding="utf-8", errors="replace").read().split("\n") if p]
out = []
while len(out) < count:
    p = rng.choice(paths)
    try:
        data = open(os.path.join(root, p), "rb").read(200000)
    except OSError:
        continue
    if b"\0" in data or not data: continue
    lines = [l for l in data.decode("utf-8", errors="ignore").split("\n") if l.strip()]
    if not lines: continue
    line = rng.choice(lines).strip()
    k = rng.random()
    if k < 0.4:
        toks = re.findall(r"[A-Za-z_][A-Za-z0-9_]{2,}", line)
        if not toks: continue
        q = rng.choice(toks)
    elif k < 0.7:
        n = rng.randint(2, 30); a = rng.randrange(0, max(1, len(line) - n + 1)); q = line[a:a + n].strip()
    elif k < 0.8:
        q = line[:60]
    else:
        toks = re.findall(r"\S+", line)
        q = " ".join(toks[:rng.randint(1, 3)])
    if rng.random() < 0.3: q = q.lower()
    if rng.random() < 0.1: q = q + rng.choice(["Zq", "_x9", "qq"])
    if rng.random() < 0.15:
        seg = rng.choice(p.split("/")[:-1] or ["src"]); ext = p.rsplit(".", 1)[-1] if "." in p else "c"
        if re.fullmatch(r"[A-Za-z0-9_.\-]+", seg) and re.fullmatch(r"[A-Za-z0-9_]+", ext):
            q = rng.choice(["*." + ext + " ", seg + "/ ", "!" + seg + "/ ", "!*." + ext + " "]) + q
    if not q or not q.isascii() or "\t" in q or "\r" in q or "\\n" in q or len(q) < 2: continue
    # tokens the grep parser would read as path globs are out of scope for the port
    if any(("/" in t and re.search(r"[*?\[{]", t)) or re.search(r"\{[^}]*,[^}]*[A-Za-z][^}]*\}|\{[^}]*[A-Za-z][^}]*,[^}]*\}", t) for t in q.split()): continue
    out.append(q)
print("\n".join(out))
