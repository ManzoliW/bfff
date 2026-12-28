# bfff — fff, rewritten in Blood

A port of the core of [fff](https://github.com/dmtrKovalenko/fff) (the fuzzy file finder and
grep toolkit) to [Blood](https://github.com/anomalyco/blood) 0.0.25: the file index, the
typo-tolerant fuzzy file search (including the frizbee matcher fff depends on) and plain-text
grep, with a benchmark against the original.

- Ported from fff `a43001f` (fff-search 0.12.1) and neo_frizbee 0.13.3.
- About 3,150 lines of Blood plus 200 lines of tests. No `unsafe`. One dependency: Blood's
  own `walk` package for `.gitignore`-aware directory walking (it is granted the `Fs` and
  `Env` capabilities and FFI; the port itself calls no foreign code).
- On the two test repositories its output is **byte-identical** to fff's for every check in
  `bench/verify.sh` (index, matcher scores, ranked search results, grep matches).
- Speed: per-workload totals are between **0.84x and 1.10x** of fff's time. Fuzzy search is
  7–16% faster than fff, grep is between 8% faster and 10% slower, and the index
  builds in 0.56x–0.74x of fff's time (table below).

This is a port of the search engine, not of the whole product. What is left out is listed
under [Scope](#scope); read that before relying on it.

## Scope

| Area | Ported | Not ported |
|---|---|---|
| Index | Directory walk with fff's rules (dotfiles only inside a git repo, `.gitignore`/`.ignore`, pruned dependency dirs outside a repo), binary detection by extension, fff's index order | File watcher and incremental updates, index snapshots/layers, symlink following |
| Query syntax | Fuzzy text and multi-part text, `*.ext`, `dir/`, `/dir/`, `!negation`, `type:`, `status:` (parsed), location suffixes (`file:12`, `file(3,4)`), backslash escapes | Glob constraints (`**/*.rs`, `{a,b}`): rejected with an error |
| Fuzzy matcher | neo_frizbee's ASCII path: typo-tolerant prefilter, Smith-Waterman with affine gaps (64 x u8 lanes and 32 x u16 lanes), greedy fallback for haystacks over 1024 bytes, exact-match bonus, match end column | Unicode kernels: non-ASCII fuzzy text is rejected with an error. Match-index (highlight) output for file search |
| Ranking | `score.rs`: multi-part scoring, filename bonuses (exact, fuzzy, entry-point files), directory distance to the current file, current-file penalty, path alignment bonus, tie-breaks, pagination | Frecency database, query-history ("combo") boost, git status and git recency boosts. All contribute zero, as in fff with no database and no repository |
| Grep | Plain-text mode: smart case, rare-byte-pair SIMD scan, one match per line with every highlight range, 512-byte display cut, 200 matches per file, page limit, newest-first scan order, literal retry when constraints swallowed the query, memory-mapped content cache with fff's budgets | Regex and fuzzy grep modes, multi-line patterns, context lines, definition classifier, bigram content index, time budget/abort |
| Other | Parallel search on `std.tasks` workers | Directory search, mixed search, C/Node/Python/Lua bindings, MCP server, Neovim plugin, Windows and macOS specifics |

Known deviations inside the ported area:

- `status:` filters behave as if there were no repository (only `status:clean` matches).
- Smart case for grep looks at ASCII uppercase only. A pattern that mixes a non-ASCII
  uppercase letter with ASCII letters is searched case-insensitively here and
  case-sensitively by fff.
- The query tokenizer splits on ASCII whitespace only, and `!text` treats any non-ASCII byte
  as alphanumeric.
- frizbee's scores depend on the SIMD lane count of the backend it selects at run time (its
  own parity tests compare each backend with a lane-matched scalar model). This port
  reproduces the AVX-512 backends on every CPU. On a machine where fff selects AVX2, SSE or
  NEON, fff's scores can differ slightly from this port's for matches with long gaps.
- Verification covered ASCII queries on two plain (non-git) directories. Inside a git
  repository the index matches fff's (checked on fff's own checkout), but fff's ranking then
  also uses git status and recency, which this port does not have.

