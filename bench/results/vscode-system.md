AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux 7.0.0-1020-azure, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with the system allocator. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 131 | 97.1 | **1.35x** | 1.33 – 1.36 |
| Index build | 2 | 88.1 | 80.0 | **1.10x** | 1.03 – 1.15 |
| Index build | 4 | 70.9 | 48.4 | **1.46x** | 1.43 – 1.53 |
| Index build, fff told to use every core | 2 | 87.7 | 80.0 | **1.10x** | 1.08 – 1.13 |
| Index build, fff told to use every core | 4 | 49.6 | 46.9 | **1.06x** | 0.99 – 1.07 |
| Fuzzy file search | 1 | 52.1 | 12.5 | **4.17x** | 4.11 – 4.21 |
| Fuzzy file search | 2 | 32.3 | 11.3 | **2.85x** | 2.84 – 2.91 |
| Fuzzy file search | 4 | 17.7 | 6.54 | **2.70x** | 2.62 – 2.74 |
| File search without fuzzy text | 1 | 3.13 | 0.53 | **5.85x** | 5.72 – 6.77 |
| File search without fuzzy text | 2 | 2.87 | 0.53 | **5.43x** | 5.31 – 5.49 |
| File search without fuzzy text | 4 | 1.81 | 0.52 | **3.46x** | 3.42 – 3.52 |
| Grep, first page of 50 | 1 | 5.60 | 2.68 | **2.09x** | 2.06 – 2.15 |
| Grep, first page of 50 | 2 | 4.45 | 1.85 | **2.40x** | 2.38 – 2.50 |
| Grep, first page of 50 | 4 | 3.00 | 1.16 | **2.59x** | 2.54 – 2.59 |
| Grep, no match (reads every file) | 1 | 64.2 | 69.4 | **0.93x** | 0.92 – 0.94 |
| Grep, no match (reads every file) | 2 | 41.2 | 44.0 | **0.93x** | 0.92 – 0.94 |
| Grep, no match (reads every file) | 4 | 22.7 | 23.5 | **0.97x** | 0.93 – 0.98 |
| Grep, all matches | 1 | 146 | 146 | **1.00x** | 0.99 – 1.02 |
| Grep, all matches | 2 | 99.0 | 99.4 | **1.00x** | 0.98 – 1.01 |
| Grep, all matches | 4 | 54.9 | 53.2 | **1.03x** | 1.02 – 1.05 |
| Whole process: index and one file search | 1 | 136 | 96.8 | **1.41x** | 1.38 – 1.43 |
| Whole process: index and one file search | 2 | 90.4 | 79.5 | **1.14x** | 1.10 – 1.18 |
| Whole process: index and one file search | 4 | 71.6 | 48.9 | **1.46x** | 1.44 – 1.65 |
| Whole process: index and one grep of every file | 1 | 320 | 215 | **1.49x** | 1.48 – 1.51 |
| Whole process: index and one grep of every file | 2 | 236 | 151 | **1.56x** | 1.47 – 1.59 |
| Whole process: index and one grep of every file | 4 | 181 | 90.7 | **2.00x** | 1.92 – 2.05 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 13.7 MB, bfff 7.4 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 2.19 | 0.80 | 2.73x |
| Fuzzy file search | `controller` | 1 | 6.42 | 1.21 | 5.31x |
| Fuzzy file search | `src/vs/workbench` | 1 | 11.7 | 1.60 | 7.32x |
| Fuzzy file search | `workbench editor` | 1 | 5.20 | 2.65 | 1.96x |
| Fuzzy file search | `contrller` | 1 | 5.83 | 1.42 | 4.09x |
| Fuzzy file search | `EditorService` | 1 | 4.04 | 1.84 | 2.19x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 16.7 | 2.96 | 5.64x |
| Fuzzy file search | `mo` | 2 | 1.73 | 0.79 | 2.21x |
| Fuzzy file search | `controller` | 2 | 3.96 | 1.10 | 3.60x |
| Fuzzy file search | `src/vs/workbench` | 2 | 6.83 | 1.43 | 4.79x |
| Fuzzy file search | `workbench editor` | 2 | 3.37 | 2.41 | 1.40x |
| Fuzzy file search | `contrller` | 2 | 3.56 | 1.27 | 2.81x |
| Fuzzy file search | `EditorService` | 2 | 2.68 | 1.70 | 1.58x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 2 | 10.1 | 2.63 | 3.85x |
| Fuzzy file search | `mo` | 4 | 0.93 | 0.54 | 1.74x |
| Fuzzy file search | `controller` | 4 | 2.08 | 0.63 | 3.30x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.59 | 0.80 | 4.52x |
| Fuzzy file search | `workbench editor` | 4 | 2.09 | 1.36 | 1.53x |
| Fuzzy file search | `contrller` | 4 | 1.85 | 0.73 | 2.53x |
| Fuzzy file search | `EditorService` | 4 | 1.55 | 0.98 | 1.58x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 5.55 | 1.50 | 3.70x |
| File search without fuzzy text | ` ` | 1 | 0.065 | 0.018 | 3.58x |
| File search without fuzzy text | `*.ts` | 1 | 0.95 | 0.15 | 6.17x |
| File search without fuzzy text | `src/ !test` | 1 | 2.12 | 0.36 | 5.83x |
| File search without fuzzy text | ` ` | 2 | 0.064 | 0.018 | 3.51x |
| File search without fuzzy text | `*.ts` | 2 | 0.98 | 0.15 | 6.46x |
| File search without fuzzy text | `src/ !test` | 2 | 1.82 | 0.36 | 5.09x |
| File search without fuzzy text | ` ` | 4 | 0.063 | 0.018 | 3.56x |
| File search without fuzzy text | `*.ts` | 4 | 0.69 | 0.15 | 4.60x |
| File search without fuzzy text | `src/ !test` | 4 | 1.06 | 0.36 | 2.98x |
| Grep, first page of 50 | `Controller` | 1 | 1.27 | 0.55 | 2.31x |
| Grep, first page of 50 | `controller` | 1 | 1.49 | 0.57 | 2.62x |
| Grep, first page of 50 | `struct` | 1 | 0.31 | 0.037 | 8.23x |
| Grep, first page of 50 | `import ` | 1 | 0.27 | 0.030 | 8.99x |
| Grep, first page of 50 | `TODO` | 1 | 2.26 | 1.49 | 1.52x |
| Grep, first page of 50 | `Controller` | 2 | 1.00 | 0.39 | 2.52x |
| Grep, first page of 50 | `controller` | 2 | 1.18 | 0.46 | 2.58x |
| Grep, first page of 50 | `struct` | 2 | 0.30 | 0.037 | 8.02x |
| Grep, first page of 50 | `import ` | 2 | 0.33 | 0.030 | 10.88x |
| Grep, first page of 50 | `TODO` | 2 | 1.65 | 0.94 | 1.76x |
| Grep, first page of 50 | `Controller` | 4 | 0.68 | 0.27 | 2.51x |
| Grep, first page of 50 | `controller` | 4 | 0.75 | 0.26 | 2.84x |
| Grep, first page of 50 | `struct` | 4 | 0.31 | 0.037 | 8.34x |
| Grep, first page of 50 | `import ` | 4 | 0.28 | 0.030 | 9.33x |
| Grep, first page of 50 | `TODO` | 4 | 0.99 | 0.56 | 1.76x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 64.2 | 69.4 | 0.93x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 41.2 | 44.0 | 0.93x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 22.7 | 23.5 | 0.97x |
| Grep, all matches | `Controller` | 1 | 69.3 | 72.0 | 0.96x |
| Grep, all matches | `controller` | 1 | 77.0 | 74.3 | 1.04x |
| Grep, all matches | `Controller` | 2 | 47.1 | 48.5 | 0.97x |
| Grep, all matches | `controller` | 2 | 51.9 | 50.9 | 1.02x |
| Grep, all matches | `Controller` | 4 | 26.0 | 25.9 | 1.00x |
| Grep, all matches | `controller` | 4 | 28.9 | 27.2 | 1.06x |

### Against fff with its content index

fff's Neovim plugin and MCP server build a bigram index of all file contents at startup, which bfff does not have. Time until ready (4 threads): fff 322, bfff 49.8. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 0.37 | 24.2 | 0.02x |
| `registerSingleton` | 0.36 | 1.00 | 0.36x |
| `Controller` | 0.34 | 0.28 | 1.21x |

Binary size, stripped: bfff 1.03 MB; the reference harness 11.2 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 0.98x, 1.00x, 1.00x, 1.00x, 1.01x, 0.99x, 1.01x, 0.99x, 1.01x, 1.00x, 0.99x, 1.01x.
