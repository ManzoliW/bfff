AMD EPYC 9355P 32-Core Processor, 8 CPUs, Linux 7.0, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0, fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## linux

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 375 | 290 | **1.29x** | 1.29 – 1.38 |
| Index build | 2 | 202 | 167 | **1.20x** | 1.13 – 1.33 |
| Index build | 4 | 198 | 104 | **1.90x** | 1.79 – 2.18 |
| Index build, fff told to use every core | 2 | 200 | 169 | **1.18x** | 1.12 – 1.25 |
| Index build, fff told to use every core | 4 | 120 | 106 | **1.14x** | 1.12 – 1.37 |
| Fuzzy file search | 1 | 74.0 | 22.1 | **3.34x** | 3.25 – 3.39 |
| Fuzzy file search | 2 | 39.1 | 12.4 | **3.14x** | 2.93 – 3.20 |
| Fuzzy file search | 4 | 22.0 | 7.97 | **2.76x** | 2.47 – 3.10 |
| File search without fuzzy text | 1 | 8.96 | 1.79 | **5.00x** | 4.93 – 5.18 |
| File search without fuzzy text | 2 | 5.62 | 1.77 | **3.17x** | 3.09 – 3.43 |
| File search without fuzzy text | 4 | 4.38 | 1.74 | **2.51x** | 2.17 – 2.53 |
| Grep, first page of 50 | 1 | 9.58 | 3.13 | **3.06x** | 2.92 – 3.24 |
| Grep, first page of 50 | 2 | 7.26 | 2.57 | **2.83x** | 2.36 – 3.46 |
| Grep, first page of 50 | 4 | 5.20 | 1.60 | **3.25x** | 3.10 – 3.50 |
| Grep, no match (reads every file) | 1 | 440 | 460 | **0.96x** | 0.94 – 0.96 |
| Grep, no match (reads every file) | 2 | 232 | 239 | **0.97x** | 0.91 – 1.06 |
| Grep, no match (reads every file) | 4 | 147 | 148 | **0.99x** | 0.88 – 1.01 |
| Grep, all matches | 1 | 985 | 966 | **1.02x** | 1.01 – 1.03 |
| Grep, all matches | 2 | 551 | 527 | **1.05x** | 1.01 – 1.08 |
| Grep, all matches | 4 | 334 | 313 | **1.07x** | 0.99 – 1.12 |
| Whole process: index and one file search | 1 | 412 | 318 | **1.29x** | 1.25 – 1.34 |
| Whole process: index and one file search | 2 | 231 | 188 | **1.23x** | 1.13 – 1.23 |
| Whole process: index and one file search | 4 | 250 | 124 | **2.02x** | 2.01 – 2.17 |
| Whole process: index and one grep of every file | 1 | 984 | 859 | **1.15x** | 1.10 – 1.17 |
| Whole process: index and one grep of every file | 2 | 543 | 483 | **1.13x** | 1.12 – 1.25 |
| Whole process: index and one grep of every file | 4 | 428 | 254 | **1.68x** | 1.56 – 1.71 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 61.1 MB, bfff 14.6 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 8.12 | 1.66 | 4.90x |
| Fuzzy file search | `controller` | 1 | 5.01 | 2.21 | 2.27x |
| Fuzzy file search | `drivers/net` | 1 | 14.3 | 6.77 | 2.12x |
| Fuzzy file search | `drivers ethernet` | 1 | 12.7 | 3.66 | 3.47x |
| Fuzzy file search | `contrller` | 1 | 6.71 | 2.72 | 2.47x |
| Fuzzy file search | `Makefile` | 1 | 3.06 | 2.06 | 1.48x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 1 | 24.0 | 3.03 | 7.93x |
| Fuzzy file search | `mo` | 2 | 4.49 | 1.18 | 3.81x |
| Fuzzy file search | `controller` | 2 | 2.84 | 1.29 | 2.19x |
| Fuzzy file search | `drivers/net` | 2 | 7.42 | 3.54 | 2.10x |
| Fuzzy file search | `drivers ethernet` | 2 | 6.67 | 1.99 | 3.34x |
| Fuzzy file search | `contrller` | 2 | 3.60 | 1.71 | 2.11x |
| Fuzzy file search | `Makefile` | 2 | 1.75 | 1.14 | 1.53x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 2 | 12.3 | 1.58 | 7.79x |
| Fuzzy file search | `mo` | 4 | 2.69 | 0.72 | 3.72x |
| Fuzzy file search | `controller` | 4 | 1.76 | 0.79 | 2.22x |
| Fuzzy file search | `drivers/net` | 4 | 3.99 | 2.27 | 1.76x |
| Fuzzy file search | `drivers ethernet` | 4 | 3.68 | 1.37 | 2.68x |
| Fuzzy file search | `contrller` | 4 | 2.08 | 1.13 | 1.83x |
| Fuzzy file search | `Makefile` | 4 | 1.11 | 0.75 | 1.49x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 4 | 6.69 | 0.93 | 7.16x |
| File search without fuzzy text | ` ` | 1 | 0.25 | 0.039 | 6.42x |
| File search without fuzzy text | `*.c` | 1 | 2.57 | 0.63 | 4.10x |
| File search without fuzzy text | `drivers/ !test` | 1 | 6.14 | 1.13 | 5.45x |
| File search without fuzzy text | ` ` | 2 | 0.14 | 0.041 | 3.41x |
| File search without fuzzy text | `*.c` | 2 | 1.87 | 0.61 | 3.04x |
| File search without fuzzy text | `drivers/ !test` | 2 | 3.61 | 1.12 | 3.23x |
| File search without fuzzy text | ` ` | 4 | 0.13 | 0.039 | 3.21x |
| File search without fuzzy text | `*.c` | 4 | 1.64 | 0.61 | 2.70x |
| File search without fuzzy text | `drivers/ !test` | 4 | 2.62 | 1.10 | 2.38x |
| Grep, first page of 50 | `Controller` | 1 | 2.71 | 1.24 | 2.18x |
| Grep, first page of 50 | `controller` | 1 | 0.61 | 0.023 | 27.20x |
| Grep, first page of 50 | `struct` | 1 | 0.61 | 0.011 | 53.90x |
| Grep, first page of 50 | `import ` | 1 | 3.00 | 0.94 | 3.19x |
| Grep, first page of 50 | `TODO` | 1 | 2.65 | 0.92 | 2.90x |
| Grep, first page of 50 | `Controller` | 2 | 1.79 | 0.98 | 1.83x |
| Grep, first page of 50 | `controller` | 2 | 0.65 | 0.022 | 28.72x |
| Grep, first page of 50 | `struct` | 2 | 0.65 | 0.011 | 56.97x |
| Grep, first page of 50 | `import ` | 2 | 2.15 | 0.77 | 2.79x |
| Grep, first page of 50 | `TODO` | 2 | 2.04 | 0.79 | 2.59x |
| Grep, first page of 50 | `Controller` | 4 | 1.29 | 0.60 | 2.15x |
| Grep, first page of 50 | `controller` | 4 | 0.67 | 0.022 | 29.75x |
| Grep, first page of 50 | `struct` | 4 | 0.66 | 0.011 | 57.74x |
| Grep, first page of 50 | `import ` | 4 | 1.35 | 0.50 | 2.69x |
| Grep, first page of 50 | `TODO` | 4 | 1.23 | 0.46 | 2.66x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 440 | 460 | 0.96x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 232 | 239 | 0.97x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 147 | 148 | 0.99x |
| Grep, all matches | `Controller` | 1 | 453 | 474 | 0.96x |
| Grep, all matches | `controller` | 1 | 532 | 492 | 1.08x |
| Grep, all matches | `Controller` | 2 | 250 | 252 | 1.00x |
| Grep, all matches | `controller` | 2 | 301 | 275 | 1.09x |
| Grep, all matches | `Controller` | 4 | 156 | 150 | 1.04x |
| Grep, all matches | `controller` | 4 | 178 | 162 | 1.10x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 1446, bfff 429 (**3.37x**). Peak memory: fff 314 MB, bfff 104 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 7.41 | 0.090 | 82.20x |
| `netif_carrier_off` | 8.62 | 0.60 | 14.33x |
| `netfi_carrier_off` | 53.1 | 0.44 | 119.45x |
| `TODO` | 1.47 | 0.032 | 45.34x |
| `Controller` | 1.87 | 0.43 | 4.30x |

A whole `bfff grep` command for a word that is nowhere: 296 without an index, 132 with one that an earlier command saved (`--indexed`, 73.2 MB; the command that saved it took 475).

Binary size, stripped: bfff 1.11 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.02x, 0.99x, 0.97x, 0.94x, 0.93x, 0.98x, 0.97x, 1.03x, 1.01x, 1.00x, 0.99x, 0.98x.
