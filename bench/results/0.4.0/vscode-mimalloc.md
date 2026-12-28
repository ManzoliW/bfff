AMD EPYC 9355P 32-Core Processor, 8 CPUs, Linux 7.0, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0, fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 119 | 76.5 | **1.56x** | 1.47 – 1.71 |
| Index build | 4 | 65.2 | 25.3 | **2.58x** | 2.39 – 2.81 |
| Index build, fff told to use every core | 4 | 42.0 | 24.8 | **1.70x** | 1.53 – 1.70 |
| Fuzzy file search | 1 | 52.9 | 12.3 | **4.28x** | 4.06 – 4.32 |
| Fuzzy file search | 4 | 16.3 | 5.06 | **3.23x** | 3.01 – 3.45 |
| File search without fuzzy text | 1 | 3.04 | 0.59 | **5.18x** | 4.60 – 5.68 |
| File search without fuzzy text | 4 | 1.42 | 0.55 | **2.57x** | 2.53 – 2.68 |
| Grep, first page of 50 | 1 | 5.90 | 2.25 | **2.62x** | 2.42 – 2.81 |
| Grep, first page of 50 | 4 | 2.99 | 1.08 | **2.77x** | 2.55 – 2.87 |
| Grep, no match (reads every file) | 1 | 65.4 | 68.6 | **0.95x** | 0.92 – 0.97 |
| Grep, no match (reads every file) | 4 | 19.1 | 19.9 | **0.96x** | 0.87 – 1.02 |
| Grep, all matches | 1 | 156 | 144 | **1.08x** | 1.03 – 1.11 |
| Grep, all matches | 4 | 47.5 | 44.2 | **1.08x** | 1.03 – 1.11 |
| Whole process: index and one file search | 1 | 149 | 89.1 | **1.68x** | 1.62 – 1.73 |
| Whole process: index and one file search | 4 | 79.5 | 29.5 | **2.70x** | 2.48 – 2.90 |
| Whole process: index and one grep of every file | 1 | 342 | 210 | **1.63x** | 1.56 – 1.69 |
| Whole process: index and one grep of every file | 4 | 160 | 66.6 | **2.40x** | 2.24 – 2.71 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 46.9 MB, bfff 7.5 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 2.29 | 0.65 | 3.50x |
| Fuzzy file search | `controller` | 1 | 6.53 | 1.21 | 5.38x |
| Fuzzy file search | `src/vs/workbench` | 1 | 11.7 | 1.54 | 7.64x |
| Fuzzy file search | `workbench editor` | 1 | 5.28 | 2.68 | 1.97x |
| Fuzzy file search | `contrller` | 1 | 5.89 | 1.44 | 4.08x |
| Fuzzy file search | `EditorService` | 1 | 4.11 | 1.95 | 2.11x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 17.0 | 2.87 | 5.93x |
| Fuzzy file search | `mo` | 4 | 0.81 | 0.34 | 2.41x |
| Fuzzy file search | `controller` | 4 | 2.01 | 0.49 | 4.11x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.35 | 0.61 | 5.49x |
| Fuzzy file search | `workbench editor` | 4 | 2.01 | 1.03 | 1.95x |
| Fuzzy file search | `contrller` | 4 | 1.74 | 0.63 | 2.76x |
| Fuzzy file search | `EditorService` | 4 | 1.43 | 0.82 | 1.73x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 5.00 | 1.13 | 4.41x |
| File search without fuzzy text | ` ` | 1 | 0.080 | 0.018 | 4.36x |
| File search without fuzzy text | `*.ts` | 1 | 0.91 | 0.14 | 6.45x |
| File search without fuzzy text | `src/ !test` | 1 | 2.05 | 0.43 | 4.80x |
| File search without fuzzy text | ` ` | 4 | 0.078 | 0.018 | 4.48x |
| File search without fuzzy text | `*.ts` | 4 | 0.52 | 0.14 | 3.79x |
| File search without fuzzy text | `src/ !test` | 4 | 0.82 | 0.40 | 2.07x |
| Grep, first page of 50 | `Controller` | 1 | 1.25 | 0.45 | 2.81x |
| Grep, first page of 50 | `controller` | 1 | 1.47 | 0.45 | 3.28x |
| Grep, first page of 50 | `struct` | 1 | 0.33 | 0.024 | 13.54x |
| Grep, first page of 50 | `import ` | 1 | 0.29 | 0.019 | 14.96x |
| Grep, first page of 50 | `TODO` | 1 | 2.55 | 1.31 | 1.95x |
| Grep, first page of 50 | `Controller` | 4 | 0.66 | 0.26 | 2.53x |
| Grep, first page of 50 | `controller` | 4 | 0.71 | 0.25 | 2.86x |
| Grep, first page of 50 | `struct` | 4 | 0.33 | 0.024 | 13.51x |
| Grep, first page of 50 | `import ` | 4 | 0.31 | 0.019 | 16.20x |
| Grep, first page of 50 | `TODO` | 4 | 0.97 | 0.53 | 1.85x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 65.4 | 68.6 | 0.95x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 19.1 | 19.9 | 0.96x |
| Grep, all matches | `Controller` | 1 | 73.4 | 70.6 | 1.04x |
| Grep, all matches | `controller` | 1 | 82.8 | 73.8 | 1.12x |
| Grep, all matches | `Controller` | 4 | 22.0 | 20.7 | 1.06x |
| Grep, all matches | `controller` | 4 | 25.6 | 23.5 | 1.09x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 355, bfff 117 (**3.02x**). Peak memory: fff 252 MB, bfff 43 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 0.38 | 0.038 | 10.05x |
| `registerSingleton` | 0.35 | 0.13 | 2.62x |
| `regsiterSingleton` | 4.08 | 0.27 | 14.97x |
| `TODO` | 0.50 | 0.13 | 3.92x |
| `Controller` | 0.35 | 0.046 | 7.47x |

A whole `bfff grep` command for a word that is nowhere: 63.8 without an index, 28.1 with one that an earlier command saved (`--indexed`, 15.6 MB; the command that saved it took 120).

Binary size, stripped: bfff 1.11 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 0.98x, 1.01x, 1.07x, 1.01x, 1.01x, 1.04x, 1.02x, 0.97x.
