#!/usr/bin/env python3
"""Compare grep with fff's on random files, many of them binary, small and large.

fff looks for NUL bytes in every file after its scan and leaves those files out; bfff looks only in
the files with a match. fff runs as its plugins do (--product), so that this check takes place.

    bench/fuzz_grep.py FFFREF BFFF [SEED [COUNT]]
"""
import os, random, subprocess, sys, tempfile
fff, new = map(os.path.abspath, sys.argv[1:3])
seed, count = (list(map(int, sys.argv[3:])) + [1, 40][len(sys.argv) - 3:])[:2]
rng = random.Random(seed)
WORDS = [b"needle", b"Needle", b"other", b"zebra crossing", b"x=1"] + [b"filler"] * 6
SIZES = [20, 300, 4095, 4096, 4097, 16384, 70000, 262143, 262144, 262145, 524288, 900000, 2097152, 2097153, 3000000]
QUERIES = "needle\nNeedle\nzebra crossing\nother\nneedle *.rs\nabsent\nx=1 !a/\n"

def contents():
    size = rng.choice(SIZES) if rng.random() < 0.6 else rng.randint(1, 400000)
    out = bytearray()
    while len(out) < size: out += b" ".join(rng.choices(WORDS, k=rng.randint(1, 9))) + rng.choice([b"\n", b"\n", b"\r\n", b"\n\n"])
    if rng.random() < 0.5: del out[size:]
    for _ in range(rng.choice([0, 0, 0, 1, 1, 3])):
        out[min(len(out) - 1, rng.choice([0, 16384, 262144, 2097152, len(out), rng.randrange(len(out))]))] = 0
    return out

def matches(*command):
    p = subprocess.run([*command, "--queries", os.path.join(d, ".queries")], capture_output=True)
    if p.returncode: sys.exit(f"{command}: {p.stderr.decode()}")
    return [l for l in p.stdout.splitlines() if l.startswith(b"M")]

binary = found = differ = 0
for i in range(count):
    with tempfile.TemporaryDirectory() as d:
        for k in range(rng.randint(3, 14)):
            path = os.path.join(d, rng.choice(["", "a/", "b/c/"]) + f"f{k}" + rng.choice(["", "", ".txt", ".rs", ".dat", ".bin", ".zz"]))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            text = contents(); binary += 0 in text
            with open(path, "wb") as h: h.write(text)
            os.utime(path, (1700000000 + k, 1700000000 + k))
        with open(os.path.join(d, ".queries"), "w") as h: h.write(QUERIES)
        for limit in ("50", "1", "1000000"):
            want = matches(fff, "grep", d, "--limit", limit, "--product"); found += len(want)
            for how in (["--threads", "1"], ["--threads", "4"], ["--content-index"]):
                if matches(new, "grep", d, "--limit", limit, *how) != want: differ += 1; print(f"DIFFERENT: seed {seed}, folder {i}, page of {limit}, {how}")
print(f"seed {seed}: {count} folders, {binary} binary files, {found} matches, {differ} differ")
sys.exit(differ > 0 or binary == 0 or found == 0)
