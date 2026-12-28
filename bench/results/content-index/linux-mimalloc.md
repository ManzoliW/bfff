Intel(R) Xeon(R) 6975P-C, 4 CPUs, Linux 7.0.0-1018-aws, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with mimalloc. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## linux

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 269 | 192 | **1.40x** | 1.40 – 1.42 |
| Index build | 2 | 160 | 111 | **1.45x** | 1.45 – 1.50 |
| Index build | 4 | 161 | 79.4 | **2.03x** | 2.01 – 2.06 |
| Index build, fff told to use every core | 2 | 160 | 111 | **1.44x** | 1.42 – 1.52 |
| Index build, fff told to use every core | 4 | 127 | 80.7 | **1.57x** | 1.56 – 1.63 |
| Fuzzy file search | 1 | 75.3 | 31.8 | **2.37x** | 2.29 – 2.41 |
| Fuzzy file search | 2 | 39.9 | 17.6 | **2.27x** | 2.26 – 2.28 |
| Fuzzy file search | 4 | 28.2 | 16.2 | **1.74x** | 1.74 – 1.75 |
| File search without fuzzy text | 1 | 10.8 | 2.26 | **4.79x** | 4.78 – 4.81 |
| File search without fuzzy text | 2 | 7.13 | 2.25 | **3.17x** | 3.15 – 3.19 |
| File search without fuzzy text | 4 | 6.03 | 2.26 | **2.67x** | 2.66 – 2.68 |
| Grep, first page of 50 | 1 | 8.84 | 2.94 | **3.01x** | 3.00 – 3.01 |
| Grep, first page of 50 | 2 | 6.97 | 2.33 | **2.98x** | 2.97 – 3.01 |
| Grep, first page of 50 | 4 | 6.30 | 1.86 | **3.39x** | 3.36 – 3.41 |
| Grep, no match (reads every file) | 1 | 364 | 370 | **0.98x** | 0.98 – 0.99 |
| Grep, no match (reads every file) | 2 | 224 | 217 | **1.03x** | 1.03 – 1.04 |
| Grep, no match (reads every file) | 4 | 165 | 151 | **1.09x** | 1.09 – 1.10 |
| Grep, all matches | 1 | 827 | 799 | **1.03x** | 1.03 – 1.04 |
| Grep, all matches | 2 | 506 | 470 | **1.08x** | 1.07 – 1.08 |
| Grep, all matches | 4 | 376 | 327 | **1.15x** | 1.14 – 1.16 |
| Whole process: index and one file search | 1 | 284 | 202 | **1.41x** | 1.40 – 1.42 |
| Whole process: index and one file search | 2 | 172 | 118 | **1.46x** | 1.40 – 1.52 |
| Whole process: index and one file search | 4 | 171 | 86.1 | **1.99x** | 1.95 – 2.02 |
| Whole process: index and one grep of every file | 1 | 685 | 590 | **1.16x** | 1.15 – 1.17 |
| Whole process: index and one grep of every file | 2 | 424 | 344 | **1.23x** | 1.22 – 1.24 |
| Whole process: index and one grep of every file | 4 | 365 | 248 | **1.47x** | 1.46 – 1.50 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 71.2 MB, bfff 14.9 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 8.06 | 3.39 | 2.38x |
| Fuzzy file search | `controller` | 1 | 5.57 | 3.21 | 1.74x |
| Fuzzy file search | `drivers/net` | 1 | 13.0 | 8.67 | 1.50x |
| Fuzzy file search | `drivers ethernet` | 1 | 11.6 | 5.07 | 2.29x |
| Fuzzy file search | `contrller` | 1 | 6.91 | 3.83 | 1.80x |
| Fuzzy file search | `Makefile` | 1 | 3.41 | 3.16 | 1.08x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 1 | 26.8 | 4.49 | 5.96x |
| Fuzzy file search | `mo` | 2 | 4.38 | 2.20 | 1.99x |
| Fuzzy file search | `controller` | 2 | 3.10 | 1.78 | 1.75x |
| Fuzzy file search | `drivers/net` | 2 | 6.77 | 4.53 | 1.49x |
| Fuzzy file search | `drivers ethernet` | 2 | 6.23 | 2.73 | 2.28x |
| Fuzzy file search | `contrller` | 2 | 3.73 | 2.29 | 1.63x |
| Fuzzy file search | `Makefile` | 2 | 2.02 | 1.72 | 1.17x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 2 | 13.7 | 2.35 | 5.83x |
| Fuzzy file search | `mo` | 4 | 3.30 | 1.83 | 1.81x |
| Fuzzy file search | `controller` | 4 | 2.38 | 1.69 | 1.41x |
| Fuzzy file search | `drivers/net` | 4 | 4.53 | 4.10 | 1.10x |
| Fuzzy file search | `drivers ethernet` | 4 | 4.32 | 2.49 | 1.74x |
| Fuzzy file search | `contrller` | 4 | 2.68 | 2.11 | 1.27x |
| Fuzzy file search | `Makefile` | 4 | 1.58 | 1.70 | 0.93x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 4 | 9.39 | 2.26 | 4.15x |
| File search without fuzzy text | ` ` | 1 | 0.31 | 0.062 | 5.08x |
| File search without fuzzy text | `*.c` | 1 | 3.09 | 0.81 | 3.83x |
| File search without fuzzy text | `drivers/ !test` | 1 | 7.41 | 1.39 | 5.34x |
| File search without fuzzy text | ` ` | 2 | 0.20 | 0.062 | 3.31x |
| File search without fuzzy text | `*.c` | 2 | 2.39 | 0.80 | 2.98x |
| File search without fuzzy text | `drivers/ !test` | 2 | 4.53 | 1.39 | 3.27x |
| File search without fuzzy text | ` ` | 4 | 0.18 | 0.061 | 2.88x |
| File search without fuzzy text | `*.c` | 4 | 2.14 | 0.81 | 2.66x |
| File search without fuzzy text | `drivers/ !test` | 4 | 3.71 | 1.39 | 2.66x |
| Grep, first page of 50 | `Controller` | 1 | 2.25 | 1.10 | 2.04x |
| Grep, first page of 50 | `controller` | 1 | 0.86 | 0.020 | 44.02x |
| Grep, first page of 50 | `struct` | 1 | 0.86 | 0.010 | 85.34x |
| Grep, first page of 50 | `import ` | 1 | 2.57 | 0.94 | 2.74x |
| Grep, first page of 50 | `TODO` | 1 | 2.30 | 0.87 | 2.64x |
| Grep, first page of 50 | `Controller` | 2 | 1.71 | 0.82 | 2.08x |
| Grep, first page of 50 | `controller` | 2 | 0.82 | 0.020 | 41.88x |
| Grep, first page of 50 | `struct` | 2 | 0.84 | 0.010 | 79.87x |
| Grep, first page of 50 | `import ` | 2 | 1.86 | 0.77 | 2.43x |
| Grep, first page of 50 | `TODO` | 2 | 1.73 | 0.71 | 2.42x |
| Grep, first page of 50 | `Controller` | 4 | 1.52 | 0.64 | 2.36x |
| Grep, first page of 50 | `controller` | 4 | 0.86 | 0.020 | 43.95x |
| Grep, first page of 50 | `struct` | 4 | 0.86 | 0.010 | 81.93x |
| Grep, first page of 50 | `import ` | 4 | 1.59 | 0.62 | 2.57x |
| Grep, first page of 50 | `TODO` | 4 | 1.48 | 0.57 | 2.61x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 364 | 370 | 0.98x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 224 | 217 | 1.03x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 165 | 151 | 1.09x |
| Grep, all matches | `Controller` | 1 | 370 | 375 | 0.99x |
| Grep, all matches | `controller` | 1 | 457 | 424 | 1.08x |
| Grep, all matches | `Controller` | 2 | 227 | 220 | 1.03x |
| Grep, all matches | `controller` | 2 | 280 | 250 | 1.12x |
| Grep, all matches | `Controller` | 4 | 166 | 151 | 1.10x |
| Grep, all matches | `controller` | 4 | 210 | 177 | 1.19x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 1430, bfff 641 (**2.23x**). Peak memory: fff 312 MB, bfff 103 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 14.1 | 0.11 | 125.97x |
| `netif_carrier_off` | 9.07 | 0.89 | 10.14x |
| `netfi_carrier_off` | 69.4 | 0.70 | 99.05x |
| `TODO` | 1.41 | 0.038 | 37.12x |
| `Controller` | 1.84 | 0.53 | 3.48x |

A whole `bfff grep` command for a word that is nowhere: 251 without an index, 95.1 with one that an earlier command saved (`--indexed`, 72.6 MB; the command that saved it took 693).

Binary size, stripped: bfff 1.10 MB; the reference harness 11.4 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 1.00x, 0.99x, 1.00x, 1.00x, 1.00x, 1.00x.
