AMD EPYC 9355P 32-Core Processor, 8 CPUs, Linux 7.0, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0, fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## linux

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 409 | 248 | **1.65x** | 1.57 – 1.75 |
| Index build | 4 | 224 | 77.0 | **2.91x** | 2.56 – 3.08 |
| Index build, fff told to use every core | 4 | 127 | 76.8 | **1.66x** | 1.45 – 1.78 |
| Fuzzy file search | 1 | 78.7 | 23.1 | **3.41x** | 3.17 – 3.42 |
| Fuzzy file search | 4 | 24.0 | 9.66 | **2.49x** | 2.29 – 2.69 |
| File search without fuzzy text | 1 | 9.86 | 2.03 | **4.87x** | 4.54 – 5.12 |
| File search without fuzzy text | 4 | 4.88 | 2.14 | **2.29x** | 1.95 – 2.53 |
| Grep, first page of 50 | 1 | 12.9 | 3.32 | **3.87x** | 3.14 – 4.18 |
| Grep, first page of 50 | 4 | 6.46 | 1.74 | **3.71x** | 3.16 – 4.01 |
| Grep, no match (reads every file) | 1 | 452 | 472 | **0.96x** | 0.93 – 0.99 |
| Grep, no match (reads every file) | 4 | 149 | 147 | **1.01x** | 0.91 – 1.08 |
| Grep, all matches | 1 | 1007 | 987 | **1.02x** | 1.01 – 1.03 |
| Grep, all matches | 4 | 329 | 298 | **1.10x** | 1.08 – 1.12 |
| Whole process: index and one file search | 1 | 423 | 266 | **1.59x** | 1.56 – 1.70 |
| Whole process: index and one file search | 4 | 244 | 84.5 | **2.89x** | 2.59 – 3.09 |
| Whole process: index and one grep of every file | 1 | 944 | 760 | **1.24x** | 1.25 – 1.26 |
| Whole process: index and one grep of every file | 4 | 446 | 230 | **1.94x** | 1.79 – 2.05 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 69.2 MB, bfff 14.0 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 8.99 | 1.66 | 5.42x |
| Fuzzy file search | `controller` | 1 | 5.41 | 2.36 | 2.29x |
| Fuzzy file search | `drivers/net` | 1 | 14.9 | 7.04 | 2.12x |
| Fuzzy file search | `drivers ethernet` | 1 | 13.4 | 3.88 | 3.46x |
| Fuzzy file search | `contrller` | 1 | 7.05 | 2.88 | 2.45x |
| Fuzzy file search | `Makefile` | 1 | 3.28 | 2.12 | 1.55x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 1 | 25.6 | 3.13 | 8.19x |
| Fuzzy file search | `mo` | 4 | 2.86 | 0.90 | 3.17x |
| Fuzzy file search | `controller` | 4 | 1.89 | 0.99 | 1.92x |
| Fuzzy file search | `drivers/net` | 4 | 4.26 | 2.64 | 1.62x |
| Fuzzy file search | `drivers ethernet` | 4 | 3.98 | 1.67 | 2.38x |
| Fuzzy file search | `contrller` | 4 | 2.23 | 1.30 | 1.72x |
| Fuzzy file search | `Makefile` | 4 | 1.25 | 0.92 | 1.36x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 4 | 7.56 | 1.24 | 6.08x |
| File search without fuzzy text | ` ` | 1 | 0.27 | 0.061 | 4.43x |
| File search without fuzzy text | `*.c` | 1 | 2.78 | 0.64 | 4.33x |
| File search without fuzzy text | `drivers/ !test` | 1 | 6.81 | 1.32 | 5.15x |
| File search without fuzzy text | ` ` | 4 | 0.15 | 0.081 | 1.81x |
| File search without fuzzy text | `*.c` | 4 | 1.84 | 0.66 | 2.80x |
| File search without fuzzy text | `drivers/ !test` | 4 | 2.89 | 1.40 | 2.07x |
| Grep, first page of 50 | `Controller` | 1 | 3.54 | 1.32 | 2.69x |
| Grep, first page of 50 | `controller` | 1 | 0.79 | 0.023 | 34.80x |
| Grep, first page of 50 | `struct` | 1 | 0.72 | 0.011 | 65.08x |
| Grep, first page of 50 | `import ` | 1 | 4.00 | 1.02 | 3.92x |
| Grep, first page of 50 | `TODO` | 1 | 3.79 | 0.94 | 4.01x |
| Grep, first page of 50 | `Controller` | 4 | 1.71 | 0.64 | 2.66x |
| Grep, first page of 50 | `controller` | 4 | 0.78 | 0.024 | 33.08x |
| Grep, first page of 50 | `struct` | 4 | 0.80 | 0.012 | 68.75x |
| Grep, first page of 50 | `import ` | 4 | 1.67 | 0.56 | 2.97x |
| Grep, first page of 50 | `TODO` | 4 | 1.51 | 0.50 | 3.00x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 452 | 472 | 0.96x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 149 | 147 | 1.01x |
| Grep, all matches | `Controller` | 1 | 458 | 478 | 0.96x |
| Grep, all matches | `controller` | 1 | 549 | 508 | 1.08x |
| Grep, all matches | `Controller` | 4 | 148 | 143 | 1.04x |
| Grep, all matches | `controller` | 4 | 181 | 155 | 1.17x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 1419, bfff 408 (**3.48x**). Peak memory: fff 307 MB, bfff 104 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 9.05 | 0.085 | 106.75x |
| `netif_carrier_off` | 8.23 | 0.60 | 13.64x |
| `netfi_carrier_off` | 52.0 | 0.40 | 130.47x |
| `TODO` | 1.25 | 0.037 | 34.06x |
| `Controller` | 1.68 | 0.42 | 4.04x |

A whole `bfff grep` command for a word that is nowhere: 225 without an index, 81.7 with one that an earlier command saved (`--indexed`, 73.2 MB; the command that saved it took 428).

Binary size, stripped: bfff 1.11 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.05x, 1.06x, 1.08x, 0.97x, 1.04x, 1.00x, 0.85x.
