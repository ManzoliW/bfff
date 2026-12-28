Intel(R) Xeon(R) 6975P-C, 4 CPUs, Linux 7.0.0-1018-aws, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with the system allocator. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 88.3 | 57.3 | **1.54x** | 1.52 – 1.60 |
| Index build | 2 | 54.7 | 38.1 | **1.44x** | 1.41 – 1.51 |
| Index build | 4 | 54.5 | 29.2 | **1.87x** | 1.85 – 2.31 |
| Index build, fff told to use every core | 2 | 55.5 | 37.8 | **1.47x** | 1.43 – 1.77 |
| Index build, fff told to use every core | 4 | 43.5 | 28.1 | **1.55x** | 1.49 – 1.60 |
| Fuzzy file search | 1 | 47.6 | 15.3 | **3.11x** | 3.10 – 3.12 |
| Fuzzy file search | 2 | 25.6 | 8.66 | **2.96x** | 2.93 – 2.98 |
| Fuzzy file search | 4 | 17.6 | 8.19 | **2.15x** | 2.13 – 2.17 |
| File search without fuzzy text | 1 | 4.37 | 0.68 | **6.45x** | 6.09 – 6.50 |
| File search without fuzzy text | 2 | 3.06 | 0.68 | **4.49x** | 4.39 – 4.54 |
| File search without fuzzy text | 4 | 2.51 | 0.68 | **3.69x** | 3.53 – 3.74 |
| Grep, first page of 50 | 1 | 5.44 | 2.25 | **2.42x** | 2.41 – 2.43 |
| Grep, first page of 50 | 2 | 4.34 | 1.58 | **2.74x** | 2.70 – 2.77 |
| Grep, first page of 50 | 4 | 3.52 | 1.28 | **2.74x** | 2.70 – 2.75 |
| Grep, no match (reads every file) | 1 | 58.9 | 59.0 | **1.00x** | 0.99 – 1.00 |
| Grep, no match (reads every file) | 2 | 32.5 | 32.8 | **0.99x** | 0.97 – 1.01 |
| Grep, no match (reads every file) | 4 | 21.8 | 21.9 | **0.99x** | 0.98 – 1.00 |
| Grep, all matches | 1 | 136 | 130 | **1.05x** | 1.04 – 1.06 |
| Grep, all matches | 2 | 76.3 | 73.8 | **1.03x** | 1.02 – 1.04 |
| Grep, all matches | 4 | 51.4 | 50.7 | **1.01x** | 1.00 – 1.03 |
| Whole process: index and one file search | 1 | 88.5 | 54.8 | **1.61x** | 1.61 – 1.71 |
| Whole process: index and one file search | 2 | 58.9 | 37.5 | **1.57x** | 1.47 – 1.99 |
| Whole process: index and one file search | 4 | 70.3 | 30.0 | **2.35x** | 1.92 – 2.53 |
| Whole process: index and one grep of every file | 1 | 217 | 147 | **1.48x** | 1.48 – 1.50 |
| Whole process: index and one grep of every file | 2 | 152 | 91.1 | **1.67x** | 1.58 – 1.66 |
| Whole process: index and one grep of every file | 4 | 134 | 69.3 | **1.94x** | 1.91 – 1.99 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 14.0 MB, bfff 7.5 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 2.35 | 0.99 | 2.37x |
| Fuzzy file search | `controller` | 1 | 5.70 | 1.61 | 3.55x |
| Fuzzy file search | `src/vs/workbench` | 1 | 10.6 | 2.09 | 5.07x |
| Fuzzy file search | `workbench editor` | 1 | 4.62 | 3.11 | 1.48x |
| Fuzzy file search | `contrller` | 1 | 5.00 | 1.82 | 2.75x |
| Fuzzy file search | `EditorService` | 1 | 4.20 | 2.25 | 1.86x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 15.2 | 3.46 | 4.39x |
| Fuzzy file search | `mo` | 2 | 1.32 | 0.64 | 2.08x |
| Fuzzy file search | `controller` | 2 | 3.17 | 0.90 | 3.53x |
| Fuzzy file search | `src/vs/workbench` | 2 | 5.53 | 1.13 | 4.88x |
| Fuzzy file search | `workbench editor` | 2 | 2.81 | 1.73 | 1.62x |
| Fuzzy file search | `contrller` | 2 | 2.67 | 1.01 | 2.64x |
| Fuzzy file search | `EditorService` | 2 | 2.30 | 1.39 | 1.65x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 2 | 7.82 | 1.86 | 4.21x |
| Fuzzy file search | `mo` | 4 | 1.02 | 0.65 | 1.58x |
| Fuzzy file search | `controller` | 4 | 2.12 | 0.86 | 2.48x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.48 | 1.07 | 3.25x |
| Fuzzy file search | `workbench editor` | 4 | 2.16 | 1.63 | 1.32x |
| Fuzzy file search | `contrller` | 4 | 1.83 | 0.97 | 1.88x |
| Fuzzy file search | `EditorService` | 4 | 1.72 | 1.23 | 1.40x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 5.29 | 1.77 | 2.98x |
| File search without fuzzy text | ` ` | 1 | 0.086 | 0.020 | 4.26x |
| File search without fuzzy text | `*.ts` | 1 | 1.50 | 0.19 | 7.75x |
| File search without fuzzy text | `src/ !test` | 1 | 2.78 | 0.46 | 6.01x |
| File search without fuzzy text | ` ` | 2 | 0.086 | 0.020 | 4.33x |
| File search without fuzzy text | `*.ts` | 2 | 1.18 | 0.20 | 6.02x |
| File search without fuzzy text | `src/ !test` | 2 | 1.79 | 0.46 | 3.85x |
| File search without fuzzy text | ` ` | 4 | 0.086 | 0.020 | 4.30x |
| File search without fuzzy text | `*.ts` | 4 | 1.00 | 0.20 | 5.05x |
| File search without fuzzy text | `src/ !test` | 4 | 1.43 | 0.46 | 3.08x |
| Grep, first page of 50 | `Controller` | 1 | 1.28 | 0.48 | 2.66x |
| Grep, first page of 50 | `controller` | 1 | 1.49 | 0.52 | 2.84x |
| Grep, first page of 50 | `struct` | 1 | 0.35 | 0.021 | 16.27x |
| Grep, first page of 50 | `import ` | 1 | 0.30 | 0.014 | 21.78x |
| Grep, first page of 50 | `TODO` | 1 | 2.03 | 1.21 | 1.68x |
| Grep, first page of 50 | `Controller` | 2 | 1.00 | 0.38 | 2.62x |
| Grep, first page of 50 | `controller` | 2 | 1.15 | 0.38 | 2.99x |
| Grep, first page of 50 | `struct` | 2 | 0.33 | 0.021 | 15.37x |
| Grep, first page of 50 | `import ` | 2 | 0.40 | 0.014 | 28.75x |
| Grep, first page of 50 | `TODO` | 2 | 1.47 | 0.79 | 1.87x |
| Grep, first page of 50 | `Controller` | 4 | 0.79 | 0.30 | 2.61x |
| Grep, first page of 50 | `controller` | 4 | 0.89 | 0.33 | 2.71x |
| Grep, first page of 50 | `struct` | 4 | 0.38 | 0.022 | 17.36x |
| Grep, first page of 50 | `import ` | 4 | 0.35 | 0.014 | 25.26x |
| Grep, first page of 50 | `TODO` | 4 | 1.11 | 0.62 | 1.80x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 58.9 | 59.0 | 1.00x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 32.5 | 32.8 | 0.99x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 21.8 | 21.9 | 0.99x |
| Grep, all matches | `Controller` | 1 | 61.8 | 59.0 | 1.05x |
| Grep, all matches | `controller` | 1 | 73.9 | 70.5 | 1.05x |
| Grep, all matches | `Controller` | 2 | 34.9 | 33.7 | 1.04x |
| Grep, all matches | `controller` | 2 | 41.4 | 40.1 | 1.03x |
| Grep, all matches | `Controller` | 4 | 23.8 | 23.4 | 1.02x |
| Grep, all matches | `controller` | 4 | 27.6 | 27.3 | 1.01x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 351, bfff 162 (**2.16x**). Peak memory: fff 221 MB, bfff 44 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 0.63 | 0.44 | 1.42x |
| `registerSingleton` | 0.56 | 0.29 | 1.96x |
| `regsiterSingleton` | 8.22 | 0.41 | 19.96x |
| `TODO` | 0.66 | 0.27 | 2.40x |
| `Controller` | 0.47 | 0.10 | 4.66x |

A whole `bfff grep` command for a word that is nowhere: 67.6 without an index, 35.2 with one that an earlier command saved (`--indexed`, 15.7 MB; the command that saved it took 180).

Binary size, stripped: bfff 1.10 MB; the reference harness 11.2 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 0.99x, 1.00x, 1.01x, 1.00x, 1.00x, 1.01x, 1.01x.
