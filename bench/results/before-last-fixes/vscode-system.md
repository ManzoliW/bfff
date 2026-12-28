Intel(R) Xeon(R) 6975P-C, 4 CPUs, Linux 7.0.0-1018-aws, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with the system allocator. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 82.0 | 49.8 | **1.65x** | 1.57 – 1.65 |
| Index build | 2 | 51.8 | 36.8 | **1.41x** | 1.38 – 1.59 |
| Index build | 4 | 51.8 | 28.4 | **1.82x** | 1.77 – 2.40 |
| Index build, fff told to use every core | 2 | 54.7 | 35.2 | **1.55x** | 1.41 – 1.97 |
| Index build, fff told to use every core | 4 | 41.3 | 27.1 | **1.52x** | 1.47 – 1.65 |
| Fuzzy file search | 1 | 47.7 | 15.2 | **3.13x** | 3.13 – 3.14 |
| Fuzzy file search | 2 | 25.8 | 8.63 | **2.99x** | 2.96 – 3.00 |
| Fuzzy file search | 4 | 17.6 | 8.15 | **2.17x** | 2.16 – 2.18 |
| File search without fuzzy text | 1 | 4.40 | 0.68 | **6.49x** | 6.11 – 6.53 |
| File search without fuzzy text | 2 | 3.02 | 0.68 | **4.46x** | 4.37 – 4.53 |
| File search without fuzzy text | 4 | 2.51 | 0.69 | **3.61x** | 3.42 – 3.69 |
| Grep, first page of 50 | 1 | 5.29 | 2.24 | **2.36x** | 2.35 – 2.38 |
| Grep, first page of 50 | 2 | 4.24 | 1.50 | **2.82x** | 2.79 – 2.84 |
| Grep, first page of 50 | 4 | 3.44 | 1.23 | **2.81x** | 2.79 – 2.82 |
| Grep, no match (reads every file) | 1 | 60.0 | 61.7 | **0.97x** | 0.97 – 0.98 |
| Grep, no match (reads every file) | 2 | 32.7 | 34.2 | **0.96x** | 0.94 – 0.98 |
| Grep, no match (reads every file) | 4 | 23.4 | 22.5 | **1.04x** | 1.02 – 1.05 |
| Grep, all matches | 1 | 139 | 135 | **1.03x** | 1.02 – 1.04 |
| Grep, all matches | 2 | 75.8 | 75.2 | **1.01x** | 1.00 – 1.02 |
| Grep, all matches | 4 | 50.9 | 50.5 | **1.01x** | 1.00 – 1.01 |
| Whole process: index and one file search | 1 | 93.4 | 57.3 | **1.63x** | 1.62 – 1.65 |
| Whole process: index and one file search | 2 | 59.2 | 38.7 | **1.53x** | 1.44 – 1.92 |
| Whole process: index and one file search | 4 | 56.2 | 30.9 | **1.82x** | 1.77 – 2.12 |
| Whole process: index and one grep of every file | 1 | 212 | 142 | **1.49x** | 1.49 – 1.52 |
| Whole process: index and one grep of every file | 2 | 147 | 89.7 | **1.64x** | 1.58 – 1.70 |
| Whole process: index and one grep of every file | 4 | 123 | 67.5 | **1.82x** | 1.79 – 1.89 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 14.2 MB, bfff 7.5 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 2.36 | 0.97 | 2.43x |
| Fuzzy file search | `controller` | 1 | 5.71 | 1.60 | 3.58x |
| Fuzzy file search | `src/vs/workbench` | 1 | 10.6 | 2.08 | 5.09x |
| Fuzzy file search | `workbench editor` | 1 | 4.63 | 3.09 | 1.50x |
| Fuzzy file search | `contrller` | 1 | 5.00 | 1.80 | 2.78x |
| Fuzzy file search | `EditorService` | 1 | 4.21 | 2.24 | 1.88x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 15.2 | 3.45 | 4.40x |
| Fuzzy file search | `mo` | 2 | 1.33 | 0.63 | 2.11x |
| Fuzzy file search | `controller` | 2 | 3.18 | 0.90 | 3.55x |
| Fuzzy file search | `src/vs/workbench` | 2 | 5.57 | 1.12 | 4.97x |
| Fuzzy file search | `workbench editor` | 2 | 2.83 | 1.73 | 1.64x |
| Fuzzy file search | `contrller` | 2 | 2.69 | 1.01 | 2.66x |
| Fuzzy file search | `EditorService` | 2 | 2.31 | 1.38 | 1.68x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 2 | 7.84 | 1.86 | 4.21x |
| Fuzzy file search | `mo` | 4 | 1.02 | 0.63 | 1.61x |
| Fuzzy file search | `controller` | 4 | 2.13 | 0.85 | 2.50x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.47 | 1.07 | 3.25x |
| Fuzzy file search | `workbench editor` | 4 | 2.17 | 1.63 | 1.33x |
| Fuzzy file search | `contrller` | 4 | 1.83 | 0.96 | 1.92x |
| Fuzzy file search | `EditorService` | 4 | 1.72 | 1.23 | 1.40x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 5.30 | 1.78 | 2.98x |
| File search without fuzzy text | ` ` | 1 | 0.086 | 0.020 | 4.27x |
| File search without fuzzy text | `*.ts` | 1 | 1.50 | 0.19 | 7.71x |
| File search without fuzzy text | `src/ !test` | 1 | 2.81 | 0.46 | 6.08x |
| File search without fuzzy text | ` ` | 2 | 0.087 | 0.020 | 4.34x |
| File search without fuzzy text | `*.ts` | 2 | 1.17 | 0.19 | 6.04x |
| File search without fuzzy text | `src/ !test` | 2 | 1.77 | 0.46 | 3.80x |
| File search without fuzzy text | ` ` | 4 | 0.088 | 0.020 | 4.35x |
| File search without fuzzy text | `*.ts` | 4 | 1.00 | 0.21 | 4.82x |
| File search without fuzzy text | `src/ !test` | 4 | 1.42 | 0.47 | 3.04x |
| Grep, first page of 50 | `Controller` | 1 | 1.22 | 0.47 | 2.61x |
| Grep, first page of 50 | `controller` | 1 | 1.46 | 0.55 | 2.67x |
| Grep, first page of 50 | `struct` | 1 | 0.34 | 0.023 | 15.05x |
| Grep, first page of 50 | `import ` | 1 | 0.30 | 0.014 | 21.15x |
| Grep, first page of 50 | `TODO` | 1 | 1.96 | 1.19 | 1.65x |
| Grep, first page of 50 | `Controller` | 2 | 0.97 | 0.36 | 2.71x |
| Grep, first page of 50 | `controller` | 2 | 1.13 | 0.36 | 3.13x |
| Grep, first page of 50 | `struct` | 2 | 0.33 | 0.023 | 14.45x |
| Grep, first page of 50 | `import ` | 2 | 0.39 | 0.014 | 27.73x |
| Grep, first page of 50 | `TODO` | 2 | 1.42 | 0.75 | 1.90x |
| Grep, first page of 50 | `Controller` | 4 | 0.78 | 0.28 | 2.78x |
| Grep, first page of 50 | `controller` | 4 | 0.88 | 0.32 | 2.72x |
| Grep, first page of 50 | `struct` | 4 | 0.37 | 0.023 | 16.09x |
| Grep, first page of 50 | `import ` | 4 | 0.34 | 0.014 | 24.11x |
| Grep, first page of 50 | `TODO` | 4 | 1.07 | 0.59 | 1.83x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 60.0 | 61.7 | 0.97x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 32.7 | 34.2 | 0.96x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 23.4 | 22.5 | 1.04x |
| Grep, all matches | `Controller` | 1 | 63.9 | 61.3 | 1.04x |
| Grep, all matches | `controller` | 1 | 75.2 | 73.2 | 1.03x |
| Grep, all matches | `Controller` | 2 | 34.7 | 34.3 | 1.01x |
| Grep, all matches | `controller` | 2 | 41.1 | 40.9 | 1.00x |
| Grep, all matches | `Controller` | 4 | 23.5 | 23.1 | 1.02x |
| Grep, all matches | `controller` | 4 | 27.4 | 27.5 | 1.00x |

### Against fff with its content index

fff's Neovim plugin and MCP server build a bigram index of all file contents at startup, which bfff does not have. Time until ready (4 threads): fff 359, bfff 30.8. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 0.60 | 22.1 | 0.03x |
| `registerSingleton` | 0.54 | 0.91 | 0.60x |
| `Controller` | 0.46 | 0.27 | 1.72x |

Binary size, stripped: bfff 1.03 MB; the reference harness 11.2 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.00x, 1.00x, 1.00x, 0.98x, 1.00x, 1.00x, 1.01x, 1.00x, 1.00x, 1.00x, 0.99x.
