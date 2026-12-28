<a href="./assets/logo.png"><img alt="bfff" src="./assets/logo.png" width="300"></a>

<p>
  <i>The search core of <a href="https://github.com/dmtrKovalenko/fff">fff</a>, rewritten in <a href="https://github.com/anomalyco/blood">Blood</a> and checked against the original.</i>
</p>

Typo-resistant path search and plain-text content search over an in-memory file index, with fff's ranking and query language. About 6,000 lines of Blood, no `std.Unsafe`, and one dependency: Blood's own `walk` package.

On two large repositories its output is **byte-identical** to fff's for every query in [`bench/verify.sh`](./bench/verify.sh), and [measured on 5 CPUs](#benchmarks) with 4 threads:

- **Fuzzy file search runs at 1.7–2.9x fff's speed**, because bfff ranks only the files that can still reach the page.
- **The index builds at 1.5–2.1x fff's speed**, and the process needs about half the memory.
- **Grep that has to read every file is about even**: 0.97–1.15x with 4 threads and 0.90–1.08x with one, where fff is up to 11% faster.
- **With a [content index](#content-index), most files need not be read.** fff's plugins always use one; in bfff it is an option. With one on each side, bfff was ready 2.2–2.5x sooner, found the first page at least 1.4x faster, and needed 44 MB instead of 221–275 on VS Code and 104 MB instead of 226–312 on Linux.

This is a port of the search engine, not of the whole product: there is no file watcher, frecency, regex grep, MCP server or editor plugin. Read [what is ported](#what-is-ported) before relying on it.

---

Pick what you are interested in:

<details id="command-line">
<summary>
<h2>Command line</h2>
</summary>

Needs Blood 0.0.25 (Clang 16+) on Linux x86-64 with AVX2.

### Build

```sh
git clone https://github.com/ManzoliW/bfff && cd bfff
blood pkg fetch                 # once: downloads the walk package
blood test                      # 30 tests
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

<details id="benchmarks">
<summary>
<h2>Benchmarks</h2>
</summary>

Every number compares bfff with the real fff, built from the ported revision and called through a small Rust program (`bench/fffref`). Speed is fff's time divided by bfff's: above 1x, bfff is faster.

**Range over 13 runs on 5 different CPUs, both repositories:**

| | 1 thread | 4 threads |
|---|---:|---:|
| Fuzzy file search | **2.4–4.2x** | **1.7–2.9x** |
| Index build | **1.3–1.6x** | **1.5–2.1x** |
| Index build, fff told to use every core | – | **1.06–1.60x** |
| Grep, no match (reads every file) | **0.90–1.00x** | **0.97–1.09x** |
| Grep, all matches | **0.95–1.08x** | **0.97–1.15x** |

CPUs: AMD EPYC 9V45 (AVX-512); AMD EPYC 9V74 (AVX-512); AMD EPYC 7763 (AVX2); 13th Gen Intel Core i5-13450HX (AVX2); Intel Xeon 6975P-C (AVX-512). The lead in fuzzy search depends on the CPU, and is smallest on the Intel Xeon. Four of the runs used the build before the last fixes, which is just as fast; they are included because the slowest results are among them.

**Two of those runs in detail**, one per repository. Milliseconds, fff → bfff, summed over the queries of a workload, with fff using the mimalloc allocator as in its releases:

| | VS Code, 1 thread | VS Code, 4 threads | Linux, 1 thread | Linux, 4 threads |
|---|---:|---:|---:|---:|
| Fuzzy file search | 51.9 → 12.5, **4.13x** | 17.5 → 6.52, **2.69x** | 111 → 40.3, **2.76x** | 42.1 → 20.7, **2.03x** |
| Index build | 125 → 92.9, **1.35x** | 75.9 → 49.5, **1.53x** | 531 → 381, **1.39x** | 285 → 166, **1.72x** |
| Index build, fff told to use every core | – | 59.9 → 49.4, **1.21x** | – | 221 → 161, **1.37x** |
| Grep, no match (reads every file) | 65.0 → 69.5, **0.94x** | 23.9 → 24.0, **0.99x** | 581 → 618, **0.94x** | 227 → 217, **1.05x** |
| Grep, all matches | 147 → 147, **1.00x** | 52.4 → 51.7, **1.01x** | 1247 → 1266, **0.99x** | 486 → 452, **1.07x** |

These two are faster mostly because bfff does less work, not because its code runs faster. bfff keeps the files sorted by time and stops when the page is full; fff could do the same:

| | VS Code, 1 thread | VS Code, 4 threads | Linux, 1 thread | Linux, 4 threads |
|---|---:|---:|---:|---:|
| File search with filters only | 2.89 → 0.53, **5.48x** | 1.44 → 0.51, **2.81x** | 13.2 → 2.99, **4.42x** | 7.18 → 3.00, **2.39x** |
| Grep, first page of 50 | 5.75 → 2.66, **2.16x** | 2.86 → 1.15, **2.48x** | 14.9 → 5.47, **2.72x** | 8.64 → 2.56, **3.37x** |

Starting the program, building the index and answering one query:

| | VS Code, 1 thread | VS Code, 4 threads | Linux, 1 thread | Linux, 4 threads |
|---|---:|---:|---:|---:|
| Index, then one file search | 128 → 94.3, **1.35x** | 76.8 → 46.7, **1.65x** | 512 → 385, **1.33x** | 291 → 171, **1.70x** |
| Index, then one grep of every file | 315 → 216, **1.45x** | 184 → 89.0, **2.07x** | 1154 → 1031, **1.12x** | 570 → 400, **1.43x** |

VS Code ran on AMD EPYC 9V45 96-Core Processor, Linux on AMD EPYC 7763 64-Core Processor.

### With a content index

fff's Neovim plugin and MCP server also index the *contents* of all files when they start, so that a grep reads only files that can match. The tables above are without it. bfff does the same with `--content-index`, in [its own way](#content-index). 4 threads, milliseconds, fff → bfff, with fff using mimalloc as in its releases. VS Code ran on an AMD EPYC 9V45, Linux on an Intel Xeon 6975P-C:

| | VS Code | Linux |
|---|---:|---:|
| Until ready (index of paths and contents; fff also fills its file cache) | 319 → 144, **2.21x** | 1430 → 641, **2.23x** |
| A word that is nowhere | 0.34 → 0.15, **2.3x** | 14.1 → 0.11, **126x** |
| `registerSingleton` / `netif_carrier_off` | 0.34 → 0.13, **2.6x** | 9.07 → 0.89, **10x** |
| The same, mistyped, nowhere | 5.40 → 0.14, **38x** | 69.4 → 0.70, **99x** |
| `TODO` | 0.47 → 0.13, **3.6x** | 1.41 → 0.038, **37x** |
| `Controller` | 0.31 → 0.049, **6.3x** | 1.84 → 0.53, **3.5x** |
| Peak memory | 275 → 44 MB | 312 → 103 MB |

The searches are first pages of 50 matches. Over all five runs (these two, two with the system allocator, one on the laptop), time until ready is 2.16–2.53x and the first page 1.4–173x. The lowest is the word that is nowhere in VS Code on the Xeon, 0.63 → 0.44. The large ratios are mostly differences of a few milliseconds that nobody notices; on Linux, a mistyped word goes from 69 ms to under 1. Five words are a small sample: how long a word takes depends on which files happen to share its groups.

Against fff *with* its index, bfff *without* one is far slower at rare words: 0.02x for a word that is nowhere in VS Code and 0.08x in Linux, on GitHub's machines.

**A saved index.** Milliseconds for a whole `bfff grep` command that looks for a word that is nowhere, 4 threads, lowest and highest of the runs:

| | VS Code | Linux |
|---|---:|---:|
| Without an index | 63–93 | 251–369 |
| With `--indexed` | 33–54 | 95–162 |
| The command that saves the index | 156–223 | 693–1040 |
| Size of the index | 15.7 MB | 72.6 MB |

Most of the remaining time goes into walking the folders, which has to happen every time to notice changes.

### Memory and size

With 4 threads, a process that builds the index and runs one file search peaks at **7.4–7.7 MB** on VS Code and **14.8–14.9 MB** on Linux. fff takes about 14 and 28 MB with the system allocator, 53–55 and 71–73 MB with mimalloc.

The program is one file of 1.1 MB. The Rust test program is 11.2 MB, but that is not a fair comparison: it includes libgit2, LMDB and the file watcher, for features bfff does not have.

### How it was measured

- [`bench/bench.py`](./bench/bench.py) on VS Code 1.151.1 and Linux 7.4. Both programs get the same cores and the same number of threads, and take turns: 10 rounds of 15 timed calls after a warm-up (20 rounds of 11 on the laptop), median of the rounds. Every output is compared first.
- The queries are fff's own benchmark queries plus a typo, a mixed-case and a long path query. Per query, fuzzy search ranges from 0.93x to 7.6x.
- fff: rustc 1.101.0, fat LTO, one codegen unit, default features. bfff: `blood build` with Blood 0.0.25, default options.
- fff indexes on half of the cores by design, which is why there are two index rows.
- Files are in the operating system's cache. fff's frecency, git status and file watcher were off, since bfff has no counterpart.
- bfff against a copy of itself measures 0.97x to 1.02x on GitHub's machines and 0.96x to 1.03x on the laptop. Differences of that size mean nothing.

The complete tables and the raw data of all runs are in [`bench/results`](./bench/results). The runs with content indexes are the four in `content-index` and `laptop-vscode-content.json`.

### Run it yourself

```sh
cargo build --release --locked --manifest-path bench/fffref/Cargo.toml
bench/corpora.sh corpora                       # downloads VS Code 1.151.1 and Linux 7.4
bench/bench.py vscode=corpora/vscode linux=corpora/linux > results.md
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
| Fuzzy search with a current file, page of 20 | 752 queries, identical | 752 queries, identical |
| Grep: file, line, column, offset, highlights and text, page of 50, 1, 2 and 4 threads | 500 queries, identical | 500 queries, identical |
| Grep, pages of 1 and 1,000 (125 queries) and of 1,000,000 (5 queries), 1, 2 and 4 threads | identical | identical |

The four grep checks also run with `--content-index` and with a saved index (`--indexed`), and must give the same output as fff.

It also compares the index on 400 random folder trees with nested and broken repositories, worktrees, submodules, Jujutsu workspaces, links, odd names, and ignore files at every level and in git's configuration ([`bench/fuzz_index.py`](./bench/fuzz_index.py)). [`bench/hostile.sh`](./bench/hostile.sh) needs no fff: it gives bfff endless files, named pipes, unreadable folders, 1,500 nested folders and similar input, and checks that it answers in time and says what it could not read. [`bench/fuzz_saved.py`](./bench/fuzz_saved.py) saves content indexes, then changes the files in ways that are easy to miss (same size and time, swapped, renamed over, linked, rewritten while they are indexed) or damages the index, and compares every grep with one that uses no index.

The queries come from each repository's own paths and contents: substrings, subsequences, typos, case changes, several words, constraints and location suffixes. Queries that bfff rejects (see [what is ported](#what-is-ported)) are left out.

</details>

<details id="optimizations">
<summary>
<h2>What made it faster</h2>
</summary>

None of this changes the output; the comparison with fff above runs on the final code.

| Change | Effect |
|---|---|
| **Fuzzy search ranks only what can reach the page.** fff scores every path that passes its prefilter and then selects the best. bfff scans eight paths at a time with a bit-parallel filter that also gives an upper bound for each path's final score, and keeps the best hits so far in a bounded heap. A path whose bound is below the worst hit on the page never reaches Smith-Waterman. | fuzzy searches take 24–57% of fff's time, depending on the CPU and the repository; 0.1.0 took 85–97% on the laptop |
| **The index is built by workers that share folders.** A worker that finds others waiting hands out the subfolders of the one it is in. Before, one thread walked and the others read file sizes and times. | laptop, 16 threads, before → after: VS Code 40 → 21 ms, Linux 123 → 46 ms |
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

Use [fff](https://github.com/dmtrKovalenko/fff) if you need file search in an editor, an agent or your own application. It has the bindings, the watcher and the features listed as not ported below. Use bfff if you want fff's search in a small Blood program, or a real-world comparison between Blood and Rust.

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
| Other | Parallel search on `std.tasks` workers | Directory search, mixed search, C/Node/Python/Lua bindings, MCP server, Neovim plugin, Windows and macOS specifics |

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
- `bfff_tests.blood` - Unit tests (fff's and frizbee's own expectations where they apply).
- `bfff_bench_tests.blood` - Benchmarks of the hot loops, for `blood bench bfff_bench_tests.blood`.
- `bench/` - Rust reference harness around the real `fff-search` crate, generators, `verify.sh`, `bench.py`, `fuzz_index.py`, `hostile.sh`, `corpora.sh`.
- `assets/` - Logo and social preview image.

## Contributing

Bug reports and pull requests are welcome. Before you open one:

- `blood test` must pass.
- If you change the index, matcher, ranking or grep, `bench/verify.sh` must still end with `ALL IDENTICAL`, and `bench/hostile.sh` with `ALL PASSED`.
- If you claim a speedup, include `bench/bench.py` results from before and after.

## Security

`package.blood` limits the program to files, environment variables, its own output and threads: Blood code in it that used the network or started a process would not compile. [`SECURITY.md`](./SECURITY.md) says what is in scope, what bfff does about hostile folder trees, and where the limits are.

## License

MIT, see [`LICENSE`](./LICENSE). bfff is a derivative of [fff](https://github.com/dmtrKovalenko/fff) and [neo_frizbee](https://github.com/saghen/frizbee), both MIT licensed. Their license texts are in [`LICENSE-fff`](./LICENSE-fff) and [`LICENSE-frizbee`](./LICENSE-frizbee) and must stay with the code. The byte-frequency table in `grep.blood` comes from the memchr crate by way of fff.

## FAQ

### What does bfff stand for?

**B**lood **fff**. For the other three letters, see [fff's own FAQ](https://github.com/dmtrKovalenko/fff#what-does-fff-stand-for).

### Is this an official fff project?

No. It is an independent port.
