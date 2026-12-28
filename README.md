<a href="./assets/logo.png"><img alt="bfff" src="./assets/logo.png" width="300"></a>

<p>
  <i>The search core of <a href="https://github.com/dmtrKovalenko/fff">fff</a>, rewritten in <a href="https://github.com/anomalyco/blood">Blood</a> and checked against the original.</i>
</p>

Typo-resistant path search and plain-text content search over an in-memory file index, with fff's ranking and query language. About 6,700 lines of Blood, no `std.Unsafe`, and one dependency: Blood's own `walk` package.

On two large repositories its output is **byte-identical** to fff's for every query in [`bench/verify.sh`](./bench/verify.sh), and [measured on 6 CPUs](#benchmarks) with 4 threads:

- **Fuzzy file search runs at 1.7–3.3x fff's speed**, because bfff ranks only the files that can still reach the page.
- **The index builds at 1.5–2.2x fff's speed**, and the process needs about half the memory.
- **Grep that has to read every file is about even**: 0.92–1.16x with 4 threads and 0.90–1.08x with one, where fff is up to 11% faster.
- **With a [content index](#content-index), most files need not be read.** fff's plugins always use one; in bfff it is an option. With one on each side, bfff was ready 2.2–3.4x sooner, found the first page at least 1.4x faster, and needed 44 MB instead of 221–275 on VS Code and 104 MB instead of 226–314 on Linux.
- **Against other tools,** `bfff grep` takes less time than ripgrep. On a laptop, `rg --files | fzf` takes 3.1–4.9x as long as `bfff find`; up to 0.3.1 it was often the other way round. [The numbers](#against-ripgrep-and-fzf).

> [!WARNING]
> **Did you build bfff 0.2.0 or 0.3.0 with Clang 18?** That is what `apt install clang` gives you on Ubuntu 24.04. Clang 18 can miscompile one line of those versions. Fuzzy search then leaves out some files, repeats others, and changes its order from run to run. Update to 0.3.1 and build again. `clang --version` shows which one you have; Clang 16, 17, 19, 20 and 21 were not affected.

This is a port of the search engine, not of the whole product: there is no file watcher, frecency, regex grep or editor plugin. AI agents can use both searches through [`bfff mcp`](#ai-agents). Read [what is ported](#what-is-ported) before relying on it.

---

Pick what you are interested in:

<details id="command-line">
<summary>
<h2>Command line</h2>
</summary>

### Install

For Linux x86-64 with AVX2 and glibc 2.34 or newer, such as Ubuntu 22.04, Debian 12 or RHEL 9:

```sh
curl -fsSLO https://github.com/ManzoliW/bfff/releases/latest/download/bfff-linux-x86_64.tar.gz
tar xzf bfff-linux-x86_64.tar.gz
./bfff-linux-x86_64/bfff find ~/src/vscode "editr service"
```

### Build

Or build it yourself with Blood 0.0.25 and Clang 16 or newer:

```sh
git clone https://github.com/ManzoliW/bfff && cd bfff
blood pkg fetch                 # once: downloads the walk package
blood test --release            # 31 tests, on optimized code
blood build -o bfff-bin         # release build
```

### Find files

```sh
./bfff-bin find ~/src/vscode "editr service" --limit 5
./bfff-bin find ~/src/vscode "*.ts !test chatwidget" --current src/vs/workbench/workbench.common.main.ts
```

Prints `score  match-type  path`. `--current FILE` ranks files near the one you are in higher.

### Search contents

```sh
./bfff-bin grep ~/src/vscode "registerSingleton(IChat" --limit 10
./bfff-bin grep ~/src/vscode "src/ *.ts onDidChange"
```

Prints `path:line:column:text`, at most 200 lines per file. `--limit 0` shows every matching line.

To search the same folder often, add `--indexed`. The first such command also saves an index of the files' contents in `~/.cache/bfff`, and later ones read only the files that can match or have changed since. The output is the same. The index is built again when more than 5% of the files have changed; you can delete it at any time.

Both commands take `--limit N` (default: 50) and `--threads N` (default: all cores), and print control characters in names and lines as `\xNN`. Files and folders that cannot be read are counted on stderr.

### Constraints

Put these next to the search text to narrow it:

| Constraint | Meaning |
|---|---|
| `*.ts` | Only files with this extension |
| `src/`, `/src/` | Only files under a directory with this name, at any depth |
| `!test`, `!test/`, `!*.ts` | Leave out paths that contain the text, or that match the constraint |
| `file:12`, `file(3,4)` | `find` only: the location after a file name is ignored |

Other globs, such as `**/*.rs` and `{a,b}`, are rejected with an error.

### Smaller build

`blood build --opt s` makes a binary about a quarter smaller. On the laptop below, fuzzy searches took 7% longer with it and greps the same.

### Profile-guided build

Optional profile-guided build (needs Clang's profiling runtime, `libclang_rt.profile`, and
`llvm-profdata`):

```sh
blood build --pgo generate=/tmp/pgo -o bfff-train
./bfff-train fuzzy ~/src/vscode --queries queries.txt > /dev/null   # any representative run
llvm-profdata merge -o /tmp/pgo/merged.profdata /tmp/pgo/*.profraw
blood build --pgo use=/tmp/pgo/merged.profdata -o bfff-bin
```

</details>

<details id="ai-agents">
<summary>
<h2>AI agents (MCP server)</h2>
</summary>

`bfff mcp` gives Claude Code, Cursor and other [MCP](https://modelcontextprotocol.io) clients two tools. For Claude Code, run this in the project's folder:

```sh
claude mcp add bfff -- /path/to/bfff mcp
```

For clients with a configuration file:

```json
{ "mcpServers": { "bfff": { "command": "/path/to/bfff", "args": ["mcp", "/path/to/project"] } } }
```

| Tool | Arguments | Answer |
|---|---|---|
| `find_files` | `query` with the [constraints](#constraints) above, `limit` (20, at most 200), `offset` | Paths, best match first |
| `grep` | `pattern`, always taken literally; `filter`: constraints, or words that have to be in the path; `limit` (50, at most 200), `offset` | Matching lines with their numbers, grouped by file, newest files first. Lines over 200 bytes are cut around the match |

The texts can have up to 1,000 bytes.

- **Results are never out of date.** Every call lists the folder again. On the laptop below, with VS Code's 21,577 files, `find_files` answers in 8 ms and `grep` in 13–41 ms.
- **Nothing runs between calls**: no watcher, no index to refresh. The process then holds about 20 MB.
- **The tools only read**, and only files below the folder. bfff makes no network connections. [`SECURITY.md`](./SECURITY.md) has the details.
- `--indexed` works as [for `grep`](#search-contents): a search that finds nothing took 18 ms instead of 41, and the process held up to 34 MB.
- It speaks MCP 2026-07-28 and the four versions before it, over stdin and stdout.

fff's own MCP server can do more: regular expressions, lines around a match, declarations, and ranking by git status and recent use.

</details>

<details id="benchmarks">
<summary>
<h2>Benchmarks</h2>
</summary>

Every number compares bfff with the real fff, built from the ported revision and called through a small Rust program (`bench/fffref`). Speed is fff's time divided by bfff's: above 1x, bfff is faster.

**Range over 17 runs on 6 different CPUs, both repositories:**

| | 1 thread | 4 threads |
|---|---:|---:|
| Fuzzy file search | **2.4–4.3x** | **1.7–3.3x** |
| Index build | **1.3–1.6x** | **1.5–2.2x** |
| Index build, fff told to use every core | – | **1.06–1.60x** |
| Grep, no match (reads every file) | **0.90–1.00x** | **0.92–1.16x** |
| Grep, all matches | **0.95–1.08x** | **0.97–1.15x** |

CPUs: AMD EPYC 9355P (AVX-512); AMD EPYC 9V45 (AVX-512); AMD EPYC 9V74 (AVX-512); AMD EPYC 7763 (AVX2); 13th Gen Intel Core i5-13450HX (AVX2); Intel Xeon 6975P-C (AVX-512). The lead in fuzzy search depends on the CPU, and is smallest on the Intel Xeon. Only the four runs on the EPYC 9355P used 0.3.1. The others used 0.2.0 or builds before 0.3.0, whose fuzzy search was about 1.1x slower; they are included because the slowest results are among them.

**bfff 0.3.1 in detail**, on the EPYC 9355P. Milliseconds, fff → bfff, summed over the queries of a workload, with fff using the mimalloc allocator as in its releases:

| | VS Code, 1 thread | VS Code, 4 threads | Linux, 1 thread | Linux, 4 threads |
|---|---:|---:|---:|---:|
| Fuzzy file search | 51.8 → 12.1, **4.27x** | 16.0 → 5.08, **3.15x** | 74.0 → 22.1, **3.34x** | 22.0 → 7.97, **2.76x** |
| Index build | 115 → 91.7, **1.26x** | 67.5 → 35.4, **1.91x** | 375 → 290, **1.29x** | 198 → 104, **1.90x** |
| Index build, fff told to use every core | – | 46.6 → 39.9, **1.17x** | – | 120 → 106, **1.14x** |
| Grep, no match (reads every file) | 62.7 → 65.0, **0.96x** | 20.9 → 20.8, **1.00x** | 440 → 460, **0.96x** | 147 → 148, **0.99x** |
| Grep, all matches | 142 → 134, **1.06x** | 45.6 → 40.4, **1.13x** | 985 → 966, **1.02x** | 334 → 313, **1.07x** |

0.4.0 builds the index faster: on the laptop 1.4x as fast as 0.3.1 with 1 thread and 1.6–2.2x with 4. The tables do not have that yet.

These two are faster mostly because bfff does less work, not because its code runs faster. bfff keeps the files sorted by time and stops when the page is full; fff could do the same:

| | VS Code, 1 thread | VS Code, 4 threads | Linux, 1 thread | Linux, 4 threads |
|---|---:|---:|---:|---:|
| File search with filters only | 2.95 → 0.527, **5.60x** | 1.37 → 0.535, **2.55x** | 8.96 → 1.79, **5.00x** | 4.38 → 1.74, **2.51x** |
| Grep, first page of 50 | 5.59 → 2.12, **2.64x** | 3.08 → 1.10, **2.80x** | 9.58 → 3.13, **3.06x** | 5.20 → 1.60, **3.25x** |

Starting the program, building the index and answering one query:

| | VS Code, 1 thread | VS Code, 4 threads | Linux, 1 thread | Linux, 4 threads |
|---|---:|---:|---:|---:|
| Index, then one file search | 122 → 93.5, **1.30x** | 70.3 → 38.1, **1.84x** | 412 → 318, **1.29x** | 250 → 124, **2.02x** |
| Index, then one grep of every file | 301 → 204, **1.48x** | 157 → 80.4, **1.95x** | 984 → 859, **1.15x** | 428 → 254, **1.68x** |

### With a content index

fff's Neovim plugin and MCP server also index the *contents* of all files when they start, so that a grep reads only files that can match. The tables above are without it. bfff does the same with `--content-index`, in [its own way](#content-index). 4 threads, milliseconds, fff → bfff, bfff 0.3.1 on the same EPYC 9355P, with fff using mimalloc as in its releases:

| | VS Code | Linux |
|---|---:|---:|
| Until ready (index of paths and contents; fff also fills its file cache) | 320 → 112, **2.87x** | 1446 → 429, **3.37x** |
| A word that is nowhere | 0.30 → 0.035, **8.7x** | 7.41 → 0.090, **82x** |
| `registerSingleton` / `netif_carrier_off` | 0.29 → 0.13, **2.3x** | 8.62 → 0.60, **14x** |
| The same, mistyped, nowhere | 4.15 → 0.26, **16x** | 53.1 → 0.44, **119x** |
| `TODO` | 0.46 → 0.12, **3.7x** | 1.47 → 0.032, **45x** |
| `Controller` | 0.32 → 0.044, **7.2x** | 1.87 → 0.43, **4.3x** |
| Peak memory | 253 → 43 MB | 314 → 104 MB |

The searches are first pages of 50 matches. Over the four runs of 0.3.1 (these two and two with the system allocator), time until ready is 2.87–3.40x and the first page 2.3–126x. Five runs of an earlier build on other CPUs gave 2.16–2.53x and 1.4–173x. The lowest is the word that is nowhere in VS Code on an Intel Xeon, 0.63 → 0.44. The large ratios are mostly differences of a few milliseconds that nobody notices; on Linux, a mistyped word goes from 53 ms to under 1. Five words are a small sample: how long a word takes depends on which files happen to share its groups.

Against fff *with* its index, bfff *without* one is far slower at rare words: 0.02x for a word that is nowhere in VS Code and 0.08x in Linux, on GitHub's machines.

**A saved index.** Milliseconds for a whole `bfff grep` command that looks for a word that is nowhere, 4 threads, lowest and highest of the runs:

| | VS Code | Linux |
|---|---:|---:|
| Without an index | 63–93 | 251–369 |
| With `--indexed` | 33–54 | 95–162 |
| The command that saves the index | 122–223 | 475–1040 |
| Size of the index | 15.6 MB | 73.2 MB |

Most of the remaining time goes into walking the folders, which has to happen every time to notice changes.

### Against ripgrep and fzf

Many people search with these two, so here is how bfff 0.3.1 compares with ripgrep 16.0.0 and fzf 0.77.0 on the same EPYC 9355P ([`bench/rivals.py`](./bench/rivals.py), medians of 10 rounds, milliseconds).

**Contents: bfff is faster.** These are whole commands that print every matching line. Both find the same lines; ripgrep ran as `rg -F -S -n --column --max-filesize 10M`, which is what bfff does.

| Every matching line, 4 threads | ripgrep | `bfff grep` | `bfff grep --indexed` |
|---|---:|---:|---:|
| VS Code, a word that is nowhere (0 lines) | 78 | 70 | 39 |
| VS Code, `registerSingleton` (1,381 lines) | 77 | 67 | 43 |
| VS Code, `TODO` (1,678 lines) | 82 | 72 | 41 |
| VS Code, `controller` (13,447 lines) | 87 | 70 | 48 |
| Linux, a word that is nowhere (0 lines) | 273 | 250 | 116 |
| Linux, `netif_carrier_off` (711 lines) | 293 | 257 | 114 |
| Linux, `TODO` (6,405 lines) | 282 | 248 | 115 |
| Linux, `controller` (90,950 lines) | 359 | 293 | 203 |

ripgrep takes 1.1–1.5x as long as bfff, and 1.8–3.1x as long as bfff with a saved index, with 1 and 4 threads. ripgrep also has regular expressions, context lines, encodings and much more.

**File names: bfff is faster since 0.4.0.** These are whole commands that print the 50 best paths, with 4 threads on the laptop (Core i5-13450HX), medians of 15 rounds in milliseconds. The two programs rank by different rules, so their results differ.

| Laptop, 4 threads | `rg --files \| fzf` | `bfff find` 0.3.1 | `bfff find` 0.4.0 |
|---|---:|---:|---:|
| VS Code, `mo` | 49 | 30 | 11 |
| VS Code, `controller` | 51 | 31 | 10 |
| VS Code, `contrller` | 52 | 29 | 11 |
| VS Code, `editorservice` | 49 | 35 | 12 |
| VS Code, `src/vs/workbench` | 57 | 30 | 15 |
| Linux, `mo` | 76 | 74 | 22 |
| Linux, `controller` | 70 | 71 | 20 |
| Linux, `contrller` | 74 | 74 | 21 |
| Linux, `makefile` | 70 | 69 | 22 |
| Linux, `drivers/net` | 84 | 76 | 26 |

With 1 and 4 threads, `rg --files | fzf` takes 3.1–4.9x as long. bfff used to ask the system for the size and time of every file, because they decide the order of files with equal scores. Now it asks only for the files that tie for a place on the page. When thousands tie, as for `ts`, that saves less: 1.2–1.4x against 0.3.1 instead of 2.0–3.6x.

0.4.0 has not been measured on the server. There, 0.3.1 took about as long as `rg --files | fzf` on VS Code and 1.7–1.9x as long on Linux, while on the laptop it was already level. So expect a smaller lead there. This is 0.3.1 on the server; the last three columns only rank a list that is already in memory:

| Server, 4 threads | `rg --files \| fzf` | `bfff find` 0.3.1 | fzf, matching only | bfff, first 50 | bfff, every match |
|---|---:|---:|---:|---:|---:|
| VS Code, `mo` | 34 | 37 | 1.90 | 0.36 | 5.14 |
| VS Code, `controller` | 41 | 41 | 2.08 | 0.44 | 5.20 |
| VS Code, `contrller` | 40 | 39 | 2.17 | 0.58 | 5.41 |
| VS Code, `editorservice` | 34 | 38 | 0.57 | 2.35 | 4.50 |
| VS Code, `src/vs/workbench` | 38 | 38 | 4.36 | 0.59 | 4.94 |
| Linux, `mo` | 62 | 105 | 4.56 | 0.85 | 24.5 |
| Linux, `controller` | 54 | 104 | 1.14 | 0.89 | 2.34 |
| Linux, `contrller` | 66 | 118 | 1.23 | 1.07 | 4.25 |
| Linux, `makefile` | 55 | 102 | 1.15 | 0.80 | 3.38 |
| Linux, `drivers/net` | 58 | 98 | 5.46 | 2.27 | 13.0 |

When ranking alone, bfff is usually faster for the first page and usually slower when it returns every match.

### Memory and size

With 4 threads, a process that builds the index and runs one file search peaks at **7.4–7.7 MB** on VS Code and **14.6–14.9 MB** on Linux. fff takes about 14 and 28 MB with the system allocator, 47–55 and 61–73 MB with mimalloc.

The program is one file of 1.1 MB. The Rust test program is 11.2 MB, but that is not a fair comparison: it includes libgit2, LMDB and the file watcher, for features bfff does not have.

### How it was measured

- [`bench/bench.py`](./bench/bench.py) on VS Code 1.151.1 and Linux 7.4. Both programs get the same cores and the same number of threads, and take turns: 10 rounds of 15 timed calls after a warm-up (20 rounds of 11 on the laptop), median of the rounds. Every output is compared first.
- The queries are fff's own benchmark queries plus a typo, a mixed-case and a long path query. Per query, fuzzy search ranges from 0.93x to 7.9x.
- fff: rustc 1.101.0, fat LTO, one codegen unit, default features. bfff: `blood build` with Blood 0.0.25, default options.
- fff indexes on half of the cores by design, which is why there are two index rows.
- Files are in the operating system's cache. fff's frecency, git status and file watcher were off, since bfff has no counterpart.
- The EPYC 9355P is a virtual server that was also doing other work; both programs shared 4 of its 8 cores. The other server runs are on GitHub's machines.
- bfff against a copy of itself measures 0.97x to 1.02x on GitHub's machines, 0.96x to 1.03x on the laptop and 0.93x to 1.08x on the EPYC 9355P. Differences of that size mean nothing.

The complete tables and the raw data of all runs are in [`bench/results`](./bench/results). The runs of 0.3.1, also against ripgrep and fzf, are in `0.3.1`, and the laptop runs of 0.4.0 in `0.4.0`. The earlier ones with content indexes are the four in `content-index` and `laptop-vscode-content.json`.

### Run it yourself

```sh
cargo build --release --locked --manifest-path bench/fffref/Cargo.toml
bench/corpora.sh corpora                       # downloads VS Code 1.151.1 and Linux 7.4
bench/bench.py vscode=corpora/vscode linux=corpora/linux > results.md
bench/rivals.py vscode=corpora/vscode linux=corpora/linux   # needs rg and fzf
```

The [Benchmark workflow](./.github/workflows/bench.yml) does the same on GitHub.

</details>

<details id="verification">
<summary>
<h2>Verification</h2>
</summary>

[`bench/verify.sh`](./bench/verify.sh) runs both programs on the same inputs and compares their complete output byte for byte. The reference is `bench/fffref`, a small Rust program that calls the real `fff-search` and `neo_frizbee` crates and prints results in the same line format as bfff.

[CI](./.github/workflows/ci.yml) runs it on every pull request, on VS Code 1.151.1 (21,933 files) and Linux 7.4 (96,822 files). GitHub's machine had AVX-512 with VBMI. On a laptop with AVX2, where some of fff's scores are different, every check also passes on VS Code, and the index and file search checks on Linux. The third layout, AVX-512 without VBMI, has not been compared on real hardware.

| Check | VS Code | Linux |
|---|---|---|
| Index: paths, sizes, times, binary flags, order | identical | identical |
| Matcher alone against neo_frizbee: score, end column and exact flag of every path | 300 needles, identical | 300 needles, identical |
| Fuzzy search, page of 50 with every part of the score, 1, 2 and 4 threads | 3,000 queries, identical | 3,000 queries, identical |
| Fuzzy search, pages of 1, 1,000 and 1,000,000 | 300 queries each, identical | 300 queries each, identical |
| The same for `bfff find`, which looks up sizes and times late: pages of 50 (1 and 4 threads), 1, 1,000 and 1,000,000 | identical | identical |
| Fuzzy search with a current file, page of 20 | 752 queries, identical | 752 queries, identical |
| Grep: file, line, column, offset, highlights and text, page of 50, 1, 2 and 4 threads | 500 queries, identical | 500 queries, identical |
| Grep, pages of 1 and 1,000 (125 queries) and of 1,000,000 (5 queries), 1, 2 and 4 threads | identical | identical |

The unit tests run on both the unoptimized and the optimized build. 0.3.1 also passed all of the checks above when built with Clang 18, on an AMD EPYC 9355P.

The four grep checks also run with `--content-index` and with a saved index (`--indexed`), and must give the same output as fff.

It also compares the index on 400 random folder trees with nested and broken repositories, worktrees, submodules, Jujutsu workspaces, links, odd names, and ignore files at every level and in git's configuration ([`bench/fuzz_index.py`](./bench/fuzz_index.py)). In each of them, searches that look up sizes and times late must find the same as searches of the complete index. [`bench/hostile.sh`](./bench/hostile.sh) needs no fff: it gives bfff endless files, named pipes, unreadable folders, 1,500 nested folders and similar input, and checks that it answers in time and says what it could not read. [`bench/fuzz_saved.py`](./bench/fuzz_saved.py) saves content indexes, then changes the files in ways that are easy to miss (same size and time, swapped, renamed over, linked, rewritten while they are indexed) or damages the index, and compares every grep with one that uses no index.

The queries come from each repository's own paths and contents: substrings, subsequences, typos, case changes, several words, constraints and location suffixes. Queries that bfff rejects (see [what is ported](#what-is-ported)) are left out.

</details>

<details id="optimizations">
<summary>
<h2>What made it faster</h2>
</summary>

None of this changes the output; the comparison with fff above runs on the final code.

| Change | Effect |
|---|---|
| **Fuzzy search ranks only what can reach the page.** fff scores every path that passes its prefilter and then selects the best. bfff scans eight paths at a time with a bit-parallel filter that also gives an upper bound for each path's final score, and keeps the best hits so far in a bounded heap. A path whose bound is below the worst hit on the page never reaches Smith-Waterman. | fuzzy searches take 23–57% of fff's time, depending on the CPU and the repository; 0.1.0 took 85–97% on the laptop |
| **The index is built by workers that share folders.** A worker that finds others waiting hands out the subfolders of the one it is in. Before, one thread walked and the others read file sizes and times. | laptop, 16 threads, before → after: VS Code 40 → 21 ms, Linux 123 → 46 ms |
| **Folders are listed with direct system calls.** Names stay in one buffer per worker, and each file is looked up relative to its open folder instead of by its whole path. | laptop, index build: 1.4x as fast with 1 thread and 1.6–2.2x with 4 |
| **`bfff find` looks up only the files that can be on the page.** Sizes and times only decide the order of files with equal scores, so it lists and ranks the names first and then asks for the details of the files that tie for a place. | laptop, whole command, with the row above: 2.0–3.6x as fast, and 1.2–1.4x when thousands tie |
| **Grep tests three rare bytes of the pattern**, chosen with fff's frequency table, instead of a pair; workers take files one after another instead of in batches that wait for the slowest. | first pages in a fifth to a half of fff's time |
| **Folder and text filters compare 32 positions at a time.** | laptop, `src/ !test`, before → after: 1.45 → 0.39 ms |

The bound is the interesting part, because a bound that is too low would silently drop results. `prune.blood` explains why each step can only overestimate, and the tests check on generated paths that no score ever exceeds its bound and that every page is exactly that slice of the full ranking.

</details>

<details id="content-index">
<summary>
<h2>The content index</h2>
</summary>

Both programs can index what is in the files, so that a grep reads only files that may match. fff's plugins always do; with bfff it is an option. The designs differ:

| | fff | bfff |
|---|---|---|
| What is indexed | pairs of neighbouring printable bytes, and common pairs that are one byte apart | runs of three bytes of any kind, hashed into 16,384 groups |
| How it is stored | for each pair, a list of gaps or one bit per file | the same for each group, but in blocks of 1,024 files that are built independently |
| Which files | up to 2 MiB; larger ones are read by every grep | every file that grep searches (up to 10 MiB) |
| Files that change | the file watcher updates it | not updated while running; a saved index notices changed files when it is opened |

Runs of three are rarer than pairs, so fewer files are read in vain. The price is size: the index is larger than fff's on Linux.

An index can only rule files out. What remains is searched as usual, so a mistake in the hash can cost time but never a result. The tests build indexes of random files and check that exactly the files without all of a pattern's groups are ruled out.

A saved index stores a 64-bit stamp for each file, made from its path, size, inode, modification time and change time. Files with another stamp, and files that had changed less than two seconds before they were indexed, are always read. [SECURITY.md](./SECURITY.md#limits-you-should-know) names the cases that this cannot notice.

</details>

<details id="port-notes">
<summary>
<h2>Notes on the port</h2>
</summary>

- **Paths live in one byte arena**, padded by 64 bytes, so the matcher can load a full vector
  at any path offset without bounds trouble. fff stores paths in 16-byte chunks and gathers
  them per batch.
- **Smith-Waterman keeps one column, not the matrix.** frizbee keeps the full score matrix
  for its highlight API; search only needs the previous chunk column, and the end column is
  tracked while scoring.
- **Scores follow fff's SIMD layout.** frizbee scores a path in chunks as wide as the vectors it picks for the CPU, and for matches with long gaps the score depends on that width. bfff has the three x86-64 layouts from AVX2 up (AVX2, AVX-512, and AVX-512 with VBMI) and picks the one fff would; `bfff lanes` prints it. A scalar model of the lanes backs needles over 500 bytes and cross-checks the SIMD kernels in the tests.
- **Vector reinterpretation** (i16 lanes to bytes for cross-lane shifts) is written as a
  store/load on a stack array; the compiler folds it away.
- **Grep results share two arenas** (line text, highlight columns) instead of one string and
  one small vector per match.

</details>

---

## What is bfff and when should you use it?

bfff takes the part of fff that answers a search (the index, the fuzzy matcher, the ranking and plain-text grep) and rebuilds it in Blood. The original is the reference: both programs get the same inputs, and their complete output has to match.

Use [fff](https://github.com/dmtrKovalenko/fff) if you need file search in an editor or your own application, or richer tools for agents. It has the bindings, the watcher and the features listed as not ported below. Use bfff if you want fff's search in a small Blood program, or a real-world comparison between Blood and Rust.

Blood is early pre-alpha, so expect new compiler releases to break the build.

### What is ported

Ported from fff `a43001f` (fff-search 0.12.1) and neo_frizbee 0.13.3.

| Area | Ported | Not ported |
|---|---|---|
| Index | Parallel directory walk with fff's rules (dotfiles only inside a git repository, `.gitignore`, `.ignore`, `info/exclude` and the user's own ignore file, skipped dependency folders outside a repository), binary detection by extension, fff's index order | File watcher and incremental updates, index snapshots/layers, symlink following |
| Query syntax | Fuzzy text and multi-part text, `*.ext`, `dir/`, `/dir/`, `!negation`, `type:`, `status:` (parsed), location suffixes (`file:12`, `file(3,4)`), backslash escapes | Glob constraints (`**/*.rs`, `{a,b}`): rejected with an error |
| Fuzzy matcher | neo_frizbee's ASCII path: typo-tolerant prefilter, Smith-Waterman with affine gaps (64 x u8 lanes and 32 x u16 lanes), greedy fallback for haystacks over 1024 bytes, exact-match bonus, match end column | Unicode kernels: non-ASCII fuzzy text is rejected with an error. Match-index (highlight) output for file search |
| Ranking | `score.rs`: multi-part scoring, filename bonuses (exact, fuzzy, entry-point files), directory distance to the current file, current-file penalty, path alignment bonus, tie-breaks, pagination | Frecency database, query-history ("combo") boost, git status and git recency boosts. All contribute zero, as in fff with no database and no repository |
| Grep | Plain-text mode: smart case, rare-byte SIMD scan, content index (another design than fff's, see [below](#content-index)), one match per line with every highlight range, 512-byte display cut, 200 matches per file (no limit with `--limit 0`), page limit, newest-first scan order, literal retry when constraints swallowed the query, memory-mapped content cache with fff's budgets | Regex and fuzzy grep modes, multi-line patterns, context lines, definition classifier, keeping the content index up to date while files change, time budget/abort |
| Other | Parallel search on `std.tasks` workers. The [MCP server](#ai-agents) is bfff's own | Directory search, mixed search, C/Node/Python/Lua bindings, fff's MCP server, Neovim plugin, Windows and macOS specifics |

Known differences inside the ported area:

- Inside a git repository, fff's ranking also uses git status and recent commits, which bfff does not have. The checks above run on folders without a `.git`; the index is compared inside repositories too.
- Files whose names are not valid UTF-8 are left out. fff indexes them with replacement characters.
- In a submodule, bfff obeys the submodule's own `info/exclude`, as git does. fff does not.
- bfff does not read `core.worktree` and `core.bare` from a repository's configuration. When they put the working folder elsewhere, bfff indexes dotfiles and fff does not.
- In smart case, mathematical and squared capital letters such as `ℝ` do not count as uppercase.
- The query is split at ASCII whitespace only, and `!text` treats every non-ASCII character as a letter.

---

## Repository layout

- `frizbee.blood` - neo_frizbee: prefilter, Smith-Waterman kernels, greedy fallback.
- `prune.blood` - The scan of eight paths at a time and the upper bounds on scores. Not in fff.
- `index.blood` - `file_picker.rs` scan, `walk/`, `ignore.rs`: the path arena and file metadata.
- `content.blood` - The content index, in memory and saved. fff's `index/` with another design.
- `global_ignore.blood` - Git's `core.excludesFile`, as the `ignore` crate finds and applies it.
- `query.blood` - `fff-query-parser`: tokens, constraints, location suffixes.
- `search.blood` - `score.rs`, `index/constraints.rs`, `path_utils.rs`: matching rounds, scoring, top-k.
- `grep.blood` - `grep/`, `fff-grep`, `simd_string_utils/memmem.rs`: literal search and content cache.
- `main.blood` - Command line.
- `mcp.blood` - The MCP server. Not from fff.
- `bfff_tests.blood` - Unit tests (fff's and frizbee's own expectations where they apply).
- `bfff_bench_tests.blood` - Benchmarks of the hot loops, for `blood bench bfff_bench_tests.blood`.
- `bench/` - Rust reference harness around the real `fff-search` crate, generators, `verify.sh`, `bench.py`, `rivals.py`, `fuzz_index.py`, `mcp.py`, `hostile.sh`, `corpora.sh`.
- `assets/` - Logo and social preview image.

## Contributing

Bug reports and pull requests are welcome. Before you open one:

- `blood test` and `blood test --release` must pass.
- If you change the index, matcher, ranking or grep, `bench/verify.sh` must still end with `ALL IDENTICAL`, and `bench/hostile.sh` with `ALL PASSED`.
- If you change the MCP server, `python3 bench/mcp.py PROGRAM` must pass.
- If you claim a speedup, include `bench/bench.py` results from before and after.

## Security

`package.blood` limits the program to files, environment variables, its own output, threads and direct system calls. Blood code in it that started a process would not compile. Network code would only compile if it went through those system calls, which bfff uses for files and folders alone. [`SECURITY.md`](./SECURITY.md) says what is in scope, what bfff does about hostile folder trees, and where the limits are.

## License

MIT, see [`LICENSE`](./LICENSE). bfff is a derivative of [fff](https://github.com/dmtrKovalenko/fff) and [neo_frizbee](https://github.com/saghen/frizbee), both MIT licensed. Their license texts are in [`LICENSE-fff`](./LICENSE-fff) and [`LICENSE-frizbee`](./LICENSE-frizbee) and must stay with the code. The MCP server learned from [uq](https://github.com/kaumnen/uq) how to serve old and new clients. The byte-frequency table in `grep.blood` comes from the memchr crate by way of fff.

## FAQ

### What does bfff stand for?

**B**lood **fff**. For the other three letters, see [fff's own FAQ](https://github.com/dmtrKovalenko/fff#what-does-fff-stand-for).

### Is this an official fff project?

No. It is an independent port.
