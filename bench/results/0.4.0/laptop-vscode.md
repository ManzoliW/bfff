13th Gen Intel(R) Core(TM) i5-13450HX, 16 CPUs, Linux 6.18.33.2-microsoft-standard-WSL2, SIMD layout avx2. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with the system allocator. 10 rounds of 9 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 116 | 48.5 | **2.39x** | 2.16 – 2.75 |
| Index build | 4 | 60.4 | 16.4 | **3.68x** | 3.13 – 3.97 |
| Index build, fff told to use every core | 4 | 41.3 | 17.4 | **2.36x** | 2.10 – 2.97 |
| Fuzzy file search | 1 | 49.7 | 13.5 | **3.67x** | 3.55 – 3.78 |
| Fuzzy file search | 4 | 19.7 | 6.06 | **3.26x** | 3.12 – 3.38 |
| File search without fuzzy text | 1 | 3.92 | 0.59 | **6.66x** | 6.46 – 6.98 |
| File search without fuzzy text | 4 | 2.41 | 0.71 | **3.41x** | 3.21 – 3.64 |
| Grep, first page of 50 | 1 | 5.59 | 2.03 | **2.75x** | 2.59 – 3.07 |
| Grep, first page of 50 | 4 | 4.54 | 0.99 | **4.61x** | 4.17 – 5.14 |
| Grep, no match (reads every file) | 1 | 56.2 | 56.3 | **1.00x** | 0.99 – 1.05 |
| Grep, no match (reads every file) | 4 | 21.7 | 20.3 | **1.07x** | 1.01 – 1.08 |
| Whole process: index and one file search | 1 | 117 | 52.2 | **2.24x** | 2.22 – 2.50 |
| Whole process: index and one file search | 4 | 67.7 | 20.7 | **3.28x** | 2.48 – 3.40 |
| Whole process: index and one grep of every file | 1 | 264 | 141 | **1.88x** | 1.65 – 1.93 |
| Whole process: index and one grep of every file | 4 | 154 | 54.6 | **2.83x** | 2.71 – 3.18 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 15.0 MB, bfff 7.4 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 1.90 | 0.61 | 3.11x |
| Fuzzy file search | `controller` | 1 | 6.09 | 1.35 | 4.51x |
| Fuzzy file search | `src/vs/workbench` | 1 | 10.7 | 1.71 | 6.26x |
| Fuzzy file search | `workbench editor` | 1 | 4.59 | 3.01 | 1.52x |
| Fuzzy file search | `contrller` | 1 | 5.22 | 1.70 | 3.07x |
| Fuzzy file search | `EditorService` | 1 | 4.65 | 2.16 | 2.16x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 16.5 | 2.99 | 5.52x |
| Fuzzy file search | `mo` | 4 | 0.93 | 0.43 | 2.18x |
| Fuzzy file search | `controller` | 4 | 2.40 | 0.60 | 3.98x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.89 | 0.78 | 5.01x |
| Fuzzy file search | `workbench editor` | 4 | 2.33 | 1.24 | 1.88x |
| Fuzzy file search | `contrller` | 4 | 2.09 | 0.73 | 2.88x |
| Fuzzy file search | `EditorService` | 4 | 1.92 | 1.01 | 1.91x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 6.16 | 1.28 | 4.82x |
| File search without fuzzy text | ` ` | 1 | 0.091 | 0.018 | 5.02x |
| File search without fuzzy text | `*.ts` | 1 | 1.31 | 0.15 | 8.52x |
| File search without fuzzy text | `src/ !test` | 1 | 2.52 | 0.42 | 6.04x |
| File search without fuzzy text | ` ` | 4 | 0.095 | 0.019 | 4.92x |
| File search without fuzzy text | `*.ts` | 4 | 1.02 | 0.17 | 5.93x |
| File search without fuzzy text | `src/ !test` | 4 | 1.29 | 0.51 | 2.51x |
| Grep, first page of 50 | `Controller` | 1 | 0.86 | 0.13 | 6.67x |
| Grep, first page of 50 | `controller` | 1 | 0.72 | 0.10 | 7.17x |
| Grep, first page of 50 | `struct` | 1 | 0.63 | 0.023 | 27.54x |
| Grep, first page of 50 | `import ` | 1 | 0.59 | 0.006 | 102.66x |
| Grep, first page of 50 | `TODO` | 1 | 2.79 | 1.77 | 1.57x |
| Grep, first page of 50 | `Controller` | 4 | 0.80 | 0.17 | 4.77x |
| Grep, first page of 50 | `controller` | 4 | 0.75 | 0.13 | 5.71x |
| Grep, first page of 50 | `struct` | 4 | 0.80 | 0.027 | 29.81x |
| Grep, first page of 50 | `import ` | 4 | 0.72 | 0.007 | 103.06x |
| Grep, first page of 50 | `TODO` | 4 | 1.46 | 0.65 | 2.24x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 56.2 | 56.3 | 1.00x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 21.7 | 20.3 | 1.07x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 351, bfff 104 (**3.37x**). Peak memory: fff 236 MB, bfff 43 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 1.13 | 0.063 | 18.01x |
| `registerSingleton` | 0.47 | 0.053 | 8.78x |
| `regsiterSingleton` | 10.2 | 0.88 | 11.59x |
| `TODO` | 1.32 | 0.12 | 11.30x |
| `Controller` | 0.53 | 0.014 | 38.48x |

A whole `bfff grep` command for a word that is nowhere: 52.7 without an index, 18.3 with one that an earlier command saved (`--indexed`, 15.6 MB; the command that saved it took 127).

Binary size, stripped: bfff 1.11 MB; the reference harness 11.2 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.03x, 1.00x, 1.04x, 1.03x, 1.00x, 1.02x, 1.01x, 1.00x.