## Layout

| File | What it ports |
|---|---|
| `frizbee.blood` | neo_frizbee: prefilter, the three Smith-Waterman kernels, greedy fallback |
| `index.blood` | `file_picker.rs` scan, `walk/`, `ignore.rs`: the path arena and file metadata |
| `query.blood` | `fff-query-parser`: tokens, constraints, location suffixes |
| `search.blood` | `score.rs`, `index/constraints.rs`, `path_utils.rs`: matching rounds, scoring, top-k |
| `grep.blood` | `grep/`, `fff-grep`, `simd_string_utils/memmem.rs`: literal search and content cache |
| `main.blood` | Command line |
| `bfff_tests.blood` | Unit tests (fff's and frizbee's own expectations where they apply) |
| `bench/` | Rust reference harness around the real `fff-search` crate, generators, `verify.sh`, `bench.py`, results |

## Build and run

Needs Blood 0.0.25 (Clang 16+) on Linux x86-64 with AVX2.

```sh
blood pkg fetch                 # once: downloads the walk package
blood test                      # 12 tests
blood build -o bfff-bin         # release build

./bfff-bin find  ~/src/vscode "editr service" --limit 5
./bfff-bin find  ~/src/vscode "*.ts !test chatwidget" --current src/vs/workbench/workbench.common.main.ts
./bfff-bin grep  ~/src/vscode "registerSingleton(IChat" --limit 10
./bfff-bin grep  ~/src/vscode "src/ *.ts onDidChange"
```

Optional profile-guided build (needs Clang's profiling runtime, `libclang_rt.profile`, and
`llvm-profdata`):

```sh
blood build --pgo generate=/tmp/pgo -o bfff-train
./bfff-train fuzzy ~/src/vscode --queries queries.txt > /dev/null   # any representative run
llvm-profdata merge -o /tmp/pgo/merged.profdata /tmp/pgo/*.profraw
blood build --pgo use=/tmp/pgo/merged.profdata -o bfff-bin
```

`find` prints `score  match-type  path`; `grep` prints `path:line:column:text`. Both take
`--threads N` (default: all cores).

## Verification

`bench/verify.sh` runs both implementations over the same inputs and compares their complete
output byte for byte. The reference is `bench/fffref`, a small Rust program that calls the real
`fff-search` and `neo_frizbee` crates and prints results in the same line format as
`bfff fuzzy|grep --queries`.

Result of the last run (`bench/results/verify.txt`), on VS Code (21,110 files) and the Linux
kernel (97,787 files), both as plain directories:

| Check | VS Code | Linux |
|---|---|---|
| Index: paths, sizes, mtimes, binary flags, order | identical | identical |
| Matcher alone vs neo_frizbee: score, end column, exact flag for every path | 300 needles, identical | 300 needles, identical |
| Fuzzy search, top 50 with all score components, 1 and 2 threads | 3,000 queries, 110,302 rows, identical | 3,000 queries, 107,034 rows, identical |
| Fuzzy search with a current file, top 20 | 752 queries, identical | 752 queries, identical |
| Grep: file, line, column, byte offset, highlight ranges, line text; 1 and 2 threads | 500 queries, 18,740 matches, identical | 500 queries, 22,145 matches, identical |
| Grep with page limits 1 and 1000 | identical | identical |

Queries are generated from each repository's own paths and file contents (substrings,
subsequences, typos, case changes, multi-part queries, extension/path/negation constraints,
location suffixes). Queries fff parses as globs are excluded from the grep set.

