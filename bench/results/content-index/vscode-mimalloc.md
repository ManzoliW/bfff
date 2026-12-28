AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux 7.0.0-1020-azure, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## vscode

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 133 | 99.0 | **1.34x** | 1.29 – 1.37 |
| Index build | 2 | 85.7 | 84.5 | **1.01x** | 0.97 – 1.07 |
| Index build | 4 | 77.2 | 49.7 | **1.55x** | 1.48 – 1.63 |
| Index build, fff told to use every core | 2 | 85.6 | 85.8 | **1.00x** | 0.98 – 1.03 |
| Index build, fff told to use every core | 4 | 60.2 | 48.5 | **1.24x** | 1.20 – 1.29 |
| Fuzzy file search | 1 | 51.9 | 12.6 | **4.12x** | 4.06 – 4.14 |
| Fuzzy file search | 2 | 32.0 | 11.4 | **2.82x** | 2.79 – 2.83 |
| Fuzzy file search | 4 | 17.4 | 6.43 | **2.71x** | 2.68 – 2.72 |
| File search without fuzzy text | 1 | 2.90 | 0.53 | **5.49x** | 5.39 – 5.68 |
| File search without fuzzy text | 2 | 2.44 | 0.53 | **4.64x** | 4.59 – 4.78 |
| File search without fuzzy text | 4 | 1.52 | 0.53 | **2.89x** | 2.87 – 2.93 |
| Grep, first page of 50 | 1 | 6.65 | 3.02 | **2.20x** | 2.17 – 2.29 |
| Grep, first page of 50 | 2 | 4.96 | 2.10 | **2.36x** | 2.25 – 2.40 |
| Grep, first page of 50 | 4 | 3.18 | 1.36 | **2.35x** | 2.28 – 2.45 |
| Grep, no match (reads every file) | 1 | 67.6 | 72.9 | **0.93x** | 0.92 – 0.93 |
| Grep, no match (reads every file) | 2 | 43.1 | 46.3 | **0.93x** | 0.92 – 0.94 |
| Grep, no match (reads every file) | 4 | 24.2 | 24.9 | **0.97x** | 0.94 – 0.98 |
| Grep, all matches | 1 | 152 | 153 | **1.00x** | 0.98 – 1.01 |
| Grep, all matches | 2 | 94.9 | 96.8 | **0.98x** | 0.97 – 0.99 |
| Grep, all matches | 4 | 53.3 | 52.4 | **1.02x** | 0.98 – 1.03 |
| Whole process: index and one file search | 1 | 130 | 98.8 | **1.31x** | 1.29 – 1.34 |
| Whole process: index and one file search | 2 | 86.8 | 79.9 | **1.09x** | 1.05 – 1.14 |
| Whole process: index and one file search | 4 | 81.3 | 47.2 | **1.72x** | 1.62 – 1.83 |
| Whole process: index and one grep of every file | 1 | 323 | 226 | **1.43x** | 1.41 – 1.47 |
| Whole process: index and one grep of every file | 2 | 241 | 160 | **1.50x** | 1.47 – 1.51 |
| Whole process: index and one grep of every file | 4 | 185 | 91.2 | **2.03x** | 1.98 – 2.09 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 55.1 MB, bfff 7.7 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 2.18 | 0.79 | 2.75x |
| Fuzzy file search | `controller` | 1 | 6.39 | 1.21 | 5.27x |
| Fuzzy file search | `src/vs/workbench` | 1 | 11.7 | 1.60 | 7.31x |
| Fuzzy file search | `workbench editor` | 1 | 5.22 | 2.70 | 1.93x |
| Fuzzy file search | `contrller` | 1 | 5.80 | 1.43 | 4.05x |
| Fuzzy file search | `EditorService` | 1 | 4.01 | 1.87 | 2.15x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 1 | 16.5 | 2.97 | 5.56x |
| Fuzzy file search | `mo` | 2 | 1.76 | 0.79 | 2.24x |
| Fuzzy file search | `controller` | 2 | 3.98 | 1.09 | 3.64x |
| Fuzzy file search | `src/vs/workbench` | 2 | 6.74 | 1.43 | 4.71x |
| Fuzzy file search | `workbench editor` | 2 | 3.37 | 2.42 | 1.39x |
| Fuzzy file search | `contrller` | 2 | 3.58 | 1.27 | 2.83x |
| Fuzzy file search | `EditorService` | 2 | 2.66 | 1.71 | 1.55x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 2 | 9.93 | 2.64 | 3.76x |
| Fuzzy file search | `mo` | 4 | 0.91 | 0.53 | 1.72x |
| Fuzzy file search | `controller` | 4 | 2.08 | 0.62 | 3.38x |
| Fuzzy file search | `src/vs/workbench` | 4 | 3.52 | 0.78 | 4.50x |
| Fuzzy file search | `workbench editor` | 4 | 2.07 | 1.35 | 1.53x |
| Fuzzy file search | `contrller` | 4 | 1.85 | 0.72 | 2.57x |
| Fuzzy file search | `EditorService` | 4 | 1.51 | 0.98 | 1.54x |
| Fuzzy file search | `src/vs/workbench/contrib/chat` | 4 | 5.46 | 1.45 | 3.76x |
| File search without fuzzy text | ` ` | 1 | 0.071 | 0.018 | 3.98x |
| File search without fuzzy text | `*.ts` | 1 | 0.87 | 0.15 | 5.74x |
| File search without fuzzy text | `src/ !test` | 1 | 1.96 | 0.36 | 5.46x |
| File search without fuzzy text | ` ` | 2 | 0.071 | 0.018 | 4.01x |
| File search without fuzzy text | `*.ts` | 2 | 0.78 | 0.15 | 5.24x |
| File search without fuzzy text | `src/ !test` | 2 | 1.58 | 0.36 | 4.43x |
| File search without fuzzy text | ` ` | 4 | 0.073 | 0.018 | 4.05x |
| File search without fuzzy text | `*.ts` | 4 | 0.54 | 0.15 | 3.57x |
| File search without fuzzy text | `src/ !test` | 4 | 0.91 | 0.36 | 2.54x |
| Grep, first page of 50 | `Controller` | 1 | 1.44 | 0.55 | 2.62x |
| Grep, first page of 50 | `controller` | 1 | 1.64 | 0.58 | 2.85x |
| Grep, first page of 50 | `struct` | 1 | 0.30 | 0.037 | 8.11x |
| Grep, first page of 50 | `import ` | 1 | 0.27 | 0.030 | 8.98x |
| Grep, first page of 50 | `TODO` | 1 | 3.00 | 1.83 | 1.64x |
| Grep, first page of 50 | `Controller` | 2 | 1.09 | 0.43 | 2.56x |
| Grep, first page of 50 | `controller` | 2 | 1.21 | 0.50 | 2.45x |
| Grep, first page of 50 | `struct` | 2 | 0.30 | 0.038 | 7.86x |
| Grep, first page of 50 | `import ` | 2 | 0.31 | 0.030 | 10.22x |
| Grep, first page of 50 | `TODO` | 2 | 2.05 | 1.12 | 1.84x |
| Grep, first page of 50 | `Controller` | 4 | 0.71 | 0.31 | 2.27x |
| Grep, first page of 50 | `controller` | 4 | 0.75 | 0.32 | 2.37x |
| Grep, first page of 50 | `struct` | 4 | 0.31 | 0.038 | 8.07x |
| Grep, first page of 50 | `import ` | 4 | 0.28 | 0.031 | 8.94x |
| Grep, first page of 50 | `TODO` | 4 | 1.14 | 0.66 | 1.73x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 67.6 | 72.9 | 0.93x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 43.1 | 46.3 | 0.93x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 24.2 | 24.9 | 0.97x |
| Grep, all matches | `Controller` | 1 | 71.6 | 75.0 | 0.95x |
| Grep, all matches | `controller` | 1 | 80.6 | 77.6 | 1.04x |
| Grep, all matches | `Controller` | 2 | 45.3 | 47.4 | 0.95x |
| Grep, all matches | `controller` | 2 | 49.7 | 49.4 | 1.01x |
| Grep, all matches | `Controller` | 4 | 25.4 | 25.4 | 1.00x |
| Grep, all matches | `controller` | 4 | 27.9 | 27.0 | 1.03x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 319, bfff 144 (**2.21x**). Peak memory: fff 275 MB, bfff 44 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 0.34 | 0.15 | 2.34x |
| `registerSingleton` | 0.34 | 0.13 | 2.63x |
| `regsiterSingleton` | 5.40 | 0.14 | 38.37x |
| `TODO` | 0.47 | 0.13 | 3.64x |
| `Controller` | 0.31 | 0.049 | 6.33x |

A whole `bfff grep` command for a word that is nowhere: 93.1 without an index, 54.0 with one that an earlier command saved (`--indexed`, 15.7 MB; the command that saved it took 223).

Binary size, stripped: bfff 1.10 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.01x, 0.99x, 1.01x, 1.00x, 0.98x, 0.99x, 1.01x, 1.02x, 1.02x, 1.00x, 1.00x, 1.00x.
