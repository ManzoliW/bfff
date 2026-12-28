AMD EPYC 9355P 32-Core Processor, 8 CPUs, Linux 7.0, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0, fff with the system allocator. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 144 | 97.3 | **1.48x** | 1.37 – 1.66 |
| Index build | 2 | 82.7 | 70.0 | **1.18x** | 1.09 – 1.26 |
| Index build | 4 | 77.0 | 39.1 | **1.97x** | 1.76 – 2.05 |
| Index build, fff told to use every core | 2 | 71.8 | 66.6 | **1.08x** | 1.07 – 1.20 |
| Index build, fff told to use every core | 4 | 46.7 | 38.3 | **1.22x** | 1.07 – 1.51 |
| Fuzzy file search | 1 | 55.8 | 13.4 | **4.16x** | 3.83 – 4.22 |
| Fuzzy file search | 2 | 29.8 | 8.18 | **3.64x** | 3.46 – 3.92 |
| Fuzzy file search | 4 | 17.3 | 5.29 | **3.27x** | 3.07 – 3.45 |
| File search without fuzzy text | 1 | 3.36 | 0.56 | **5.97x** | 5.53 – 6.37 |
| File search without fuzzy text | 2 | 2.35 | 0.57 | **4.09x** | 3.73 – 4.38 |
| File search without fuzzy text | 4 | 1.72 | 0.54 | **3.17x** | 2.99 – 3.57 |
| Grep, first page of 50 | 1 | 6.26 | 2.32 | **2.70x** | 2.44 – 3.05 |
| Grep, first page of 50 | 2 | 3.94 | 1.59 | **2.49x** | 2.27 – 2.83 |
| Grep, first page of 50 | 4 | 3.04 | 1.06 | **2.87x** | 2.69 – 3.01 |
| Grep, no match (reads every file) | 1 | 64.9 | 66.7 | **0.97x** | 0.95 – 0.99 |
| Grep, no match (reads every file) | 2 | 35.7 | 36.9 | **0.97x** | 0.87 – 1.02 |
| Grep, no match (reads every file) | 4 | 19.4 | 21.1 | **0.92x** | 0.84 – 1.01 |
| Grep, all matches | 1 | 149 | 139 | **1.07x** | 1.05 – 1.09 |
| Grep, all matches | 2 | 81.6 | 76.4 | **1.07x** | 1.02 – 1.10 |
| Grep, all matches | 4 | 46.1 | 45.0 | **1.02x** | 0.92 – 1.19 |
| Whole process: index and one file search | 1 | 133 | 97.0 | **1.37x** | 1.35 – 1.44 |
| Whole process: index and one file search | 2 | 78.6 | 67.8 | **1.16x** | 1.10 – 1.29 |
| Whole process: index and one file search | 4 | 85.1 | 42.5 | **2.00x** | 1.87 – 2.14 |
| Whole process: index and one grep of every file | 1 | 337 | 225 | **1.50x** | 1.45 – 1.53 |
| Whole process: index and one grep of every file | 2 | 204 | 132 | **1.55x** | 1.44 – 1.62 |
| Whole process: index and one grep of every file | 4 | 172 | 75.2 | **2.29x** | 2.16 – 2.56 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 14.7 MB, bfff 7.5 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 2.40 | 0.71 | 3.40x |
| Fuzzy file search | `controller` | 1 | 6.80 | 1.33 | 5.13x |
| Fuzzy file search | `src/vs/workbench` | 1 | 12.4 | 1.70 | 7.31x |
| Fuzzy file search | `workbench editor` | 1 | 5.65 | 3.00 | 1.88x |
| Fuzzy file search | `contrller` | 1 | 6.15 | 1.55 | 3.98x |
| Fuzzy file search | `EditorService` | 1 | 4.52 | 2.03 | 2.23x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 17.9 | 3.10 | 5.77x |
| Fuzzy file search | `mo` | 2 | 1.50 | 0.56 | 2.68x |
| Fuzzy file search | `controller` | 2 | 3.75 | 0.80 | 4.68x |
| Fuzzy file search | `src/vs/workbench` | 2 | 6.53 | 0.91 | 7.20x |
| Fuzzy file search | `workbench editor` | 2 | 3.27 | 1.76 | 1.86x |
| Fuzzy file search | `contrller` | 2 | 3.30 | 0.91 | 3.62x |
| Fuzzy file search | `EditorService` | 2 | 2.36 | 1.38 | 1.71x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 2 | 9.08 | 1.85 | 4.90x |
| Fuzzy file search | `mo` | 4 | 0.90 | 0.36 | 2.50x |
| Fuzzy file search | `controller` | 4 | 2.11 | 0.50 | 4.23x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.59 | 0.62 | 5.81x |
| Fuzzy file search | `workbench editor` | 4 | 2.14 | 1.13 | 1.89x |
| Fuzzy file search | `contrller` | 4 | 1.85 | 0.63 | 2.93x |
| Fuzzy file search | `EditorService` | 4 | 1.47 | 0.84 | 1.75x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 5.22 | 1.21 | 4.32x |
| File search without fuzzy text | ` ` | 1 | 0.070 | 0.015 | 4.80x |
| File search without fuzzy text | `*.ts` | 1 | 1.01 | 0.16 | 6.30x |
| File search without fuzzy text | `src/ !test` | 1 | 2.28 | 0.39 | 5.88x |
| File search without fuzzy text | ` ` | 2 | 0.066 | 0.015 | 4.31x |
| File search without fuzzy text | `*.ts` | 2 | 0.81 | 0.17 | 4.67x |
| File search without fuzzy text | `src/ !test` | 2 | 1.47 | 0.38 | 3.81x |
| File search without fuzzy text | ` ` | 4 | 0.065 | 0.015 | 4.36x |
| File search without fuzzy text | `*.ts` | 4 | 0.66 | 0.16 | 4.22x |
| File search without fuzzy text | `src/ !test` | 4 | 0.99 | 0.37 | 2.68x |
| Grep, first page of 50 | `Controller` | 1 | 1.35 | 0.43 | 3.11x |
| Grep, first page of 50 | `controller` | 1 | 1.53 | 0.45 | 3.40x |
| Grep, first page of 50 | `struct` | 1 | 0.33 | 0.026 | 12.57x |
| Grep, first page of 50 | `import ` | 1 | 0.31 | 0.021 | 14.92x |
| Grep, first page of 50 | `TODO` | 1 | 2.74 | 1.39 | 1.97x |
| Grep, first page of 50 | `Controller` | 2 | 0.95 | 0.39 | 2.42x |
| Grep, first page of 50 | `controller` | 2 | 0.98 | 0.40 | 2.44x |
| Grep, first page of 50 | `struct` | 2 | 0.29 | 0.026 | 11.26x |
| Grep, first page of 50 | `import ` | 2 | 0.32 | 0.020 | 16.06x |
| Grep, first page of 50 | `TODO` | 2 | 1.41 | 0.75 | 1.88x |
| Grep, first page of 50 | `Controller` | 4 | 0.67 | 0.26 | 2.60x |
| Grep, first page of 50 | `controller` | 4 | 0.76 | 0.25 | 3.06x |
| Grep, first page of 50 | `struct` | 4 | 0.32 | 0.025 | 12.70x |
| Grep, first page of 50 | `import ` | 4 | 0.30 | 0.020 | 15.30x |
| Grep, first page of 50 | `TODO` | 4 | 0.99 | 0.51 | 1.95x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 64.9 | 66.7 | 0.97x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 35.7 | 36.9 | 0.97x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 19.4 | 21.1 | 0.92x |
| Grep, all matches | `Controller` | 1 | 70.4 | 69.3 | 1.02x |
| Grep, all matches | `controller` | 1 | 78.8 | 70.1 | 1.12x |
| Grep, all matches | `Controller` | 2 | 39.7 | 36.9 | 1.08x |
| Grep, all matches | `controller` | 2 | 41.9 | 39.5 | 1.06x |
| Grep, all matches | `Controller` | 4 | 22.4 | 21.2 | 1.06x |
| Grep, all matches | `controller` | 4 | 23.7 | 23.8 | 1.00x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 362, bfff 125 (**2.89x**). Peak memory: fff 221 MB, bfff 44 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 0.38 | 0.036 | 10.61x |
| `registerSingleton` | 0.38 | 0.16 | 2.35x |
| `regsiterSingleton` | 4.31 | 0.27 | 15.85x |
| `TODO` | 0.53 | 0.14 | 3.88x |
| `Controller` | 0.35 | 0.045 | 7.62x |

A whole `bfff grep` command for a word that is nowhere: 77.1 without an index, 41.9 with one that an earlier command saved (`--indexed`, 15.6 MB; the command that saved it took 146).

Binary size, stripped: bfff 1.11 MB; the reference harness 11.3 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.04x, 1.03x, 0.96x, 0.95x, 1.08x, 1.05x, 0.97x, 0.97x, 1.05x, 1.02x, 0.97x, 1.02x.
