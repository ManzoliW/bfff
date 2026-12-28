AMD EPYC 9V74 80-Core Processor, 4 CPUs, Linux 7.0.0-1020-azure, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with the system allocator. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## linux

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 577 | 399 | **1.45x** | 1.35 – 1.53 |
| Index build | 2 | 393 | 299 | **1.31x** | 1.26 – 1.47 |
| Index build | 4 | 314 | 167 | **1.88x** | 1.75 – 1.96 |
| Index build, fff told to use every core | 2 | 394 | 296 | **1.33x** | 1.29 – 1.45 |
| Index build, fff told to use every core | 4 | 229 | 170 | **1.35x** | 1.27 – 1.35 |
| Fuzzy file search | 1 | 113 | 41.1 | **2.75x** | 2.77 – 2.83 |
| Fuzzy file search | 2 | 82.5 | 40.2 | **2.05x** | 2.03 – 2.06 |
| Fuzzy file search | 4 | 42.9 | 20.8 | **2.07x** | 2.03 – 2.12 |
| File search without fuzzy text | 1 | 14.7 | 3.05 | **4.84x** | 4.43 – 5.28 |
| File search without fuzzy text | 2 | 13.2 | 3.09 | **4.27x** | 4.04 – 4.49 |
| File search without fuzzy text | 4 | 7.96 | 3.16 | **2.52x** | 2.34 – 2.79 |
| Grep, first page of 50 | 1 | 17.5 | 6.20 | **2.82x** | 2.58 – 2.95 |
| Grep, first page of 50 | 2 | 12.6 | 4.16 | **3.04x** | 2.85 – 3.31 |
| Grep, first page of 50 | 4 | 9.15 | 2.50 | **3.66x** | 3.49 – 3.99 |
| Grep, no match (reads every file) | 1 | 651 | 691 | **0.94x** | 0.94 – 0.95 |
| Grep, no match (reads every file) | 2 | 438 | 444 | **0.99x** | 0.98 – 0.99 |
| Grep, no match (reads every file) | 4 | 242 | 233 | **1.04x** | 1.03 – 1.05 |
| Grep, all matches | 1 | 1369 | 1361 | **1.01x** | 0.99 – 1.02 |
| Grep, all matches | 2 | 964 | 906 | **1.06x** | 1.05 – 1.08 |
| Grep, all matches | 4 | 478 | 431 | **1.11x** | 1.09 – 1.12 |
| Whole process: index and one file search | 1 | 558 | 398 | **1.40x** | 1.40 – 1.47 |
| Whole process: index and one file search | 2 | 401 | 300 | **1.34x** | 1.27 – 1.36 |
| Whole process: index and one file search | 4 | 316 | 174 | **1.82x** | 1.76 – 1.90 |
| Whole process: index and one grep of every file | 1 | 1194 | 1042 | **1.15x** | 1.13 – 1.17 |
| Whole process: index and one grep of every file | 2 | 796 | 683 | **1.17x** | 1.15 – 1.18 |
| Whole process: index and one grep of every file | 4 | 553 | 380 | **1.46x** | 1.42 – 1.48 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 28.2 MB, bfff 14.9 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 13.6 | 4.59 | 2.96x |
| Fuzzy file search | `controller` | 1 | 7.70 | 4.23 | 1.82x |
| Fuzzy file search | `drivers/net` | 1 | 20.8 | 11.4 | 1.82x |
| Fuzzy file search | `drivers ethernet` | 1 | 19.2 | 6.45 | 2.98x |
| Fuzzy file search | `contrller` | 1 | 10.0 | 5.05 | 1.98x |
| Fuzzy file search | `Makefile` | 1 | 4.61 | 3.97 | 1.16x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 1 | 36.9 | 5.35 | 6.90x |
| Fuzzy file search | `mo` | 2 | 10.5 | 4.66 | 2.25x |
| Fuzzy file search | `controller` | 2 | 5.99 | 4.25 | 1.41x |
| Fuzzy file search | `drivers/net` | 2 | 14.7 | 10.7 | 1.38x |
| Fuzzy file search | `drivers ethernet` | 2 | 12.8 | 6.17 | 2.08x |
| Fuzzy file search | `contrller` | 2 | 7.39 | 5.47 | 1.35x |
| Fuzzy file search | `Makefile` | 2 | 4.02 | 3.85 | 1.04x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 2 | 27.1 | 5.16 | 5.25x |
| Fuzzy file search | `mo` | 4 | 5.36 | 2.46 | 2.18x |
| Fuzzy file search | `controller` | 4 | 3.26 | 2.23 | 1.46x |
| Fuzzy file search | `drivers/net` | 4 | 7.40 | 5.26 | 1.41x |
| Fuzzy file search | `drivers ethernet` | 4 | 6.96 | 3.19 | 2.18x |
| Fuzzy file search | `contrller` | 4 | 3.92 | 2.71 | 1.45x |
| Fuzzy file search | `Makefile` | 4 | 2.19 | 2.11 | 1.04x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 4 | 13.8 | 2.81 | 4.91x |
| File search without fuzzy text | ` ` | 1 | 0.41 | 0.084 | 4.84x |
| File search without fuzzy text | `*.c` | 1 | 4.30 | 1.03 | 4.17x |
| File search without fuzzy text | `drivers/ !test` | 1 | 10.0 | 1.93 | 5.19x |
| File search without fuzzy text | ` ` | 2 | 0.40 | 0.088 | 4.59x |
| File search without fuzzy text | `*.c` | 2 | 4.14 | 1.02 | 4.04x |
| File search without fuzzy text | `drivers/ !test` | 2 | 8.65 | 1.98 | 4.38x |
| File search without fuzzy text | ` ` | 4 | 0.22 | 0.087 | 2.57x |
| File search without fuzzy text | `*.c` | 4 | 2.79 | 1.05 | 2.65x |
| File search without fuzzy text | `drivers/ !test` | 4 | 4.94 | 2.02 | 2.45x |
| Grep, first page of 50 | `Controller` | 1 | 4.84 | 2.45 | 1.97x |
| Grep, first page of 50 | `controller` | 1 | 1.04 | 0.050 | 20.94x |
| Grep, first page of 50 | `struct` | 1 | 1.03 | 0.024 | 43.84x |
| Grep, first page of 50 | `import ` | 1 | 5.49 | 1.85 | 2.97x |
| Grep, first page of 50 | `TODO` | 1 | 5.09 | 1.83 | 2.78x |
| Grep, first page of 50 | `Controller` | 2 | 3.37 | 1.53 | 2.20x |
| Grep, first page of 50 | `controller` | 2 | 1.07 | 0.047 | 22.72x |
| Grep, first page of 50 | `struct` | 2 | 1.06 | 0.023 | 46.65x |
| Grep, first page of 50 | `import ` | 2 | 3.74 | 1.28 | 2.93x |
| Grep, first page of 50 | `TODO` | 2 | 3.40 | 1.27 | 2.67x |
| Grep, first page of 50 | `Controller` | 4 | 2.25 | 0.91 | 2.47x |
| Grep, first page of 50 | `controller` | 4 | 1.07 | 0.048 | 22.20x |
| Grep, first page of 50 | `struct` | 4 | 1.04 | 0.023 | 45.34x |
| Grep, first page of 50 | `import ` | 4 | 2.46 | 0.76 | 3.22x |
| Grep, first page of 50 | `TODO` | 4 | 2.33 | 0.76 | 3.08x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 651 | 691 | 0.94x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 438 | 444 | 0.99x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 242 | 233 | 1.04x |
| Grep, all matches | `Controller` | 1 | 636 | 665 | 0.96x |
| Grep, all matches | `controller` | 1 | 733 | 697 | 1.05x |
| Grep, all matches | `Controller` | 2 | 437 | 439 | 1.00x |
| Grep, all matches | `controller` | 2 | 527 | 467 | 1.13x |
| Grep, all matches | `Controller` | 4 | 212 | 207 | 1.02x |
| Grep, all matches | `controller` | 4 | 266 | 224 | 1.19x |

### Against fff with its content index

fff's Neovim plugin and MCP server build a bigram index of all file contents at startup, which bfff does not have. Time until ready (4 threads): fff 2137, bfff 176. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 15.3 | 209 | 0.07x |
| `netif_carrier_off` | 9.68 | 9.92 | 0.98x |
| `Controller` | 2.41 | 0.87 | 2.77x |

Binary size, stripped: bfff 1.03 MB; the reference harness 11.2 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 0.99x, 1.00x, 1.01x, 1.00x, 0.99x, 1.00x, 1.02x, 1.00x, 1.00x, 1.01x, 1.00x.
