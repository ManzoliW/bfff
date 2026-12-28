AMD EPYC 9V74 80-Core Processor, 4 CPUs, Linux 7.0.0-1020-azure, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 148 | 107 | **1.39x** | 1.30 – 1.41 |
| Index build | 2 | 93.1 | 93.2 | **1.00x** | 1.00 – 1.15 |
| Index build | 4 | 85.6 | 54.4 | **1.57x** | 1.49 – 1.61 |
| Index build, fff told to use every core | 2 | 92.4 | 88.7 | **1.04x** | 0.99 – 1.11 |
| Index build, fff told to use every core | 4 | 65.5 | 52.6 | **1.24x** | 1.18 – 1.28 |
| Fuzzy file search | 1 | 62.5 | 16.8 | **3.73x** | 3.67 – 3.75 |
| Fuzzy file search | 2 | 41.7 | 16.1 | **2.60x** | 2.59 – 2.60 |
| Fuzzy file search | 4 | 22.6 | 8.98 | **2.52x** | 2.50 – 2.54 |
| File search without fuzzy text | 1 | 3.64 | 0.70 | **5.19x** | 5.16 – 5.22 |
| File search without fuzzy text | 2 | 2.96 | 0.70 | **4.21x** | 4.18 – 4.24 |
| File search without fuzzy text | 4 | 1.74 | 0.70 | **2.48x** | 2.45 – 2.50 |
| Grep, first page of 50 | 1 | 8.39 | 3.80 | **2.21x** | 2.09 – 2.36 |
| Grep, first page of 50 | 2 | 6.22 | 2.74 | **2.27x** | 2.23 – 2.37 |
| Grep, first page of 50 | 4 | 4.11 | 1.61 | **2.56x** | 2.53 – 2.57 |
| Grep, no match (reads every file) | 1 | 79.0 | 84.8 | **0.93x** | 0.93 – 0.94 |
| Grep, no match (reads every file) | 2 | 49.5 | 52.4 | **0.94x** | 0.94 – 0.95 |
| Grep, no match (reads every file) | 4 | 27.2 | 28.2 | **0.97x** | 0.93 – 0.98 |
| Grep, all matches | 1 | 173 | 176 | **0.99x** | 0.99 – 0.99 |
| Grep, all matches | 2 | 111 | 112 | **0.99x** | 0.99 – 0.99 |
| Grep, all matches | 4 | 59.6 | 61.3 | **0.97x** | 0.96 – 0.98 |
| Whole process: index and one file search | 1 | 155 | 112 | **1.38x** | 1.38 – 1.47 |
| Whole process: index and one file search | 2 | 105 | 94.3 | **1.11x** | 1.10 – 1.15 |
| Whole process: index and one file search | 4 | 91.0 | 58.3 | **1.56x** | 1.58 – 1.68 |
| Whole process: index and one grep of every file | 1 | 378 | 263 | **1.44x** | 1.43 – 1.46 |
| Whole process: index and one grep of every file | 2 | 280 | 193 | **1.45x** | 1.43 – 1.51 |
| Whole process: index and one grep of every file | 4 | 219 | 106 | **2.05x** | 2.00 – 2.11 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 55.1 MB, bfff 7.6 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 3.23 | 1.05 | 3.07x |
| Fuzzy file search | `controller` | 1 | 7.70 | 1.63 | 4.73x |
| Fuzzy file search | `src/vs/workbench` | 1 | 13.7 | 2.16 | 6.34x |
| Fuzzy file search | `workbench editor` | 1 | 6.35 | 3.61 | 1.76x |
| Fuzzy file search | `contrller` | 1 | 7.02 | 1.90 | 3.71x |
| Fuzzy file search | `EditorService` | 1 | 5.12 | 2.37 | 2.16x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 19.3 | 4.04 | 4.79x |
| Fuzzy file search | `mo` | 2 | 2.30 | 1.08 | 2.12x |
| Fuzzy file search | `controller` | 2 | 5.20 | 1.55 | 3.36x |
| Fuzzy file search | `src/vs/workbench` | 2 | 8.75 | 2.06 | 4.25x |
| Fuzzy file search | `workbench editor` | 2 | 4.45 | 3.41 | 1.30x |
| Fuzzy file search | `contrller` | 2 | 4.66 | 1.78 | 2.62x |
| Fuzzy file search | `EditorService` | 2 | 3.53 | 2.30 | 1.54x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 2 | 12.9 | 3.88 | 3.32x |
| Fuzzy file search | `mo` | 4 | 1.27 | 0.71 | 1.79x |
| Fuzzy file search | `controller` | 4 | 2.73 | 0.86 | 3.17x |
| Fuzzy file search | `src/vs/workbench` | 4 | 4.56 | 1.11 | 4.10x |
| Fuzzy file search | `workbench editor` | 4 | 2.71 | 1.89 | 1.43x |
| Fuzzy file search | `contrller` | 4 | 2.43 | 1.00 | 2.43x |
| Fuzzy file search | `EditorService` | 4 | 1.98 | 1.28 | 1.55x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 6.96 | 2.13 | 3.27x |
| File search without fuzzy text | ` ` | 1 | 0.11 | 0.026 | 4.21x |
| File search without fuzzy text | `*.ts` | 1 | 1.02 | 0.21 | 4.99x |
| File search without fuzzy text | `src/ !test` | 1 | 2.51 | 0.47 | 5.34x |
| File search without fuzzy text | ` ` | 2 | 0.11 | 0.026 | 4.20x |
| File search without fuzzy text | `*.ts` | 2 | 0.91 | 0.21 | 4.42x |
| File search without fuzzy text | `src/ !test` | 2 | 1.94 | 0.47 | 4.12x |
| File search without fuzzy text | ` ` | 4 | 0.11 | 0.026 | 4.19x |
| File search without fuzzy text | `*.ts` | 4 | 0.57 | 0.21 | 2.77x |
| File search without fuzzy text | `src/ !test` | 4 | 1.06 | 0.47 | 2.25x |
| Grep, first page of 50 | `Controller` | 1 | 1.80 | 0.70 | 2.59x |
| Grep, first page of 50 | `controller` | 1 | 2.13 | 0.79 | 2.70x |
| Grep, first page of 50 | `struct` | 1 | 0.42 | 0.046 | 9.09x |
| Grep, first page of 50 | `import ` | 1 | 0.37 | 0.035 | 10.71x |
| Grep, first page of 50 | `TODO` | 1 | 3.67 | 2.23 | 1.64x |
| Grep, first page of 50 | `Controller` | 2 | 1.40 | 0.58 | 2.41x |
| Grep, first page of 50 | `controller` | 2 | 1.52 | 0.65 | 2.34x |
| Grep, first page of 50 | `struct` | 2 | 0.40 | 0.046 | 8.75x |
| Grep, first page of 50 | `import ` | 2 | 0.43 | 0.035 | 12.50x |
| Grep, first page of 50 | `TODO` | 2 | 2.46 | 1.42 | 1.73x |
| Grep, first page of 50 | `Controller` | 4 | 0.91 | 0.35 | 2.60x |
| Grep, first page of 50 | `controller` | 4 | 0.96 | 0.39 | 2.46x |
| Grep, first page of 50 | `struct` | 4 | 0.42 | 0.046 | 9.14x |
| Grep, first page of 50 | `import ` | 4 | 0.39 | 0.035 | 11.15x |
| Grep, first page of 50 | `TODO` | 4 | 1.43 | 0.78 | 1.82x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 79.0 | 84.8 | 0.93x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 49.5 | 52.4 | 0.94x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 27.2 | 28.2 | 0.97x |
| Grep, all matches | `Controller` | 1 | 81.9 | 85.6 | 0.96x |
| Grep, all matches | `controller` | 1 | 91.1 | 90.0 | 1.01x |
| Grep, all matches | `Controller` | 2 | 52.9 | 53.6 | 0.99x |
| Grep, all matches | `controller` | 2 | 58.3 | 58.7 | 0.99x |
| Grep, all matches | `Controller` | 4 | 28.3 | 29.6 | 0.96x |
| Grep, all matches | `controller` | 4 | 31.3 | 31.7 | 0.99x |

### Against fff with its content index

fff's Neovim plugin and MCP server build a bigram index of all file contents at startup, which bfff does not have. Time until ready (4 threads): fff 408, bfff 54.1. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 0.54 | 28.7 | 0.02x |
| `registerSingleton` | 0.51 | 1.44 | 0.35x |
| `Controller` | 0.47 | 0.36 | 1.29x |

Binary size, stripped: bfff 1.03 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 0.99x, 1.00x, 1.00x, 1.00x.
