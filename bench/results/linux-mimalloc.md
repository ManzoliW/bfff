AMD EPYC 7763 64-Core Processor, 4 CPUs, Linux 7.0.0-1020-azure, SIMD layout avx2. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## linux

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 531 | 381 | **1.39x** | 1.36 – 1.40 |
| Index build | 2 | 375 | 297 | **1.26x** | 1.25 – 1.32 |
| Index build | 4 | 285 | 166 | **1.72x** | 1.67 – 1.80 |
| Index build, fff told to use every core | 2 | 369 | 290 | **1.27x** | 1.24 – 1.35 |
| Index build, fff told to use every core | 4 | 221 | 161 | **1.37x** | 1.34 – 1.38 |
| Fuzzy file search | 1 | 111 | 40.3 | **2.76x** | 2.74 – 2.76 |
| Fuzzy file search | 2 | 80.3 | 39.5 | **2.03x** | 2.03 – 2.04 |
| Fuzzy file search | 4 | 42.1 | 20.7 | **2.03x** | 2.02 – 2.04 |
| File search without fuzzy text | 1 | 13.2 | 2.99 | **4.42x** | 4.40 – 4.44 |
| File search without fuzzy text | 2 | 11.8 | 3.00 | **3.93x** | 3.91 – 3.96 |
| File search without fuzzy text | 4 | 7.18 | 3.00 | **2.39x** | 2.37 – 2.40 |
| Grep, first page of 50 | 1 | 14.9 | 5.47 | **2.72x** | 2.69 – 2.77 |
| Grep, first page of 50 | 2 | 11.6 | 4.12 | **2.82x** | 2.78 – 2.86 |
| Grep, first page of 50 | 4 | 8.64 | 2.56 | **3.37x** | 3.30 – 3.41 |
| Grep, no match (reads every file) | 1 | 581 | 618 | **0.94x** | 0.94 – 0.94 |
| Grep, no match (reads every file) | 2 | 404 | 410 | **0.99x** | 0.98 – 0.99 |
| Grep, no match (reads every file) | 4 | 227 | 217 | **1.05x** | 1.04 – 1.05 |
| Grep, all matches | 1 | 1247 | 1266 | **0.99x** | 0.98 – 0.99 |
| Grep, all matches | 2 | 880 | 852 | **1.03x** | 1.03 – 1.04 |
| Grep, all matches | 4 | 486 | 452 | **1.07x** | 1.07 – 1.08 |
| Whole process: index and one file search | 1 | 512 | 385 | **1.33x** | 1.32 – 1.34 |
| Whole process: index and one file search | 2 | 372 | 296 | **1.26x** | 1.25 – 1.31 |
| Whole process: index and one file search | 4 | 291 | 171 | **1.70x** | 1.67 – 1.75 |
| Whole process: index and one grep of every file | 1 | 1154 | 1031 | **1.12x** | 1.12 – 1.12 |
| Whole process: index and one grep of every file | 2 | 837 | 731 | **1.14x** | 1.13 – 1.15 |
| Whole process: index and one grep of every file | 4 | 570 | 400 | **1.43x** | 1.41 – 1.44 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 73.2 MB, bfff 14.6 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 11.8 | 4.56 | 2.58x |
| Fuzzy file search | `controller` | 1 | 7.79 | 4.01 | 1.94x |
| Fuzzy file search | `drivers/net` | 1 | 20.3 | 11.3 | 1.79x |
| Fuzzy file search | `drivers ethernet` | 1 | 19.1 | 6.27 | 3.04x |
| Fuzzy file search | `contrller` | 1 | 10.2 | 4.89 | 2.09x |
| Fuzzy file search | `Makefile` | 1 | 4.68 | 3.97 | 1.18x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 1 | 37.3 | 5.28 | 7.06x |
| Fuzzy file search | `mo` | 2 | 8.75 | 4.73 | 1.85x |
| Fuzzy file search | `controller` | 2 | 5.95 | 4.02 | 1.48x |
| Fuzzy file search | `drivers/net` | 2 | 13.5 | 10.6 | 1.27x |
| Fuzzy file search | `drivers ethernet` | 2 | 13.1 | 5.83 | 2.24x |
| Fuzzy file search | `contrller` | 2 | 7.45 | 5.33 | 1.40x |
| Fuzzy file search | `Makefile` | 2 | 3.86 | 3.86 | 1.00x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 2 | 27.7 | 5.14 | 5.39x |
| Fuzzy file search | `mo` | 4 | 4.56 | 2.51 | 1.82x |
| Fuzzy file search | `controller` | 4 | 3.32 | 2.16 | 1.54x |
| Fuzzy file search | `drivers/net` | 4 | 6.98 | 5.46 | 1.28x |
| Fuzzy file search | `drivers ethernet` | 4 | 6.89 | 3.09 | 2.23x |
| Fuzzy file search | `contrller` | 4 | 3.96 | 2.76 | 1.44x |
| Fuzzy file search | `Makefile` | 4 | 2.18 | 2.08 | 1.05x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 4 | 14.2 | 2.68 | 5.31x |
| File search without fuzzy text | ` ` | 1 | 0.38 | 0.080 | 4.76x |
| File search without fuzzy text | `*.c` | 1 | 3.82 | 1.02 | 3.75x |
| File search without fuzzy text | `drivers/ !test` | 1 | 9.04 | 1.90 | 4.77x |
| File search without fuzzy text | ` ` | 2 | 0.36 | 0.080 | 4.45x |
| File search without fuzzy text | `*.c` | 2 | 3.59 | 1.02 | 3.52x |
| File search without fuzzy text | `drivers/ !test` | 2 | 7.82 | 1.90 | 4.12x |
| File search without fuzzy text | ` ` | 4 | 0.20 | 0.080 | 2.49x |
| File search without fuzzy text | `*.c` | 4 | 2.39 | 1.02 | 2.34x |
| File search without fuzzy text | `drivers/ !test` | 4 | 4.59 | 1.90 | 2.41x |
| Grep, first page of 50 | `Controller` | 1 | 4.14 | 2.15 | 1.92x |
| Grep, first page of 50 | `controller` | 1 | 1.03 | 0.045 | 22.85x |
| Grep, first page of 50 | `struct` | 1 | 1.02 | 0.022 | 46.84x |
| Grep, first page of 50 | `import ` | 1 | 4.47 | 1.62 | 2.76x |
| Grep, first page of 50 | `TODO` | 1 | 4.23 | 1.63 | 2.59x |
| Grep, first page of 50 | `Controller` | 2 | 3.12 | 1.51 | 2.06x |
| Grep, first page of 50 | `controller` | 2 | 1.04 | 0.045 | 23.19x |
| Grep, first page of 50 | `struct` | 2 | 1.02 | 0.022 | 46.24x |
| Grep, first page of 50 | `import ` | 2 | 3.26 | 1.27 | 2.56x |
| Grep, first page of 50 | `TODO` | 2 | 3.18 | 1.27 | 2.50x |
| Grep, first page of 50 | `Controller` | 4 | 2.16 | 0.93 | 2.33x |
| Grep, first page of 50 | `controller` | 4 | 1.05 | 0.045 | 23.16x |
| Grep, first page of 50 | `struct` | 4 | 1.04 | 0.022 | 46.65x |
| Grep, first page of 50 | `import ` | 4 | 2.22 | 0.78 | 2.83x |
| Grep, first page of 50 | `TODO` | 4 | 2.18 | 0.78 | 2.79x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 581 | 618 | 0.94x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 404 | 410 | 0.99x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 227 | 217 | 1.05x |
| Grep, all matches | `Controller` | 1 | 581 | 617 | 0.94x |
| Grep, all matches | `controller` | 1 | 666 | 649 | 1.03x |
| Grep, all matches | `Controller` | 2 | 409 | 411 | 0.99x |
| Grep, all matches | `controller` | 2 | 471 | 441 | 1.07x |
| Grep, all matches | `Controller` | 4 | 225 | 216 | 1.05x |
| Grep, all matches | `controller` | 4 | 261 | 236 | 1.10x |

### Against fff with its content index

fff's Neovim plugin and MCP server build a bigram index of all file contents at startup, which bfff does not have. Time until ready (4 threads): fff 1912, bfff 164. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 16.2 | 215 | 0.08x |
| `netif_carrier_off` | 9.67 | 9.47 | 1.02x |
| `Controller` | 2.53 | 0.91 | 2.79x |

Binary size, stripped: bfff 1.03 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x.
