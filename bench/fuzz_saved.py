#!/usr/bin/env python3
"""A saved content index must never change what a grep finds, whatever happened to the files since.

Makes random folders, greps each once with --indexed so that an index is saved, changes the folders
in every way that is easy to miss (same size, old times put back, files swapped, moved, linked or
unreadable, rewritten while they are indexed; damaged index files), and compares `grep --indexed` with a plain grep.

    bench/fuzz_saved.py BFFF [SEED [FOLDERS]]
"""
import concurrent.futures, os, random, shutil, subprocess, sys, tempfile, threading, time
bfff = os.path.abspath(sys.argv[1])
seed, count = (list(map(int, sys.argv[2:])) + [1, 150][len(sys.argv) - 2:])[:2]
rng = random.Random(seed)
WORDS = ["needle", "Needle", "haystack", "abc", "xyz", "é", "function", "return", "value_1", "  ", "\t", "-", "NEEDLE", "nee", "dle"]
def text(): return "".join(rng.choice(WORDS) + rng.choice(["", " ", "\n"]) for _ in range(rng.randrange(0, 60))).encode()
base = tempfile.mkdtemp(prefix="saved")
def run(root, cache, *args):
    env = dict(os.environ, XDG_CACHE_HOME=cache, BLOOD_THREADS="2")
    p = subprocess.run([bfff, "grep", root, *args, "--limit", "0"], capture_output=True, env=env)
    err = b"\n".join(l for l in p.stderr.split(b"\n") if not l.startswith((b"bfff: indexed the contents", b"bfff: could not save the index")))
    return p.returncode, p.stdout, err
def files(root): return sorted(os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs)  # sorted: a seed is the same run everywhere
def same_size(data):
    data = bytearray(data)
    for _ in range(3):
        w = rng.choice([b"needle", b"xyz", b"return"])
        if len(data) > len(w): at = rng.randrange(len(data) - len(w)); data[at:at + len(w)] = w
    return bytes(data)
