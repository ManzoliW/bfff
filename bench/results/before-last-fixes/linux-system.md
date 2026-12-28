AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux 7.0.0-1020-azure, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with the system allocator. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## linux

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 408 | 302 | **1.35x** | 1.34 – 1.37 |
| Index build | 2 | 273 | 209 | **1.31x** | 1.25 – 1.34 |
| Index build | 4 | 215 | 116 | **1.86x** | 1.80 – 1.86 |
| Index build, fff told to use every core | 2 | 276 | 213 | **1.30x** | 1.27 – 1.33 |
| Index build, fff told to use every core | 4 | 155 | 118 | **1.32x** | 1.24 – 1.35 |
| Fuzzy file search | 1 | 72.6 | 23.9 | **3.04x** | 2.98 – 3.11 |
| Fuzzy file search | 2 | 47.4 | 22.0 | **2.15x** | 2.14 – 2.20 |
| Fuzzy file search | 4 | 25.5 | 11.7 | **2.18x** | 2.10 – 2.20 |
| File search without fuzzy text | 1 | 9.81 | 1.75 | **5.60x** | 4.97 – 5.76 |
| File search without fuzzy text | 2 | 7.93 | 1.75 | **4.53x** | 4.45 – 4.69 |
| File search without fuzzy text | 4 | 4.84 | 1.76 | **2.75x** | 2.68 – 2.82 |
| Grep, first page of 50 | 1 | 10.1 | 4.40 | **2.29x** | 2.20 – 2.41 |
| Grep, first page of 50 | 2 | 7.50 | 2.94 | **2.55x** | 2.40 – 2.66 |
| Grep, first page of 50 | 4 | 5.33 | 1.74 | **3.07x** | 3.02 – 3.12 |
| Grep, no match (reads every file) | 1 | 464 | 515 | **0.90x** | 0.90 – 0.91 |
| Grep, no match (reads every file) | 2 | 308 | 326 | **0.94x** | 0.94 – 0.95 |
| Grep, no match (reads every file) | 4 | 175 | 172 | **1.02x** | 1.01 – 1.03 |
| Grep, all matches | 1 | 1011 | 1061 | **0.95x** | 0.95 – 0.96 |
| Grep, all matches | 2 | 700 | 687 | **1.02x** | 1.01 – 1.02 |
| Grep, all matches | 4 | 387 | 364 | **1.06x** | 1.06 – 1.07 |
| Whole process: index and one file search | 1 | 420 | 308 | **1.37x** | 1.34 – 1.38 |
| Whole process: index and one file search | 2 | 282 | 222 | **1.27x** | 1.18 – 1.31 |
| Whole process: index and one file search | 4 | 231 | 124 | **1.87x** | 1.83 – 1.92 |
| Whole process: index and one grep of every file | 1 | 946 | 855 | **1.11x** | 1.09 – 1.13 |
| Whole process: index and one grep of every file | 2 | 652 | 578 | **1.13x** | 1.10 – 1.16 |
| Whole process: index and one grep of every file | 4 | 443 | 306 | **1.45x** | 1.43 – 1.52 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 28.6 MB, bfff 14.8 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 8.01 | 2.69 | 2.98x |
| Fuzzy file search | `controller` | 1 | 5.00 | 2.34 | 2.13x |
| Fuzzy file search | `drivers/net` | 1 | 14.1 | 6.67 | 2.11x |
| Fuzzy file search | `drivers ethernet` | 1 | 12.2 | 3.79 | 3.21x |
| Fuzzy file search | `contrller` | 1 | 6.55 | 2.88 | 2.28x |
| Fuzzy file search | `Makefile` | 1 | 3.01 | 2.38 | 1.27x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 1 | 23.8 | 3.12 | 7.63x |
| Fuzzy file search | `mo` | 2 | 5.76 | 2.61 | 2.21x |
| Fuzzy file search | `controller` | 2 | 3.43 | 2.21 | 1.55x |
| Fuzzy file search | `drivers/net` | 2 | 8.52 | 5.94 | 1.43x |
| Fuzzy file search | `drivers ethernet` | 2 | 7.64 | 3.31 | 2.31x |
| Fuzzy file search | `contrller` | 2 | 4.27 | 2.97 | 1.44x |
| Fuzzy file search | `Makefile` | 2 | 2.19 | 2.14 | 1.03x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 2 | 15.6 | 2.84 | 5.49x |
| Fuzzy file search | `mo` | 4 | 2.95 | 1.41 | 2.10x |
| Fuzzy file search | `controller` | 4 | 1.96 | 1.20 | 1.63x |
| Fuzzy file search | `drivers/net` | 4 | 4.42 | 3.10 | 1.42x |
| Fuzzy file search | `drivers ethernet` | 4 | 4.13 | 1.79 | 2.31x |
| Fuzzy file search | `contrller` | 4 | 2.37 | 1.56 | 1.52x |
| Fuzzy file search | `Makefile` | 4 | 1.32 | 1.18 | 1.12x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 4 | 8.37 | 1.50 | 5.60x |
| File search without fuzzy text | ` ` | 1 | 0.22 | 0.041 | 5.32x |
| File search without fuzzy text | `*.c` | 1 | 3.13 | 0.59 | 5.28x |
| File search without fuzzy text | `drivers/ !test` | 1 | 6.46 | 1.12 | 5.79x |
| File search without fuzzy text | ` ` | 2 | 0.24 | 0.041 | 5.80x |
| File search without fuzzy text | `*.c` | 2 | 2.52 | 0.59 | 4.25x |
| File search without fuzzy text | `drivers/ !test` | 2 | 5.17 | 1.12 | 4.63x |
| File search without fuzzy text | ` ` | 4 | 0.12 | 0.041 | 2.88x |
| File search without fuzzy text | `*.c` | 4 | 1.68 | 0.60 | 2.81x |
| File search without fuzzy text | `drivers/ !test` | 4 | 3.03 | 1.12 | 2.71x |
| Grep, first page of 50 | `Controller` | 1 | 2.89 | 1.68 | 1.72x |
| Grep, first page of 50 | `controller` | 1 | 0.63 | 0.037 | 17.14x |
| Grep, first page of 50 | `struct` | 1 | 0.63 | 0.016 | 38.63x |
| Grep, first page of 50 | `import ` | 1 | 3.03 | 1.37 | 2.22x |
| Grep, first page of 50 | `TODO` | 1 | 2.90 | 1.30 | 2.22x |
| Grep, first page of 50 | `Controller` | 2 | 2.02 | 1.07 | 1.88x |
| Grep, first page of 50 | `controller` | 2 | 0.61 | 0.037 | 16.47x |
| Grep, first page of 50 | `struct` | 2 | 0.61 | 0.017 | 36.44x |
| Grep, first page of 50 | `import ` | 2 | 2.26 | 0.93 | 2.42x |
| Grep, first page of 50 | `TODO` | 2 | 2.00 | 0.88 | 2.27x |
| Grep, first page of 50 | `Controller` | 4 | 1.33 | 0.61 | 2.17x |
| Grep, first page of 50 | `controller` | 4 | 0.63 | 0.037 | 16.94x |
| Grep, first page of 50 | `struct` | 4 | 0.63 | 0.017 | 37.72x |
| Grep, first page of 50 | `import ` | 4 | 1.42 | 0.55 | 2.57x |
| Grep, first page of 50 | `TODO` | 4 | 1.32 | 0.52 | 2.56x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 464 | 515 | 0.90x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 308 | 326 | 0.94x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 175 | 172 | 1.02x |
| Grep, all matches | `Controller` | 1 | 468 | 513 | 0.91x |
| Grep, all matches | `controller` | 1 | 544 | 548 | 0.99x |
| Grep, all matches | `Controller` | 2 | 323 | 332 | 0.97x |
| Grep, all matches | `controller` | 2 | 377 | 355 | 1.06x |
| Grep, all matches | `Controller` | 4 | 177 | 174 | 1.02x |
| Grep, all matches | `controller` | 4 | 210 | 190 | 1.11x |

### Against fff with its content index

fff's Neovim plugin and MCP server build a bigram index of all file contents at startup, which bfff does not have. Time until ready (4 threads): fff 1357, bfff 119. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 13.8 | 173 | 0.08x |
| `netif_carrier_off` | 7.42 | 7.94 | 0.93x |
| `Controller` | 1.49 | 0.65 | 2.30x |

Binary size, stripped: bfff 1.03 MB; the reference harness 11.2 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.01x, 1.00x, 1.00x, 1.01x, 1.00x, 0.97x, 1.01x, 1.00x, 0.99x, 1.00x, 1.00x, 0.99x.