Two bugs in the port were found this way and fixed (a negated lone path segment was parsed as
text; the index order ignored fff's indexable-first grouping). The final run is clean.

## Benchmark

Setup: 2 vCPUs (Intel Xeon 2.3 GHz, AVX-512), Linux 6.18. fff built with rustc 1.101.0,
`--release`, fat LTO, one codegen unit, system allocator (as in fff-core's own Criterion
benches). bfff built with `blood build` (default CPU target x86-64-v3, Clang 18.1.3).

Method (`bench/bench.py`): both programs index the directory once, then time the same call
in-process: 3 warm-up calls and 30 timed calls per fuzzy query, 2 and 15 for grep. The
per-query median is taken; the two programs alternate and the whole thing runs 3 times, and
the median of those is reported. One-thread runs are pinned to one core. Before timing, the
script checks that both programs return the same result counts. Queries are fff's own bench
cases (empty, short, filename, path, multipart, extension; grep case-sensitive,
case-insensitive, no match) plus a typo, a mixed-case and a long path query.

Totals per workload (sum of per-query medians; full per-query tables in
`bench/results/bench.md`):

| corpus | workload | threads | fff (Rust) ms | bfff (Blood) ms | Blood / Rust | per-query range |
|---|---|---:|---:|---:|---:|---|
| vscode | fuzzy, no current file | 1 | 48.8 | 45.5 | **0.93x** | 0.13x – 1.03x |
| vscode | fuzzy, with current file | 1 | 49.3 | 45.2 | **0.92x** | 0.14x – 1.03x |
| vscode | grep, first page (limit 50) | 1 | 58.9 | 62.1 | **1.06x** | 0.45x – 1.06x |
| vscode | grep, all matches (no page limit) | 1 | 142.6 | 144.7 | **1.01x** | 1.00x – 1.03x |
| vscode | fuzzy, no current file | 2 | 26.7 | 24.2 | **0.91x** | 0.18x – 1.02x |
| vscode | fuzzy, with current file | 2 | 27.2 | 24.2 | **0.89x** | 0.18x – 1.01x |
| vscode | grep, first page (limit 50) | 2 | 34.4 | 37.8 | **1.10x** | 0.53x – 1.11x |
| vscode | grep, all matches (no page limit) | 2 | 79.5 | 83.1 | **1.04x** | 1.04x – 1.05x |
| linux | fuzzy, no current file | 1 | 82.0 | 71.4 | **0.87x** | 0.22x – 0.97x |
| linux | fuzzy, with current file | 1 | 82.7 | 71.4 | **0.86x** | 0.22x – 0.96x |
| linux | grep, first page (limit 50) | 1 | 365.6 | 384.7 | **1.05x** | 0.61x – 1.06x |
| linux | grep, all matches (no page limit) | 1 | 830.9 | 839.5 | **1.01x** | 0.97x – 1.06x |
| linux | fuzzy, no current file | 2 | 44.3 | 37.9 | **0.85x** | 0.28x – 0.97x |
| linux | fuzzy, with current file | 2 | 45.1 | 37.9 | **0.84x** | 0.27x – 0.96x |
| linux | grep, first page (limit 50) | 2 | 234.8 | 232.3 | **0.99x** | 0.65x – 0.99x |
| linux | grep, all matches (no page limit) | 2 | 567.8 | 520.7 | **0.92x** | 0.86x – 0.99x |

Below 1.00x means Blood is faster. Across the 92 individual measurements the median ratio is
0.89x and Blood is at or below fff's time in 80.

Index build, warm page cache, median of 7: VS Code 62.0 ms (fff) vs 45.9 ms (bfff); Linux
218.6 ms vs 122.6 ms.

How to read this:

- **Where Blood is slower.** Grep that has to scan every file (no match, or all matches) on
  the smaller tree: 1.01x–1.11x. The long VS Code path query, which needs 16-bit scores, is at
  1.01x–1.03x; frizbee runs it on 32-lane AVX-512 vectors and Blood has no 32-lane u16 vector.
- **Where Blood is faster, and why it is not a like-for-like win.** Constraint-only and empty
  queries (0.13x–0.80x) and first-page grep with matches (0.45x–0.83x) are faster mostly because of
  structure, not code generation: the port keeps a precomputed newest-first file order instead
  of sorting candidates per grep, and filters constraints in one pass without a thread pool.
  fff could do the same. Ordinary fuzzy queries (filename, path, multi-part, typo) are at
  0.85x–0.97x.
- **Allocator.** fff's shipped binaries use mimalloc; its library benches do not. With
  mimalloc in the Rust harness (`bench/results/bench-mimalloc.md`) search totals stay in the
  same band (0.84x–1.09x). fff's index build gets faster with it: 49.4 ms vs bfff's 49.7 ms
  on VS Code, 160.8 ms vs 123.4 ms on Linux.
- **CPU target.** fff picks AVX-512 at run time. `BLOOD_CPU=native blood build` made the
  byte-score kernel 10–20% faster on this machine when measured on the first version of the
  port; it has not been re-measured on this one. The table uses the portable default build.
- **Profile-guided build.** `blood build --pgo use=...` (steps under "Build and run") was 3–5%
  faster on most fuzzy queries and 1% slower on the long one in a quick comparison. The table
  does not use it. ThinLTO made the long query slower and is not used either.
- **Limits of the measurement.** Two cores, one machine, warm caches, medians of in-process
  timings of a few milliseconds each; differences of a few percent are within run-to-run
  noise. fff's frecency, git and watcher features were not running, since they have no
  counterpart here.

## Second pass: what made it faster

The first version of this port was at 0.93x–1.10x of fff per workload, with index builds of
58.0 ms and 189.0 ms. Four changes moved it to the numbers above. Output is unchanged: the
full verification was re-run on the final build and is identical on both trees.

| Change | Effect |
|---|---|
| Index: the walk and the per-file `stat` overlap. One worker walks and hands out runs of 256 paths over a channel; the rest of the pool stats them. `stat` was 79% of the build's system-call time. | VS Code 58 → 46 ms, Linux 189 → 123 ms |
| Many-typos prefilter: the union of the paths' masks is gathered while each path is updated, instead of in a separate loop that re-read the array wider than it was written (a store-forwarding stall). | mixed case 5.3 → 3.9 ms, path 10.2 → 9.1 ms, long path 16.5 → 15.5 ms |
| Prefilter compares: one compare per needle byte finds both letter cases (`(chunk \| 0x20) == key`), and a chunk's mask is computed once per distinct byte. | about 3% on fuzzy queries |
| 16-bit kernel: each chunk starts in u8 arithmetic and moves to i16 only when a row gets near 255, instead of trying u8 for the whole haystack and redoing it in i16 on overflow. | long path 17.8 → 16.5 ms |

Tried and dropped, because they measured slower or no better: splitting the u8 rows into
16-byte halves to shorten the dependency chain; deriving shifted match masks from a
pre-shifted haystack; keeping prefilter path state on the stack alone (kept, but no gain by
itself); `--opt 3` (no change, it is already the release default); `--lto thin`.

Where the leads came from: four community "awesome-blood" lists were checked for performance
material. They are catalogues and contain none; the useful pointer was bfd's parallel walker.
The rest came from sampling the running binary.

## Notes on the port

- **Paths live in one byte arena**, padded by 64 bytes, so the matcher can load a full vector
  at any path offset without bounds trouble. fff stores paths in 16-byte chunks and gathers
  them per batch.
- **Smith-Waterman keeps one column, not the matrix.** frizbee keeps the full score matrix
  for its highlight API; search only needs the previous chunk column, and the end column is
  tracked while scoring.
- **Two SIMD kernels**, both reproducing frizbee's lane structure exactly: 64 x u8 (`sw_u8`)
  and, for the u16 backend, `sw_u16_mixed`: 32 lanes that run as one u8 vector while scores
  are small and as two 16-lane i16 halves after that. A scalar lane model (`sw_scalar`) backs
  needles over 500 bytes and cross-checks the SIMD kernels in the tests.
- **Vector reinterpretation** (i16 lanes to bytes for cross-lane shifts) is written as a
  store/load on a stack array; the compiler folds it away.
- **Grep results share two arenas** (line text, highlight columns) instead of one string and
  one small vector per match.

## Licences

This is a derivative of fff and neo_frizbee, both MIT licensed; their licence texts are in
`LICENSE-fff` and `LICENSE-frizbee` and should stay with the code if you publish it. The
byte-frequency table in `grep.blood` comes from the memchr crate by way of fff.
