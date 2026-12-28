Intel(R) Xeon(R) 6975P-C, 4 CPUs, Linux 7.0.0-1018-aws, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## linux

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 275 | 192 | **1.43x** | 1.42 – 1.44 |
| Index build | 2 | 163 | 111 | **1.47x** | 1.47 – 1.54 |
| Index build | 4 | 165 | 79.0 | **2.09x** | 2.04 – 2.10 |
| Index build, fff told to use every core | 2 | 162 | 109 | **1.49x** | 1.43 – 1.56 |
| Index build, fff told to use every core | 4 | 129 | 80.6 | **1.60x** | 1.54 – 1.64 |
| Fuzzy file search | 1 | 75.5 | 31.4 | **2.40x** | 2.39 – 2.41 |
| Fuzzy file search | 2 | 40.0 | 17.4 | **2.30x** | 2.29 – 2.31 |
| Fuzzy file search | 4 | 28.4 | 16.2 | **1.76x** | 1.76 – 1.77 |
| File search without fuzzy text | 1 | 11.0 | 2.27 | **4.82x** | 4.79 – 4.84 |
| File search without fuzzy text | 2 | 7.17 | 2.26 | **3.17x** | 3.14 – 3.20 |
| File search without fuzzy text | 4 | 6.14 | 2.27 | **2.71x** | 2.67 – 2.72 |
| Grep, first page of 50 | 1 | 9.47 | 3.17 | **2.98x** | 2.96 – 3.01 |
| Grep, first page of 50 | 2 | 7.38 | 2.23 | **3.31x** | 3.17 – 3.34 |
| Grep, first page of 50 | 4 | 6.45 | 1.74 | **3.70x** | 3.65 – 3.75 |
| Grep, no match (reads every file) | 1 | 378 | 387 | **0.98x** | 0.98 – 0.98 |
| Grep, no match (reads every file) | 2 | 225 | 222 | **1.01x** | 1.01 – 1.03 |
| Grep, no match (reads every file) | 4 | 168 | 154 | **1.09x** | 1.08 – 1.10 |
| Grep, all matches | 1 | 833 | 812 | **1.03x** | 1.02 – 1.03 |
| Grep, all matches | 2 | 506 | 471 | **1.07x** | 1.06 – 1.08 |
| Grep, all matches | 4 | 375 | 329 | **1.14x** | 1.13 – 1.15 |
| Whole process: index and one file search | 1 | 275 | 191 | **1.44x** | 1.44 – 1.44 |
| Whole process: index and one file search | 2 | 165 | 110 | **1.50x** | 1.45 – 1.52 |
| Whole process: index and one file search | 4 | 166 | 80.4 | **2.07x** | 2.05 – 2.17 |
| Whole process: index and one grep of every file | 1 | 684 | 592 | **1.15x** | 1.15 – 1.16 |
| Whole process: index and one grep of every file | 2 | 421 | 345 | **1.22x** | 1.20 – 1.26 |
| Whole process: index and one grep of every file | 4 | 360 | 244 | **1.47x** | 1.44 – 1.50 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 67.1 MB, bfff 14.9 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 8.09 | 3.35 | 2.42x |
| Fuzzy file search | `controller` | 1 | 5.57 | 3.21 | 1.73x |
| Fuzzy file search | `drivers/net` | 1 | 13.0 | 8.34 | 1.56x |
| Fuzzy file search | `drivers ethernet` | 1 | 11.7 | 5.04 | 2.31x |
| Fuzzy file search | `contrller` | 1 | 6.91 | 3.83 | 1.80x |
| Fuzzy file search | `Makefile` | 1 | 3.43 | 3.17 | 1.08x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 1 | 26.8 | 4.50 | 5.97x |
| Fuzzy file search | `mo` | 2 | 4.40 | 2.15 | 2.04x |
| Fuzzy file search | `controller` | 2 | 3.13 | 1.77 | 1.76x |
| Fuzzy file search | `drivers/net` | 2 | 6.78 | 4.39 | 1.55x |
| Fuzzy file search | `drivers ethernet` | 2 | 6.24 | 2.72 | 2.30x |
| Fuzzy file search | `contrller` | 2 | 3.73 | 2.30 | 1.62x |
| Fuzzy file search | `Makefile` | 2 | 2.05 | 1.72 | 1.19x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 2 | 13.7 | 2.35 | 5.82x |
| Fuzzy file search | `mo` | 4 | 3.32 | 1.82 | 1.83x |
| Fuzzy file search | `controller` | 4 | 2.44 | 1.71 | 1.42x |
| Fuzzy file search | `drivers/net` | 4 | 4.59 | 4.04 | 1.14x |
| Fuzzy file search | `drivers ethernet` | 4 | 4.36 | 2.48 | 1.75x |
| Fuzzy file search | `contrller` | 4 | 2.70 | 2.12 | 1.27x |
| Fuzzy file search | `Makefile` | 4 | 1.58 | 1.71 | 0.93x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 4 | 9.45 | 2.28 | 4.14x |
| File search without fuzzy text | ` ` | 1 | 0.33 | 0.062 | 5.34x |
| File search without fuzzy text | `*.c` | 1 | 3.15 | 0.81 | 3.88x |
| File search without fuzzy text | `drivers/ !test` | 1 | 7.48 | 1.40 | 5.35x |
| File search without fuzzy text | ` ` | 2 | 0.21 | 0.062 | 3.33x |
| File search without fuzzy text | `*.c` | 2 | 2.40 | 0.81 | 2.96x |
| File search without fuzzy text | `drivers/ !test` | 2 | 4.56 | 1.39 | 3.29x |
| File search without fuzzy text | ` ` | 4 | 0.18 | 0.062 | 2.84x |
| File search without fuzzy text | `*.c` | 4 | 2.20 | 0.81 | 2.72x |
| File search without fuzzy text | `drivers/ !test` | 4 | 3.76 | 1.40 | 2.70x |
| Grep, first page of 50 | `Controller` | 1 | 2.44 | 1.19 | 2.05x |
| Grep, first page of 50 | `controller` | 1 | 0.91 | 0.021 | 42.55x |
| Grep, first page of 50 | `struct` | 1 | 0.92 | 0.011 | 87.32x |
| Grep, first page of 50 | `import ` | 1 | 2.74 | 1.02 | 2.70x |
| Grep, first page of 50 | `TODO` | 1 | 2.45 | 0.93 | 2.63x |
| Grep, first page of 50 | `Controller` | 2 | 1.84 | 0.79 | 2.34x |
| Grep, first page of 50 | `controller` | 2 | 0.88 | 0.021 | 41.80x |
| Grep, first page of 50 | `struct` | 2 | 0.87 | 0.011 | 80.84x |
| Grep, first page of 50 | `import ` | 2 | 1.96 | 0.73 | 2.68x |
| Grep, first page of 50 | `TODO` | 2 | 1.83 | 0.68 | 2.68x |
| Grep, first page of 50 | `Controller` | 4 | 1.51 | 0.61 | 2.46x |
| Grep, first page of 50 | `controller` | 4 | 0.92 | 0.021 | 42.90x |
| Grep, first page of 50 | `struct` | 4 | 0.91 | 0.011 | 84.77x |
| Grep, first page of 50 | `import ` | 4 | 1.61 | 0.58 | 2.76x |
| Grep, first page of 50 | `TODO` | 4 | 1.50 | 0.51 | 2.92x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 378 | 387 | 0.98x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 225 | 222 | 1.01x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 168 | 154 | 1.09x |
| Grep, all matches | `Controller` | 1 | 372 | 378 | 0.98x |
| Grep, all matches | `controller` | 1 | 461 | 434 | 1.06x |
| Grep, all matches | `Controller` | 2 | 227 | 218 | 1.04x |
| Grep, all matches | `controller` | 2 | 280 | 253 | 1.10x |
| Grep, all matches | `Controller` | 4 | 166 | 150 | 1.11x |
| Grep, all matches | `controller` | 4 | 209 | 179 | 1.17x |

### Against fff with its content index

fff's Neovim plugin and MCP server build a bigram index of all file contents at startup, which bfff does not have. Time until ready (4 threads): fff 1426, bfff 77.8. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 14.0 | 151 | 0.09x |
| `netif_carrier_off` | 8.06 | 7.53 | 1.07x |
| `Controller` | 1.84 | 0.58 | 3.18x |

Binary size, stripped: bfff 1.03 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x.
