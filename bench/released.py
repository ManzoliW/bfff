#!/usr/bin/env python3
"""Compare index builds with the library that fff releases, instead of a build of its sources.

fff has two folder walkers. A default build (`cargo build`, and so bench/fffref) gets the one in
Rust; the released programs and libraries use zlob, which is faster. Get the library that belongs
to the ported revision, then run this:

    curl -fLo libfff_c.so https://github.com/dmtrKovalenko/fff/releases/download/0.12.2-nightly.a43001f/c-lib-x86_64-unknown-linux-gnu.so
    bench/released.py libfff_c.so BFFF DIR...

fff's time runs from creating an instance until it reports that the files, or their contents too,
are indexed. bfff's is the one it prints. fff indexes on half of the cores it may use, so it is
measured with as many cores as bfff and with as many threads.

Environment: ROUNDS (15), THREADS (4), CPUS (cores in the order to use them; twice THREADS),
WHAT ("paths contents").
"""
import ctypes, os, re, statistics as st, subprocess, sys, time


def once(library, directory, contents):
    lib, text, flag = ctypes.CDLL(library), ctypes.c_char_p, ctypes.c_bool

    class Result(ctypes.Structure):
        _fields_ = [("ok", flag), ("error", text), ("handle", ctypes.c_void_p), ("number", ctypes.c_int64)]

    class Progress(ctypes.Structure):
        _fields_ = [("files", ctypes.c_uint64), ("scanning", flag), ("watching", flag), ("complete", flag)]

    lib.fff_create_instance.argtypes, lib.fff_create_instance.restype = [text] * 3 + [flag] * 5, ctypes.POINTER(Result)
    lib.fff_get_scan_progress.argtypes, lib.fff_get_scan_progress.restype = [ctypes.c_void_p], ctypes.POINTER(Result)
    start = time.perf_counter()
    # no databases; the options: unused, file cache, content index, watcher, AI mode
    r = lib.fff_create_instance(directory.encode(), None, None, False, contents, contents, False, False).contents
    if not r.ok: sys.exit(r.error)
    while True:
        p = ctypes.cast(lib.fff_get_scan_progress(r.handle).contents.handle, ctypes.POINTER(Progress)).contents
        if not p.scanning and (p.complete or not contents): break
        time.sleep(0.00005)
    print((time.perf_counter() - start) * 1e3, p.files, flush=True)
    os._exit(0)


if sys.argv[1] == "--once": once(sys.argv[2], sys.argv[3], sys.argv[4] == "contents")

library, bfff = map(os.path.abspath, sys.argv[1:3])
rounds, threads = int(os.environ.get("ROUNDS", "15")), int(os.environ.get("THREADS", "4"))
cpus = os.environ.get("CPUS", ",".join(map(str, sorted(os.sched_getaffinity(0))))).split(",")
if len(cpus) < 2 * threads: sys.exit(f"{2 * threads} cores needed, for {threads} threads of fff")


def run(cores, *command):
    p = subprocess.run(["taskset", "-c", ",".join(cpus[:cores]), *command], capture_output=True, text=True, env={**os.environ, "BLOOD_THREADS": str(threads)})
    if p.returncode: sys.exit(p.stderr)
    return p


def fff(cores, directory, what):
    ms, files = run(cores, sys.executable, "-I", os.path.abspath(__file__), "--once", library, directory, what).stdout.split()
    if int(files) == 0: sys.exit("fff found no files")
    return float(ms)


def ours(directory, what):
    extra = ["--content-index"] if what == "contents" else []
    return int(re.search(r"(?m)^index_ns\t(\d+)", run(threads, bfff, "index", directory, *extra).stderr)[1]) / 1e6


print(f"Milliseconds, fff's released library → bfff, medians of {rounds}. bfff: {threads} threads on {threads} cores.\n")
print(f"| | fff, {threads} cores | fff, {threads} threads |\n|---|---|---|")
for directory in map(os.path.realpath, sys.argv[3:]):
    for what in os.environ.get("WHAT", "paths contents").split():
        title = {"paths": "index", "contents": "index of paths and contents"}[what]
        tools = [lambda: fff(threads, directory, what), lambda: fff(2 * threads, directory, what), lambda: ours(directory, what)]
        times = [[], [], []]
        for i in range(rounds + 1):
            for k in range(3):
                k = (i + k) % 3
                ms = tools[k]()
                if i: times[k].append(ms)  # the first round fills the operating system's cache
        a, b, c = map(st.median, times)
        print(f"| {os.path.basename(directory)}: {title} | {a:.1f} → {c:.1f}, **{a / c:.2f}x** | {b:.1f} → {c:.1f}, **{b / c:.2f}x** |", flush=True)
