#!/usr/bin/env python3
"""Random fff queries built from a corpus's own paths (ASCII, no globs)."""
import random, re, sys
paths_file, count, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
paths = [p for p in open(paths_file, encoding="utf-8", errors="replace").read().split("\n")
         if p and all(32 < ord(c) < 127 or c == " " for c in p)]
alpha = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-./"
def mutate(s):
    s = list(s)
    for _ in range(rng.choice([0, 0, 0, 1, 1, 2])):
        if not s: break
        i = rng.randrange(len(s)); op = rng.random()
        if op < 0.35: del s[i]
        elif op < 0.65: s[i] = rng.choice(alpha)
        elif op < 0.85: s.insert(i, rng.choice(alpha))
        else: s[i] = s[i].swapcase()
    return "".join(s)
def word():
    p = rng.choice(paths); kind = rng.random()
    if kind < 0.35:
        toks = [t for t in re.split(r"[/._\-]", p) if t]; w = rng.choice(toks) if toks else p
    elif kind < 0.55:
        w = p.rsplit("/", 1)[-1]
    elif kind < 0.75:
        n = rng.randint(1, 24); a = rng.randrange(0, max(1, len(p) - n + 1)); w = p[a:a + n]
    elif kind < 0.9:
        segs = p.split("/"); a = rng.randrange(len(segs)); w = "/".join(segs[a:a + rng.randint(1, 3)])
    else:
        w = p
    if rng.random() < 0.3: w = w.lower()
    if rng.random() < 0.5: w = mutate(w)
    w = re.sub(r"[\s*?\[\{]", "", w)
    return w or "ab"
def constraint():
    p = rng.choice(paths); k = rng.random()
    ext = p.rsplit(".", 1)[-1] if "." in p.rsplit("/", 1)[-1] else "ts"
    segs = p.split("/")[:-1]; seg = rng.choice(segs) if segs else "src"
    if not re.fullmatch(r"[A-Za-z0-9_.\-]+", ext): ext = "c"
    if not re.fullmatch(r"[A-Za-z0-9_.\-]+", seg): seg = "src"
    if k < 0.3: return "*." + ext
    if k < 0.5: return seg + "/"
    if k < 0.6: return "/" + seg + "/"
    if k < 0.75: return "!" + seg
    if k < 0.85: return "!*." + ext
    if k < 0.92: return "!" + seg + "/"
    return rng.choice(["type:rust", "status:modified", "git:clean", "st:m"])
out = []
for _ in range(count):
    k = rng.random(); parts = []
    if k < 0.45: parts = [word()]
    elif k < 0.7: parts = [word(), word()]
    elif k < 0.8: parts = [word(), word(), word()]
    elif k < 0.9: parts = [word(), constraint()]
    elif k < 0.96: parts = [constraint(), word(), constraint()]
    else: parts = [constraint()]
    if rng.random() < 0.05: parts[-1] += rng.choice([":12", ":3:4", "(7)", ":", ":12-20"])
    rng.shuffle(parts)
    q = " ".join(parts)
    if "\t" in q or not q.isascii(): continue
    out.append(q)
print("\n".join(out))
