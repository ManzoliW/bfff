13th Gen Intel(R) Core(TM) i5-13450HX, 16 CPUs, Linux 6.18.33.2-microsoft-standard-WSL2, SIMD layout avx2. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with the system allocator. 20 rounds of 11 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 85.1 | 51.7 | **1.64x** | 1.60 – 1.68 |
| Index build | 4 | 50.3 | 23.5 | **2.14x** | 1.85 – 2.27 |
| Index build, fff told to use every core | 4 | 34.5 | 26.4 | **1.31x** | 1.20 – 1.46 |
| Fuzzy file search | 1 | 48.8 | 13.8 | **3.53x** | 3.27 – 3.60 |
| Fuzzy file search | 4 | 18.6 | 6.43 | **2.90x** | 2.80 – 2.99 |
| File search without fuzzy text | 1 | 3.81 | 0.57 | **6.66x** | 6.38 – 6.92 |
| File search without fuzzy text | 4 | 2.27 | 0.66 | **3.45x** | 3.01 – 3.89 |
| Grep, first page of 50 | 1 | 5.13 | 1.67 | **3.06x** | 2.81 – 3.28 |
| Grep, first page of 50 | 4 | 4.45 | 0.87 | **5.12x** | 4.89 – 5.37 |
| Grep, no match (reads every file) | 1 | 55.1 | 55.3 | **1.00x** | 0.97 – 1.00 |
| Grep, no match (reads every file) | 4 | 20.4 | 20.0 | **1.02x** | 1.00 – 1.05 |
| Grep, all matches | 1 | 126 | 117 | **1.08x** | 1.06 – 1.09 |
| Grep, all matches | 4 | 48.3 | 44.7 | **1.08x** | 1.07 – 1.10 |
| Whole process: index and one file search | 1 | 90.3 | 53.7 | **1.68x** | 1.63 – 1.70 |
| Whole process: index and one file search | 4 | 56.3 | 29.2 | **1.93x** | 1.69 – 2.06 |
| Whole process: index and one grep of every file | 1 | 218 | 142 | **1.53x** | 1.53 – 1.56 |
| Whole process: index and one grep of every file | 4 | 137 | 61.8 | **2.22x** | 2.09 – 2.36 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 15.0 MB, bfff 7.2 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 1.90 | 0.79 | 2.41x |
| Fuzzy file search | `controller` | 1 | 5.81 | 1.43 | 4.07x |
| Fuzzy file search | `src/vs/workbench` | 1 | 10.5 | 1.89 | 5.56x |
| Fuzzy file search | `workbench editor` | 1 | 4.54 | 2.77 | 1.64x |
| Fuzzy file search | `contrller` | 1 | 5.14 | 1.61 | 3.19x |
| Fuzzy file search | `EditorService` | 1 | 4.53 | 2.17 | 2.09x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 16.3 | 3.16 | 5.17x |
| Fuzzy file search | `mo` | 4 | 0.89 | 0.51 | 1.76x |
| Fuzzy file search | `controller` | 4 | 2.25 | 0.66 | 3.40x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.70 | 0.85 | 4.34x |
| Fuzzy file search | `workbench editor` | 4 | 2.18 | 1.24 | 1.75x |
| Fuzzy file search | `contrller` | 4 | 1.96 | 0.77 | 2.54x |
| Fuzzy file search | `EditorService` | 4 | 1.82 | 1.06 | 1.72x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 5.82 | 1.33 | 4.36x |
| File search without fuzzy text | ` ` | 1 | 0.095 | 0.017 | 5.51x |
| File search without fuzzy text | `*.ts` | 1 | 1.29 | 0.16 | 7.90x |
| File search without fuzzy text | `src/ !test` | 1 | 2.43 | 0.39 | 6.19x |
| File search without fuzzy text | ` ` | 4 | 0.085 | 0.020 | 4.14x |
| File search without fuzzy text | `*.ts` | 4 | 1.00 | 0.20 | 5.02x |
| File search without fuzzy text | `src/ !test` | 4 | 1.18 | 0.44 | 2.70x |
| Grep, first page of 50 | `Controller` | 1 | 0.83 | 0.13 | 6.40x |
| Grep, first page of 50 | `controller` | 1 | 0.70 | 0.099 | 7.08x |
| Grep, first page of 50 | `struct` | 1 | 0.62 | 0.022 | 27.73x |
| Grep, first page of 50 | `import ` | 1 | 0.57 | 0.006 | 102.53x |
| Grep, first page of 50 | `TODO` | 1 | 2.41 | 1.42 | 1.70x |
| Grep, first page of 50 | `Controller` | 4 | 0.84 | 0.15 | 5.63x |
| Grep, first page of 50 | `controller` | 4 | 0.77 | 0.11 | 7.28x |
| Grep, first page of 50 | `struct` | 4 | 0.80 | 0.026 | 31.10x |
| Grep, first page of 50 | `import ` | 4 | 0.71 | 0.007 | 103.85x |
| Grep, first page of 50 | `TODO` | 4 | 1.32 | 0.58 | 2.27x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 55.1 | 55.3 | 1.00x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 20.4 | 20.0 | 1.02x |
| Grep, all matches | `Controller` | 1 | 58.8 | 56.6 | 1.04x |
| Grep, all matches | `controller` | 1 | 67.2 | 60.5 | 1.11x |
| Grep, all matches | `Controller` | 4 | 22.7 | 22.0 | 1.03x |
| Grep, all matches | `controller` | 4 | 25.6 | 22.7 | 1.12x |

### Against fff with its content index

fff's Neovim plugin and MCP server build a bigram index of all file contents at startup, which bfff does not have. Time until ready (4 threads): fff 355, bfff 26.2. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 1.10 | 20.2 | 0.05x |
| `registerSingleton` | 0.45 | 0.34 | 1.32x |
| `Controller` | 0.48 | 0.12 | 4.14x |

Binary size, stripped: bfff 1.03 MB; the reference harness 11.2 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.00x, 1.01x, 1.03x, 0.96x, 1.00x, 0.99x, 1.00x.
