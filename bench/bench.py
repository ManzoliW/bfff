#!/usr/bin/env python3
"""Benchmark the Blood port (bfff) against the Rust reference harness (real fff-search).

Both binaries time the same call in-process with the same method: index once, warm up,
then N timed iterations per query; the per-query median is reported. Runs alternate between
the two tools and are repeated ROUNDS times; the median across rounds is kept.

  FFFREF=... BFFF=... bench/bench.py NAME=DIR[:CURRENT_FILE] ... > results.md
"""
import json, os, statistics, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FFFREF = os.environ.get("FFFREF", os.path.join(HERE, "fffref/target/release/fffref"))
BFFF = os.environ.get("BFFF", os.path.join(HERE, "../bfff-bin"))
ROUNDS = int(os.environ.get("ROUNDS", "3"))
FUZZY_ITERS = os.environ.get("FUZZY_ITERS", "30")
GREP_ITERS = os.environ.get("GREP_ITERS", "15")

FUZZY = {  # fff's own bench cases (fuzzy_search_bench.rs) plus typo / long / mixed-case ones
    "vscode": [("empty", ""), ("short", "mo"), ("filename", "controller"), ("path", "src/vs/workbench"),
               ("multipart", "workbench editor"), ("extension", "*.ts"), ("typo", "contrller"),
               ("mixed case", "EditorService"), ("long path", "src/vs/workbench/contrib/chat")],
    "linux": [("empty", ""), ("short", "mo"), ("filename", "controller"), ("path", "drivers/net"),
              ("multipart", "drivers ethernet"), ("extension", "*.c"), ("typo", "contrller"),
              ("mixed case", "Makefile"), ("long path", "drivers/net/ethernet/intel")],
}
GREP = [("case-sensitive", "Controller"), ("case-insensitive", "controller"), ("no match", "FFF_BENCH_absent_f891c75d")]

def run(cmd, pin):
    if pin: cmd = ["taskset", "-c", "0"] + cmd
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0: sys.exit(f"failed: {' '.join(cmd)}\n{p.stderr}")
    return p

def q_lines(out):
    return [l.split("\t") for l in out.split("\n") if l.startswith("Q\t")]

def measure(kind, tool, directory, qfile, threads, extra):
    iters = FUZZY_ITERS if kind == "fuzzy" else GREP_ITERS
    cmd = [tool, kind, directory, "--queries", qfile, "--iters", iters, "--quiet", "--threads", str(threads)] + extra
    rows = q_lines(run(cmd, threads == 1).stdout)
    # fuzzy: Q query total med min   | grep: Q query matches files searched filtered med min
    return [(r[2:-2], int(r[-2])) for r in rows]

def bench_set(kind, directory, queries, threads, extra):
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        f.write("\n".join(q for _, q in queries) + "\n"); qfile = f.name
    acc = {"rust": [], "blood": []}
    for _ in range(ROUNDS):
        for name, tool in (("rust", FFFREF), ("blood", BFFF)):
            acc[name].append(measure(kind, tool, directory, qfile, threads, extra))
    os.unlink(qfile)
    out = []
    for i, (label, q) in enumerate(queries):
        counts = {n: acc[n][0][i][0] for n in acc}
        if counts["rust"] != counts["blood"]: sys.exit(f"result mismatch for {q!r}: {counts}")
        med = {n: statistics.median(r[i][1] for r in acc[n]) for n in acc}
        out.append({"label": label, "query": q, "counts": counts["rust"], "rust_ns": med["rust"], "blood_ns": med["blood"]})
    return out

def bench_index(directory):
    res = {}
    for name, tool in (("rust", FFFREF), ("blood", BFFF)):
        vals = []
        for _ in range(7):
            err = run([tool, "index", directory], False).stderr
            vals.append(int(err.strip().split("\n")[-1].split("\t")[1]))
        res[name] = statistics.median(vals)
    return res

def ms(ns): return f"{ns / 1e6:.2f}"

results = {}
for spec in sys.argv[1:]:
    name, rest = spec.split("=", 1)
    directory, _, current = rest.partition(":")
    r = results[name] = {"dir": directory, "current": current, "sets": []}
    r["index"] = bench_index(directory)
    for threads in (1, 2):
        r["sets"].append(("fuzzy", threads, "no current file", bench_set("fuzzy", directory, FUZZY[name], threads, [])))
        r["sets"].append(("fuzzy", threads, "with current file", bench_set("fuzzy", directory, FUZZY[name], threads, ["--current", current])))
        r["sets"].append(("grep", threads, "first page (limit 50)", bench_set("grep", directory, GREP, threads, ["--limit", "50"])))
        r["sets"].append(("grep", threads, "all matches (no page limit)", bench_set("grep", directory, GREP[:2], threads, ["--limit", "1000000000"])))

json.dump(results, open(os.environ.get("BENCH_JSON", os.path.join(HERE, "results", "bench.json")), "w"), indent=1)
for name, r in results.items():
    print(f"## {name}\n")
    print(f"Index build (median of 7, warm page cache): fff {ms(r['index']['rust'])} ms, bfff {ms(r['index']['blood'])} ms\n")
    for kind, threads, variant, rows in r["sets"]:
        print(f"### {kind}, {threads} thread{'s' if threads > 1 else ''}, {variant}\n")
        print("| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |")
        print("|---|---|---:|---:|---:|---:|")
        for x in rows:
            print(f"| {x['label']} | `{x['query']}` | {x['counts'][0]} | {ms(x['rust_ns'])} | {ms(x['blood_ns'])} | {x['blood_ns'] / x['rust_ns']:.2f}x |")
        tr = sum(x["rust_ns"] for x in rows); tb = sum(x["blood_ns"] for x in rows)
        print(f"| **total** | | | **{ms(tr)}** | **{ms(tb)}** | **{tb / tr:.2f}x** |\n")