def edit(root):
    """One change; returns its name."""
    fs = files(root); how = rng.choice(["same size", "same size and times", "rename over", "swap", "add", "delete", "move", "grow", "shrink", "link", "chmod", "touch", "folder"])
    if not fs: how = "add"
    p = rng.choice(fs) if fs else None
    st = os.stat(p) if p and os.access(p, os.R_OK) else None
    if p and not st: return "none"
    old = open(p, "rb").read() if p else b""
    if how in ("same size", "same size and times"):
        open(p, "r+b").write(same_size(old))
        if how == "same size and times": os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns))
    elif how == "rename over":
        open(p + "~", "wb").write(same_size(old)); os.utime(p + "~", ns=(st.st_atime_ns, st.st_mtime_ns)); os.rename(p + "~", p)
    elif how == "swap":
        q = rng.choice(fs); os.rename(p, p + "~"); os.rename(q, p) if q != p else None; os.rename(p + "~", q)
    elif how == "add": open(os.path.join(root, f"new{rng.random()}.txt"), "wb").write(text())
    elif how == "delete": os.remove(p)
    elif how == "move": os.rename(p, os.path.join(root, f"0{rng.random()}.md"))
    elif how == "grow": open(p, "ab").write(b"\nneedle xyz\n")
    elif how == "shrink": open(p, "wb").write(old[:len(old) // 2])
    elif how == "link": os.remove(p); os.link(rng.choice([f for f in fs if f != p]), p) if len(fs) > 1 else None
    elif how == "chmod": os.chmod(p, 0)
    elif how == "touch": os.utime(p)
    elif how == "folder": os.makedirs(os.path.join(root, "a/new"), exist_ok=True); open(os.path.join(root, f"a/new/n{rng.random()}.txt"), "wb").write(text())
    return how
def damage(cache):
    folder = os.path.join(cache, "bfff"); f = os.path.join(folder, os.listdir(folder)[0]); data = bytearray(open(f, "rb").read())
    how = rng.choice(["cut", "empty", "zeros", "header", "tail", "fifo", "folder", "link", "gone", "sealed"])
    if how == "cut": open(f, "wb").write(data[:rng.randrange(len(data))])
    elif how == "empty": open(f, "wb").close()
    elif how == "zeros": open(f, "wb").write(bytes(len(data)))
    elif how == "header": data[rng.randrange(32)] ^= 1 << rng.randrange(8); open(f, "wb").write(data)
    elif how == "tail": open(f, "ab").write(b"x")
    elif how == "fifo": os.remove(f); os.mkfifo(f)
    elif how == "folder": os.remove(f); os.mkdir(f)
    elif how == "link": os.remove(f); os.symlink("/dev/zero", f)
    elif how == "gone": shutil.rmtree(folder)
    elif how == "sealed": os.remove(f); os.chmod(folder, 0o500)
    return how
trees = []
for i in range(count):
    root, cache = os.path.join(base, f"t{i}"), os.path.join(base, f"c{i}")
    for d in ("", "a", "a/b", "c"): os.makedirs(os.path.join(root, d), exist_ok=True)
    os.mkdir(cache)
    # sometimes more files than one block of the index holds
    for k in range(rng.choice([3, 30, 200, 1100])): open(os.path.join(root, rng.choice(["", "a", "a/b", "c"]), f"f{k}.txt"), "wb").write(text())
    trees.append((root, cache))
time.sleep(2.2)  # changes of the last two seconds are not trusted: let these files grow old
kinds = {}; bad = 0; used = 0
pool = concurrent.futures.ThreadPoolExecutor(4)
def index_file(cache):
    folder = os.path.join(cache, "bfff"); names = os.listdir(folder) if os.path.isdir(folder) else []
    return os.stat(os.path.join(folder, names[0]), follow_symlinks=False).st_ino if names else 0
def compare(root, cache, what):
    global bad
    for word in ("needle", "Needle", "xyz", "return value_1", "absent word", "ab"):
        want, got = run(root, cache, word), run(root, cache, word, "--indexed")
        if want != got: return f"DIFF after {what}: {word!r} in {root}: {want[0]} {len(want[1])} bytes, {got[0]} {len(got[1])} bytes {got[2][-300:]}"
    return None
list(pool.map(lambda t: run(t[0], t[1], "needle", "--indexed"), trees))
before = [index_file(c) for _, c in trees]
for round in range(3):
    jobs = []
    for i, (root, cache) in enumerate(trees):
        if round == 2 and i % 2 and before[i] and os.path.isdir(os.path.join(cache, "bfff")): what = ["damaged index: " + damage(cache)]
        else: what = [edit(root) for _ in range(rng.choice([0, 1, 1, 2, 6]))] or ["nothing"]
        for w in what: kinds[w] = kinds.get(w, 0) + 1
        jobs.append(pool.submit(compare, root, cache, what))
    for i, j in enumerate(jobs):
        if j.result(): bad += 1; print(j.result())
        if round == 0 and index_file(trees[i][1]) == before[i]: used += 1
# files that another program keeps rewriting, with the same size and time, while the index is built
def rewrite(i):
    root, cache = os.path.join(base, f"w{i}"), os.path.join(base, f"x{i}"); os.makedirs(root); os.mkdir(cache)
    names = [os.path.join(root, f"f{k}.txt") for k in range(40)]; stop = threading.Event()
    for n in names: open(n, "wb").write(b"needle xyz\n"); os.utime(n, ns=(10**18, 10**18))
    fds = [os.open(n, os.O_WRONLY) for n in names]
    def write():
        k = 0
        while not stop.is_set():
            for fd in fds: os.pwrite(fd, (b"needle", b"return")[k % 2], 0); os.utime(fd, ns=(10**18, 10**18)); k += 1
            k += 1
    t = threading.Thread(target=write); t.start(); run(root, cache, "needle", "--indexed"); stop.set(); t.join()
    for fd in fds: os.close(fd)
    return compare(root, cache, "being rewritten")
for r in pool.map(rewrite, range(count)):
    if r: bad += 1; print(r)
# files that changed less than two seconds before they were indexed are not trusted later on
root, cache = os.path.join(base, "young"), os.path.join(base, "young-cache"); os.makedirs(root); os.mkdir(cache)
for k in range(300): open(os.path.join(root, f"f{k}.txt"), "wb").write(b"needle\n")
def builds():
    p = subprocess.run([bfff, "grep", root, "needle", "--indexed"], capture_output=True, env=dict(os.environ, XDG_CACHE_HOME=cache))
    return b"indexed the contents" in p.stderr
young = [builds(), builds()]; time.sleep(2.2); young += [builds(), builds()]
if young != [True, True, True, False]: bad += 1; print("DIFF: when an index of young files is built again:", young)
subprocess.run(["chmod", "-R", "u+rwX", base]); shutil.rmtree(base)
print(f"seed {seed}: {count} folders, 3 rounds, {bad} differ; {used} folders kept using their first index; {dict(sorted(kinds.items()))}")
sys.exit(bad > 0 or used < count // 2)
