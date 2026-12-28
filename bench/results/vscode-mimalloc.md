AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux 7.0.0-1020-azure, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 125 | 92.9 | **1.35x** | 1.31 – 1.38 |
| Index build | 2 | 83.8 | 81.7 | **1.03x** | 1.00 – 1.24 |
| Index build | 4 | 75.9 | 49.5 | **1.53x** | 1.44 – 1.61 |
| Index build, fff told to use every core | 2 | 84.9 | 80.8 | **1.05x** | 1.01 – 1.07 |
| Index build, fff told to use every core | 4 | 59.9 | 49.4 | **1.21x** | 1.18 – 1.23 |
| Fuzzy file search | 1 | 51.9 | 12.5 | **4.13x** | 4.08 – 4.16 |
| Fuzzy file search | 2 | 31.9 | 11.3 | **2.82x** | 2.79 – 2.86 |
| Fuzzy file search | 4 | 17.5 | 6.52 | **2.69x** | 2.63 – 2.74 |
| File search without fuzzy text | 1 | 2.89 | 0.53 | **5.48x** | 5.38 – 5.50 |
| File search without fuzzy text | 2 | 2.37 | 0.52 | **4.60x** | 4.53 – 4.70 |
| File search without fuzzy text | 4 | 1.44 | 0.51 | **2.81x** | 2.79 – 2.86 |
| Grep, first page of 50 | 1 | 5.75 | 2.66 | **2.16x** | 2.12 – 2.22 |
| Grep, first page of 50 | 2 | 4.32 | 1.85 | **2.34x** | 2.31 – 2.39 |
| Grep, first page of 50 | 4 | 2.86 | 1.15 | **2.48x** | 2.43 – 2.50 |
| Grep, no match (reads every file) | 1 | 65.0 | 69.5 | **0.94x** | 0.93 – 0.95 |
| Grep, no match (reads every file) | 2 | 42.8 | 45.8 | **0.94x** | 0.93 – 0.94 |
| Grep, no match (reads every file) | 4 | 23.9 | 24.0 | **0.99x** | 0.98 – 1.01 |
| Grep, all matches | 1 | 147 | 147 | **1.00x** | 0.98 – 1.02 |
| Grep, all matches | 2 | 95.4 | 96.4 | **0.99x** | 0.98 – 1.00 |
| Grep, all matches | 4 | 52.4 | 51.7 | **1.01x** | 0.99 – 1.03 |
| Whole process: index and one file search | 1 | 128 | 94.3 | **1.35x** | 1.34 – 1.37 |
| Whole process: index and one file search | 2 | 88.2 | 80.8 | **1.09x** | 1.05 – 1.14 |
| Whole process: index and one file search | 4 | 76.8 | 46.7 | **1.65x** | 1.51 – 1.71 |
| Whole process: index and one grep of every file | 1 | 315 | 216 | **1.45x** | 1.45 – 1.47 |
| Whole process: index and one grep of every file | 2 | 239 | 163 | **1.47x** | 1.44 – 1.51 |
| Whole process: index and one grep of every file | 4 | 184 | 89.0 | **2.07x** | 2.05 – 2.08 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 53.2 MB, bfff 7.4 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 2.17 | 0.80 | 2.71x |
| Fuzzy file search | `controller` | 1 | 6.41 | 1.22 | 5.25x |
| Fuzzy file search | `src/vs/workbench` | 1 | 11.8 | 1.60 | 7.38x |
| Fuzzy file search | `workbench editor` | 1 | 5.17 | 2.68 | 1.93x |
| Fuzzy file search | `contrller` | 1 | 5.80 | 1.44 | 4.01x |
| Fuzzy file search | `EditorService` | 1 | 4.01 | 1.85 | 2.17x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 16.5 | 2.96 | 5.57x |
| Fuzzy file search | `mo` | 2 | 1.73 | 0.78 | 2.20x |
| Fuzzy file search | `controller` | 2 | 3.96 | 1.11 | 3.58x |
| Fuzzy file search | `src/vs/workbench` | 2 | 6.73 | 1.42 | 4.76x |
| Fuzzy file search | `workbench editor` | 2 | 3.35 | 2.40 | 1.40x |
| Fuzzy file search | `contrller` | 2 | 3.56 | 1.28 | 2.78x |
| Fuzzy file search | `EditorService` | 2 | 2.66 | 1.70 | 1.57x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 2 | 9.93 | 2.63 | 3.78x |
| Fuzzy file search | `mo` | 4 | 0.92 | 0.54 | 1.71x |
| Fuzzy file search | `controller` | 4 | 2.07 | 0.64 | 3.24x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.57 | 0.80 | 4.49x |
| Fuzzy file search | `workbench editor` | 4 | 2.09 | 1.36 | 1.53x |
| Fuzzy file search | `contrller` | 4 | 1.85 | 0.74 | 2.48x |
| Fuzzy file search | `EditorService` | 4 | 1.53 | 0.96 | 1.59x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 5.51 | 1.47 | 3.74x |
| File search without fuzzy text | ` ` | 1 | 0.070 | 0.018 | 3.94x |
| File search without fuzzy text | `*.ts` | 1 | 0.86 | 0.15 | 5.70x |
| File search without fuzzy text | `src/ !test` | 1 | 1.95 | 0.36 | 5.46x |
| File search without fuzzy text | ` ` | 2 | 0.070 | 0.018 | 3.97x |
| File search without fuzzy text | `*.ts` | 2 | 0.76 | 0.15 | 5.13x |
| File search without fuzzy text | `src/ !test` | 2 | 1.54 | 0.35 | 4.40x |
| File search without fuzzy text | ` ` | 4 | 0.068 | 0.018 | 3.87x |
| File search without fuzzy text | `*.ts` | 4 | 0.50 | 0.15 | 3.43x |
| File search without fuzzy text | `src/ !test` | 4 | 0.87 | 0.35 | 2.49x |
| Grep, first page of 50 | `Controller` | 1 | 1.24 | 0.53 | 2.32x |
| Grep, first page of 50 | `controller` | 1 | 1.49 | 0.56 | 2.66x |
| Grep, first page of 50 | `struct` | 1 | 0.29 | 0.036 | 8.09x |
| Grep, first page of 50 | `import ` | 1 | 0.26 | 0.029 | 8.83x |
| Grep, first page of 50 | `TODO` | 1 | 2.48 | 1.51 | 1.65x |
| Grep, first page of 50 | `Controller` | 2 | 0.95 | 0.39 | 2.42x |
| Grep, first page of 50 | `controller` | 2 | 1.09 | 0.45 | 2.42x |
| Grep, first page of 50 | `struct` | 2 | 0.28 | 0.036 | 7.66x |
| Grep, first page of 50 | `import ` | 2 | 0.30 | 0.029 | 10.05x |
| Grep, first page of 50 | `TODO` | 2 | 1.71 | 0.94 | 1.81x |
| Grep, first page of 50 | `Controller` | 4 | 0.63 | 0.26 | 2.39x |
| Grep, first page of 50 | `controller` | 4 | 0.68 | 0.27 | 2.58x |
| Grep, first page of 50 | `struct` | 4 | 0.29 | 0.036 | 8.22x |
| Grep, first page of 50 | `import ` | 4 | 0.26 | 0.029 | 9.13x |
| Grep, first page of 50 | `TODO` | 4 | 0.99 | 0.56 | 1.77x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 65.0 | 69.5 | 0.94x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 42.8 | 45.8 | 0.94x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 23.9 | 24.0 | 0.99x |
| Grep, all matches | `Controller` | 1 | 69.5 | 72.2 | 0.96x |
| Grep, all matches | `controller` | 1 | 77.4 | 74.4 | 1.04x |
| Grep, all matches | `Controller` | 2 | 45.5 | 47.0 | 0.97x |
| Grep, all matches | `controller` | 2 | 49.9 | 49.4 | 1.01x |
| Grep, all matches | `Controller` | 4 | 25.0 | 25.1 | 1.00x |
| Grep, all matches | `controller` | 4 | 27.5 | 26.6 | 1.03x |

### Against fff with its content index

fff's Neovim plugin and MCP server build a bigram index of all file contents at startup, which bfff does not have. Time until ready (4 threads): fff 311, bfff 46.2. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 0.38 | 23.8 | 0.02x |
| `registerSingleton` | 0.36 | 1.04 | 0.35x |
| `Controller` | 0.34 | 0.28 | 1.22x |

Binary size, stripped: bfff 1.03 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.01x, 1.00x, 0.99x, 1.01x, 1.00x, 1.02x.
