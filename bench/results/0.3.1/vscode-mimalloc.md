AMD EPYC 9355P 32-Core Processor, 8 CPUs, Linux 7.0, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0, fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 115 | 91.7 | **1.26x** | 1.20 – 1.33 |
| Index build | 2 | 61.7 | 58.6 | **1.05x** | 0.97 – 1.12 |
| Index build | 4 | 67.5 | 35.4 | **1.91x** | 1.75 – 2.06 |
| Index build, fff told to use every core | 2 | 66.5 | 60.3 | **1.10x** | 1.04 – 1.21 |
| Index build, fff told to use every core | 4 | 46.6 | 39.9 | **1.17x** | 1.13 – 1.23 |
| Fuzzy file search | 1 | 51.8 | 12.1 | **4.27x** | 4.06 – 4.33 |
| Fuzzy file search | 2 | 28.4 | 7.61 | **3.73x** | 3.57 – 3.83 |
| Fuzzy file search | 4 | 16.0 | 5.08 | **3.15x** | 2.94 – 3.35 |
| File search without fuzzy text | 1 | 2.95 | 0.53 | **5.60x** | 5.32 – 6.26 |
| File search without fuzzy text | 2 | 2.01 | 0.53 | **3.82x** | 3.40 – 3.91 |
| File search without fuzzy text | 4 | 1.37 | 0.53 | **2.55x** | 2.48 – 2.67 |
| Grep, first page of 50 | 1 | 5.59 | 2.12 | **2.64x** | 2.50 – 2.92 |
| Grep, first page of 50 | 2 | 3.93 | 1.42 | **2.76x** | 2.12 – 3.08 |
| Grep, first page of 50 | 4 | 3.08 | 1.10 | **2.80x** | 2.64 – 3.05 |
| Grep, no match (reads every file) | 1 | 62.7 | 65.0 | **0.96x** | 0.94 – 0.99 |
| Grep, no match (reads every file) | 2 | 33.5 | 34.1 | **0.98x** | 0.95 – 1.03 |
| Grep, no match (reads every file) | 4 | 20.9 | 20.8 | **1.00x** | 0.95 – 1.13 |
| Grep, all matches | 1 | 142 | 134 | **1.06x** | 1.04 – 1.08 |
| Grep, all matches | 2 | 84.6 | 81.1 | **1.04x** | 1.00 – 1.08 |
| Grep, all matches | 4 | 45.6 | 40.4 | **1.13x** | 1.09 – 1.17 |
| Whole process: index and one file search | 1 | 122 | 93.5 | **1.30x** | 1.29 – 1.38 |
| Whole process: index and one file search | 2 | 66.5 | 62.2 | **1.07x** | 0.98 – 1.13 |
| Whole process: index and one file search | 4 | 70.3 | 38.1 | **1.84x** | 1.64 – 1.94 |
| Whole process: index and one grep of every file | 1 | 301 | 204 | **1.48x** | 1.45 – 1.50 |
| Whole process: index and one grep of every file | 2 | 182 | 117 | **1.56x** | 1.47 – 1.62 |
| Whole process: index and one grep of every file | 4 | 157 | 80.4 | **1.95x** | 1.87 – 2.09 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 47.4 MB, bfff 7.5 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 2.23 | 0.66 | 3.39x |
| Fuzzy file search | `controller` | 1 | 6.37 | 1.20 | 5.32x |
| Fuzzy file search | `src/vs/workbench` | 1 | 11.7 | 1.55 | 7.57x |
| Fuzzy file search | `workbench editor` | 1 | 5.22 | 2.67 | 1.95x |
| Fuzzy file search | `contrller` | 1 | 5.77 | 1.42 | 4.06x |
| Fuzzy file search | `EditorService` | 1 | 3.98 | 1.82 | 2.19x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 16.5 | 2.82 | 5.87x |
| Fuzzy file search | `mo` | 2 | 1.29 | 0.50 | 2.60x |
| Fuzzy file search | `controller` | 2 | 3.52 | 0.77 | 4.57x |
| Fuzzy file search | `src/vs/workbench` | 2 | 6.20 | 0.98 | 6.31x |
| Fuzzy file search | `workbench editor` | 2 | 3.16 | 1.63 | 1.93x |
| Fuzzy file search | `contrller` | 2 | 3.20 | 0.94 | 3.42x |
| Fuzzy file search | `EditorService` | 2 | 2.36 | 1.19 | 1.98x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 2 | 8.63 | 1.60 | 5.40x |
| Fuzzy file search | `mo` | 4 | 0.81 | 0.38 | 2.12x |
| Fuzzy file search | `controller` | 4 | 1.96 | 0.50 | 3.96x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.30 | 0.59 | 5.62x |
| Fuzzy file search | `workbench editor` | 4 | 1.92 | 1.09 | 1.77x |
| Fuzzy file search | `contrller` | 4 | 1.75 | 0.58 | 3.02x |
| Fuzzy file search | `EditorService` | 4 | 1.34 | 0.81 | 1.66x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 4.91 | 1.14 | 4.30x |
| File search without fuzzy text | ` ` | 1 | 0.070 | 0.017 | 4.09x |
| File search without fuzzy text | `*.ts` | 1 | 0.88 | 0.15 | 5.80x |
| File search without fuzzy text | `src/ !test` | 1 | 2.00 | 0.36 | 5.58x |
| File search without fuzzy text | ` ` | 2 | 0.073 | 0.016 | 4.65x |
| File search without fuzzy text | `*.ts` | 2 | 0.68 | 0.15 | 4.47x |
| File search without fuzzy text | `src/ !test` | 2 | 1.26 | 0.36 | 3.51x |
| File search without fuzzy text | ` ` | 4 | 0.071 | 0.016 | 4.48x |
| File search without fuzzy text | `*.ts` | 4 | 0.50 | 0.16 | 3.18x |
| File search without fuzzy text | `src/ !test` | 4 | 0.79 | 0.36 | 2.19x |
| Grep, first page of 50 | `Controller` | 1 | 1.12 | 0.41 | 2.71x |
| Grep, first page of 50 | `controller` | 1 | 1.49 | 0.44 | 3.40x |
| Grep, first page of 50 | `struct` | 1 | 0.31 | 0.025 | 12.68x |
| Grep, first page of 50 | `import ` | 1 | 0.29 | 0.019 | 15.02x |
| Grep, first page of 50 | `TODO` | 1 | 2.38 | 1.22 | 1.95x |
| Grep, first page of 50 | `Controller` | 2 | 0.90 | 0.33 | 2.73x |
| Grep, first page of 50 | `controller` | 2 | 0.99 | 0.36 | 2.74x |
| Grep, first page of 50 | `struct` | 2 | 0.29 | 0.025 | 11.45x |
| Grep, first page of 50 | `import ` | 2 | 0.31 | 0.019 | 16.50x |
| Grep, first page of 50 | `TODO` | 2 | 1.44 | 0.69 | 2.09x |
| Grep, first page of 50 | `Controller` | 4 | 0.70 | 0.27 | 2.62x |
| Grep, first page of 50 | `controller` | 4 | 0.71 | 0.25 | 2.80x |
| Grep, first page of 50 | `struct` | 4 | 0.37 | 0.026 | 14.40x |
| Grep, first page of 50 | `import ` | 4 | 0.31 | 0.020 | 15.99x |
| Grep, first page of 50 | `TODO` | 4 | 0.99 | 0.53 | 1.85x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 62.7 | 65.0 | 0.96x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 33.5 | 34.1 | 0.98x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 20.9 | 20.8 | 1.00x |
| Grep, all matches | `Controller` | 1 | 66.2 | 66.3 | 1.00x |
| Grep, all matches | `controller` | 1 | 75.4 | 67.8 | 1.11x |
| Grep, all matches | `Controller` | 2 | 40.1 | 40.4 | 0.99x |
| Grep, all matches | `controller` | 2 | 44.4 | 40.7 | 1.09x |
| Grep, all matches | `Controller` | 4 | 21.5 | 19.6 | 1.10x |
| Grep, all matches | `controller` | 4 | 24.1 | 20.9 | 1.16x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 320, bfff 112 (**2.87x**). Peak memory: fff 253 MB, bfff 43 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 0.30 | 0.035 | 8.70x |
| `registerSingleton` | 0.29 | 0.13 | 2.25x |
| `regsiterSingleton` | 4.15 | 0.26 | 16.26x |
| `TODO` | 0.46 | 0.12 | 3.72x |
| `Controller` | 0.32 | 0.044 | 7.22x |

A whole `bfff grep` command for a word that is nowhere: 69.1 without an index, 38.0 with one that an earlier command saved (`--indexed`, 15.6 MB; the command that saved it took 122).

Binary size, stripped: bfff 1.11 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.03x, 1.02x, 1.00x, 0.95x, 1.03x, 0.94x, 0.98x, 1.02x, 1.00x, 0.99x, 0.99x.
