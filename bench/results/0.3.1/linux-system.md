AMD EPYC 9355P 32-Core Processor, 8 CPUs, Linux 7.0, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0, fff with the system allocator. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## linux

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 440 | 307 | **1.43x** | 1.37 – 1.50 |
| Index build | 2 | 234 | 164 | **1.43x** | 1.36 – 1.54 |
| Index build | 4 | 231 | 106 | **2.17x** | 2.14 – 2.38 |
| Index build, fff told to use every core | 2 | 239 | 173 | **1.38x** | 1.33 – 1.45 |
| Index build, fff told to use every core | 4 | 145 | 108 | **1.34x** | 1.27 – 1.44 |
| Fuzzy file search | 1 | 79.5 | 24.0 | **3.32x** | 3.18 – 3.39 |
| Fuzzy file search | 2 | 42.5 | 13.8 | **3.09x** | 2.91 – 3.17 |
| Fuzzy file search | 4 | 24.8 | 9.15 | **2.70x** | 2.62 – 2.82 |
| File search without fuzzy text | 1 | 9.57 | 1.91 | **5.01x** | 4.75 – 5.23 |
| File search without fuzzy text | 2 | 6.95 | 1.92 | **3.62x** | 3.03 – 3.94 |
| File search without fuzzy text | 4 | 4.92 | 1.91 | **2.57x** | 2.29 – 2.79 |
| Grep, first page of 50 | 1 | 12.9 | 3.60 | **3.57x** | 3.31 – 3.79 |
| Grep, first page of 50 | 2 | 7.66 | 2.29 | **3.34x** | 3.04 – 3.64 |
| Grep, first page of 50 | 4 | 6.21 | 1.61 | **3.86x** | 3.57 – 4.31 |
| Grep, no match (reads every file) | 1 | 488 | 503 | **0.97x** | 0.95 – 0.98 |
| Grep, no match (reads every file) | 2 | 257 | 252 | **1.02x** | 1.01 – 1.05 |
| Grep, no match (reads every file) | 4 | 169 | 146 | **1.16x** | 1.01 – 1.24 |
| Grep, all matches | 1 | 1052 | 1033 | **1.02x** | 0.98 – 1.03 |
| Grep, all matches | 2 | 573 | 520 | **1.10x** | 1.06 – 1.13 |
| Grep, all matches | 4 | 329 | 297 | **1.11x** | 1.05 – 1.23 |
| Whole process: index and one file search | 1 | 422 | 308 | **1.37x** | 1.29 – 1.44 |
| Whole process: index and one file search | 2 | 243 | 171 | **1.42x** | 1.30 – 1.52 |
| Whole process: index and one file search | 4 | 249 | 111 | **2.25x** | 2.09 – 2.55 |
| Whole process: index and one grep of every file | 1 | 962 | 830 | **1.16x** | 1.15 – 1.20 |
| Whole process: index and one grep of every file | 2 | 557 | 440 | **1.26x** | 1.18 – 1.32 |
| Whole process: index and one grep of every file | 4 | 418 | 246 | **1.70x** | 1.61 – 1.82 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 28.0 MB, bfff 14.6 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 8.67 | 1.80 | 4.82x |
| Fuzzy file search | `controller` | 1 | 5.57 | 2.38 | 2.34x |
| Fuzzy file search | `drivers/net` | 1 | 15.3 | 7.32 | 2.09x |
| Fuzzy file search | `drivers ethernet` | 1 | 13.8 | 3.98 | 3.47x |
| Fuzzy file search | `contrller` | 1 | 7.07 | 2.95 | 2.39x |
| Fuzzy file search | `Makefile` | 1 | 3.32 | 2.26 | 1.47x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 1 | 25.8 | 3.29 | 7.85x |
| Fuzzy file search | `mo` | 2 | 4.86 | 1.33 | 3.65x |
| Fuzzy file search | `controller` | 2 | 3.01 | 1.40 | 2.15x |
| Fuzzy file search | `drivers/net` | 2 | 7.87 | 3.84 | 2.05x |
| Fuzzy file search | `drivers ethernet` | 2 | 7.01 | 2.27 | 3.08x |
| Fuzzy file search | `contrller` | 2 | 3.94 | 1.78 | 2.21x |
| Fuzzy file search | `Makefile` | 2 | 2.04 | 1.26 | 1.62x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 2 | 13.7 | 1.87 | 7.33x |
| Fuzzy file search | `mo` | 4 | 2.93 | 0.87 | 3.38x |
| Fuzzy file search | `controller` | 4 | 1.92 | 0.97 | 1.99x |
| Fuzzy file search | `drivers/net` | 4 | 4.42 | 2.55 | 1.73x |
| Fuzzy file search | `drivers ethernet` | 4 | 4.05 | 1.46 | 2.78x |
| Fuzzy file search | `contrller` | 4 | 2.31 | 1.28 | 1.80x |
| Fuzzy file search | `Makefile` | 4 | 1.29 | 0.82 | 1.57x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 4 | 7.83 | 1.21 | 6.47x |
| File search without fuzzy text | ` ` | 1 | 0.24 | 0.042 | 5.74x |
| File search without fuzzy text | `*.c` | 1 | 2.77 | 0.67 | 4.16x |
| File search without fuzzy text | `drivers/ !test` | 1 | 6.55 | 1.20 | 5.46x |
| File search without fuzzy text | ` ` | 2 | 0.21 | 0.041 | 5.11x |
| File search without fuzzy text | `*.c` | 2 | 2.11 | 0.66 | 3.20x |
| File search without fuzzy text | `drivers/ !test` | 2 | 4.64 | 1.22 | 3.80x |
| File search without fuzzy text | ` ` | 4 | 0.15 | 0.054 | 2.77x |
| File search without fuzzy text | `*.c` | 4 | 1.76 | 0.64 | 2.74x |
| File search without fuzzy text | `drivers/ !test` | 4 | 3.00 | 1.22 | 2.47x |
| Grep, first page of 50 | `Controller` | 1 | 3.74 | 1.45 | 2.57x |
| Grep, first page of 50 | `controller` | 1 | 0.71 | 0.028 | 25.48x |
| Grep, first page of 50 | `struct` | 1 | 0.71 | 0.013 | 56.27x |
| Grep, first page of 50 | `import ` | 1 | 3.93 | 1.07 | 3.68x |
| Grep, first page of 50 | `TODO` | 1 | 3.77 | 1.04 | 3.62x |
| Grep, first page of 50 | `Controller` | 2 | 1.90 | 0.86 | 2.20x |
| Grep, first page of 50 | `controller` | 2 | 0.63 | 0.023 | 27.39x |
| Grep, first page of 50 | `struct` | 2 | 0.67 | 0.012 | 57.22x |
| Grep, first page of 50 | `import ` | 2 | 2.38 | 0.72 | 3.32x |
| Grep, first page of 50 | `TODO` | 2 | 2.07 | 0.67 | 3.08x |
| Grep, first page of 50 | `Controller` | 4 | 1.59 | 0.59 | 2.71x |
| Grep, first page of 50 | `controller` | 4 | 0.73 | 0.023 | 31.60x |
| Grep, first page of 50 | `struct` | 4 | 0.71 | 0.012 | 61.18x |
| Grep, first page of 50 | `import ` | 4 | 1.58 | 0.49 | 3.22x |
| Grep, first page of 50 | `TODO` | 4 | 1.60 | 0.50 | 3.24x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 488 | 503 | 0.97x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 257 | 252 | 1.02x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 169 | 146 | 1.16x |
| Grep, all matches | `Controller` | 1 | 489 | 497 | 0.98x |
| Grep, all matches | `controller` | 1 | 564 | 536 | 1.05x |
| Grep, all matches | `Controller` | 2 | 255 | 248 | 1.03x |
| Grep, all matches | `controller` | 2 | 318 | 273 | 1.17x |
| Grep, all matches | `Controller` | 4 | 149 | 135 | 1.10x |
| Grep, all matches | `controller` | 4 | 180 | 162 | 1.11x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 1476, bfff 434 (**3.40x**). Peak memory: fff 230 MB, bfff 105 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 7.32 | 0.083 | 88.24x |
| `netif_carrier_off` | 8.64 | 0.58 | 14.99x |
| `netfi_carrier_off` | 52.6 | 0.42 | 125.96x |
| `TODO` | 1.22 | 0.033 | 37.01x |
| `Controller` | 1.68 | 0.42 | 3.98x |

A whole `bfff grep` command for a word that is nowhere: 259 without an index, 109 with one that an earlier command saved (`--indexed`, 73.2 MB; the command that saved it took 561).

Binary size, stripped: bfff 1.11 MB; the reference harness 11.3 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.01x, 1.07x, 1.04x, 0.99x, 1.01x, 0.97x, 1.05x, 1.06x, 1.03x, 0.97x, 0.99x, 0.96x.
