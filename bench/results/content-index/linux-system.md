AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux 7.0.0-1020-azure, SIMD layout avx512. blood 0.0.25 (store vintage #e480e909), rustc 1.101.0 (4fe83d837 2026-12-22), fff with the system allocator. 10 rounds of 15 timed calls.

Times are milliseconds, summed over the queries of a workload. "Speed" is fff's time divided by bfff's; above 1x, bfff is faster. The last column holds the middle half of the rounds.

## linux

| | threads | fff | bfff | speed | middle half |
|---|---:|---:|---:|---:|---|
| Index build | 1 | 483 | 357 | **1.35x** | 1.35 – 1.36 |
| Index build | 2 | 327 | 257 | **1.27x** | 1.26 – 1.32 |
| Index build | 4 | 262 | 144 | **1.82x** | 1.76 – 1.88 |
| Index build, fff told to use every core | 2 | 335 | 254 | **1.31x** | 1.29 – 1.34 |
| Index build, fff told to use every core | 4 | 189 | 143 | **1.33x** | 1.28 – 1.36 |
| Fuzzy file search | 1 | 90.1 | 29.6 | **3.05x** | 2.99 – 3.06 |
| Fuzzy file search | 2 | 59.4 | 26.9 | **2.21x** | 2.18 – 2.24 |
| Fuzzy file search | 4 | 31.8 | 14.5 | **2.20x** | 2.17 – 2.22 |
| File search without fuzzy text | 1 | 12.2 | 2.19 | **5.59x** | 4.97 – 5.70 |
| File search without fuzzy text | 2 | 9.81 | 2.19 | **4.49x** | 4.42 – 4.53 |
| File search without fuzzy text | 4 | 5.99 | 2.20 | **2.72x** | 2.68 – 2.77 |
| Grep, first page of 50 | 1 | 12.6 | 5.07 | **2.49x** | 2.39 – 2.55 |
| Grep, first page of 50 | 2 | 8.60 | 3.52 | **2.44x** | 2.41 – 2.47 |
| Grep, first page of 50 | 4 | 6.52 | 2.24 | **2.91x** | 2.86 – 2.95 |
| Grep, no match (reads every file) | 1 | 536 | 594 | **0.90x** | 0.90 – 0.91 |
| Grep, no match (reads every file) | 2 | 359 | 379 | **0.95x** | 0.93 – 0.95 |
| Grep, no match (reads every file) | 4 | 204 | 199 | **1.02x** | 1.01 – 1.03 |
| Grep, all matches | 1 | 1181 | 1210 | **0.98x** | 0.96 – 0.98 |
| Grep, all matches | 2 | 803 | 793 | **1.01x** | 1.01 – 1.02 |
| Grep, all matches | 4 | 456 | 423 | **1.08x** | 1.06 – 1.10 |
| Whole process: index and one file search | 1 | 515 | 369 | **1.39x** | 1.37 – 1.40 |
| Whole process: index and one file search | 2 | 357 | 270 | **1.32x** | 1.31 – 1.33 |
| Whole process: index and one file search | 4 | 284 | 154 | **1.85x** | 1.82 – 1.90 |
| Whole process: index and one grep of every file | 1 | 1146 | 1008 | **1.14x** | 1.12 – 1.14 |
| Whole process: index and one grep of every file | 2 | 794 | 685 | **1.16x** | 1.15 – 1.17 |
| Whole process: index and one grep of every file | 4 | 546 | 369 | **1.48x** | 1.44 – 1.49 |

Peak memory of a process that indexes and runs one file search (4 threads): fff 28.6 MB, bfff 14.8 MB.

### Every query

| workload | query | threads | fff | bfff | speed |
|---|---|---:|---:|---:|---:|
| Fuzzy file search | `mo` | 1 | 9.97 | 3.42 | 2.92x |
| Fuzzy file search | `controller` | 1 | 6.20 | 2.86 | 2.16x |
| Fuzzy file search | `drivers/net` | 1 | 17.5 | 8.31 | 2.10x |
| Fuzzy file search | `drivers ethernet` | 1 | 15.4 | 4.62 | 3.33x |
| Fuzzy file search | `contrller` | 1 | 8.14 | 3.54 | 2.30x |
| Fuzzy file search | `Makefile` | 1 | 3.69 | 2.96 | 1.24x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 1 | 29.2 | 3.83 | 7.63x |
| Fuzzy file search | `mo` | 2 | 7.03 | 3.26 | 2.16x |
| Fuzzy file search | `controller` | 2 | 4.21 | 2.72 | 1.55x |
| Fuzzy file search | `drivers/net` | 2 | 10.6 | 7.24 | 1.46x |
| Fuzzy file search | `drivers ethernet` | 2 | 9.53 | 4.00 | 2.38x |
| Fuzzy file search | `contrller` | 2 | 5.41 | 3.63 | 1.49x |
| Fuzzy file search | `Makefile` | 2 | 2.78 | 2.61 | 1.07x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 2 | 19.9 | 3.48 | 5.72x |
| Fuzzy file search | `mo` | 4 | 3.68 | 1.74 | 2.11x |
| Fuzzy file search | `controller` | 4 | 2.46 | 1.47 | 1.67x |
| Fuzzy file search | `drivers/net` | 4 | 5.51 | 3.83 | 1.44x |
| Fuzzy file search | `drivers ethernet` | 4 | 5.12 | 2.19 | 2.33x |
| Fuzzy file search | `contrller` | 4 | 2.95 | 1.91 | 1.54x |
| Fuzzy file search | `Makefile` | 4 | 1.63 | 1.45 | 1.13x |
| Fuzzy file search | `drivers/net/ethernet/intel` | 4 | 10.4 | 1.87 | 5.59x |
| File search without fuzzy text | ` ` | 1 | 0.27 | 0.068 | 4.03x |
| File search without fuzzy text | `*.c` | 1 | 3.94 | 0.74 | 5.31x |
| File search without fuzzy text | `drivers/ !test` | 1 | 8.02 | 1.38 | 5.81x |
| File search without fuzzy text | ` ` | 2 | 0.28 | 0.068 | 4.10x |
| File search without fuzzy text | `*.c` | 2 | 3.05 | 0.74 | 4.11x |
| File search without fuzzy text | `drivers/ !test` | 2 | 6.48 | 1.37 | 4.72x |
| File search without fuzzy text | ` ` | 4 | 0.14 | 0.064 | 2.24x |
| File search without fuzzy text | `*.c` | 4 | 2.11 | 0.75 | 2.83x |
| File search without fuzzy text | `drivers/ !test` | 4 | 3.74 | 1.39 | 2.69x |
| Grep, first page of 50 | `Controller` | 1 | 3.66 | 1.97 | 1.86x |
| Grep, first page of 50 | `controller` | 1 | 0.77 | 0.042 | 18.37x |
| Grep, first page of 50 | `struct` | 1 | 0.77 | 0.019 | 40.10x |
| Grep, first page of 50 | `import ` | 1 | 3.92 | 1.51 | 2.59x |
| Grep, first page of 50 | `TODO` | 1 | 3.51 | 1.52 | 2.31x |
| Grep, first page of 50 | `Controller` | 2 | 2.27 | 1.29 | 1.76x |
| Grep, first page of 50 | `controller` | 2 | 0.75 | 0.042 | 18.02x |
| Grep, first page of 50 | `struct` | 2 | 0.74 | 0.019 | 38.52x |
| Grep, first page of 50 | `import ` | 2 | 2.54 | 1.09 | 2.34x |
| Grep, first page of 50 | `TODO` | 2 | 2.30 | 1.08 | 2.13x |
| Grep, first page of 50 | `Controller` | 4 | 1.60 | 0.82 | 1.96x |
| Grep, first page of 50 | `controller` | 4 | 0.78 | 0.043 | 18.19x |
| Grep, first page of 50 | `struct` | 4 | 0.78 | 0.020 | 39.95x |
| Grep, first page of 50 | `import ` | 4 | 1.74 | 0.69 | 2.51x |
| Grep, first page of 50 | `TODO` | 4 | 1.62 | 0.67 | 2.43x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 1 | 536 | 594 | 0.90x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 2 | 359 | 379 | 0.95x |
| Grep, no match (reads every file) | `FFF_BENCH_absent_f891c75d` | 4 | 204 | 199 | 1.02x |
| Grep, all matches | `Controller` | 1 | 548 | 590 | 0.93x |
| Grep, all matches | `controller` | 1 | 633 | 620 | 1.02x |
| Grep, all matches | `Controller` | 2 | 366 | 384 | 0.95x |
| Grep, all matches | `controller` | 2 | 437 | 409 | 1.07x |
| Grep, all matches | `Controller` | 4 | 208 | 203 | 1.02x |
| Grep, all matches | `controller` | 4 | 248 | 220 | 1.13x |

### Both with a content index

fff's Neovim plugin and MCP server index all file contents at startup; bfff does so with `--content-index`. Time until ready (4 threads): fff 1626, bfff 642 (**2.53x**). Peak memory: fff 226 MB, bfff 104 MB. First page of 50:

| query | fff | bfff | speed |
|---|---:|---:|---:|
| `FFF_BENCH_absent_f891c75d` | 15.8 | 0.10 | 154.34x |
| `netif_carrier_off` | 9.22 | 0.65 | 14.18x |
| `netfi_carrier_off` | 66.8 | 0.39 | 172.86x |
| `TODO` | 1.45 | 0.046 | 31.49x |
| `Controller` | 1.86 | 0.45 | 4.18x |

A whole `bfff grep` command for a word that is nowhere: 369 without an index, 162 with one that an earlier command saved (`--indexed`, 72.6 MB; the command that saved it took 1040).

Binary size, stripped: bfff 1.10 MB; the reference harness 11.2 MB, which includes libraries for features bfff does not have (libgit2, LMDB, the file watcher).

Noise: bfff against a copy of itself, same procedure: 1.00x, 1.00x, 1.00x, 1.01x, 1.00x, 0.99x, 1.01x, 1.00x, 1.00x, 1.00x, 1.01x, 1.00x.
