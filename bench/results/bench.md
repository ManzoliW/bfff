## vscode

Index build (median of 7, warm page cache): fff 61.99 ms, bfff 45.93 ms

### fuzzy, 1 thread, no current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 21110 | 0.09 | 0.03 | 0.33x |
| short | `mo` | 21110 | 2.26 | 1.72 | 0.76x |
| filename | `controller` | 13035 | 5.45 | 5.28 | 0.97x |
| path | `src/vs/workbench` | 13729 | 10.18 | 9.16 | 0.90x |
| multipart | `workbench editor` | 7703 | 4.72 | 4.46 | 0.94x |
| extension | `*.ts` | 15711 | 1.30 | 0.17 | 0.13x |
| typo | `contrller` | 14782 | 5.48 | 5.24 | 0.96x |
| mixed case | `EditorService` | 3155 | 4.21 | 3.91 | 0.93x |
| long path | `src/vs/workbench/contrib/chat` | 7273 | 15.13 | 15.52 | 1.03x |
| **total** | | | **48.82** | **45.49** | **0.93x** |

### fuzzy, 1 thread, with current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 21110 | 0.09 | 0.03 | 0.33x |
| short | `mo` | 21110 | 2.43 | 1.71 | 0.70x |
| filename | `controller` | 13035 | 5.55 | 5.27 | 0.95x |
| path | `src/vs/workbench` | 13729 | 10.25 | 9.00 | 0.88x |
| multipart | `workbench editor` | 7703 | 4.80 | 4.43 | 0.92x |
| extension | `*.ts` | 15711 | 1.29 | 0.17 | 0.14x |
| typo | `contrller` | 14782 | 5.60 | 5.22 | 0.93x |
| mixed case | `EditorService` | 3155 | 4.23 | 3.90 | 0.92x |
| long path | `src/vs/workbench/contrib/chat` | 7273 | 15.01 | 15.47 | 1.03x |
| **total** | | | **49.27** | **45.21** | **0.92x** |

### grep, 1 thread, first page (limit 50)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 51 | 0.31 | 0.14 | 0.45x |
| case-insensitive | `controller` | 80 | 0.36 | 0.17 | 0.46x |
| no match | `FFF_BENCH_absent_f891c75d` | 0 | 58.18 | 61.83 | 1.06x |
| **total** | | | **58.85** | **62.14** | **1.06x** |

### grep, 1 thread, all matches (no page limit)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 6823 | 65.13 | 67.06 | 1.03x |
| case-insensitive | `controller` | 11891 | 77.44 | 77.60 | 1.00x |
| **total** | | | **142.58** | **144.65** | **1.01x** |

### fuzzy, 2 threads, no current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 21110 | 0.10 | 0.03 | 0.33x |
| short | `mo` | 21110 | 1.27 | 0.96 | 0.76x |
| filename | `controller` | 13035 | 3.07 | 2.90 | 0.95x |
| path | `src/vs/workbench` | 13729 | 5.38 | 4.80 | 0.89x |
| multipart | `workbench editor` | 7703 | 2.88 | 2.51 | 0.87x |
| extension | `*.ts` | 15711 | 0.95 | 0.18 | 0.18x |
| typo | `contrller` | 14782 | 2.96 | 2.79 | 0.94x |
| mixed case | `EditorService` | 3155 | 2.31 | 2.07 | 0.90x |
| long path | `src/vs/workbench/contrib/chat` | 7273 | 7.83 | 8.00 | 1.02x |
| **total** | | | **26.73** | **24.24** | **0.91x** |

### fuzzy, 2 threads, with current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 21110 | 0.10 | 0.03 | 0.32x |
| short | `mo` | 21110 | 1.39 | 0.96 | 0.69x |
| filename | `controller` | 13035 | 3.15 | 2.90 | 0.92x |
| path | `src/vs/workbench` | 13729 | 5.44 | 4.79 | 0.88x |
| multipart | `workbench editor` | 7703 | 2.95 | 2.51 | 0.85x |
| extension | `*.ts` | 15711 | 0.96 | 0.17 | 0.18x |
| typo | `contrller` | 14782 | 3.00 | 2.79 | 0.93x |
| mixed case | `EditorService` | 3155 | 2.37 | 2.07 | 0.88x |
| long path | `src/vs/workbench/contrib/chat` | 7273 | 7.88 | 7.98 | 1.01x |
| **total** | | | **27.23** | **24.20** | **0.89x** |

### grep, 2 threads, first page (limit 50)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 51 | 0.44 | 0.28 | 0.64x |
| case-insensitive | `controller` | 80 | 0.32 | 0.17 | 0.53x |
| no match | `FFF_BENCH_absent_f891c75d` | 0 | 33.64 | 37.38 | 1.11x |
| **total** | | | **34.40** | **37.83** | **1.10x** |

### grep, 2 threads, all matches (no page limit)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 6823 | 36.51 | 38.17 | 1.05x |
| case-insensitive | `controller` | 11891 | 42.98 | 44.88 | 1.04x |
| **total** | | | **79.49** | **83.05** | **1.04x** |

## linux

Index build (median of 7, warm page cache): fff 218.60 ms, bfff 122.58 ms

### fuzzy, 1 thread, no current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 97787 | 0.25 | 0.13 | 0.54x |
| short | `mo` | 97787 | 8.29 | 6.38 | 0.77x |
| filename | `controller` | 5947 | 5.83 | 5.31 | 0.91x |
| path | `drivers/net` | 40912 | 13.35 | 12.98 | 0.97x |
| multipart | `drivers ethernet` | 20110 | 12.09 | 11.27 | 0.93x |
| extension | `*.c` | 38164 | 3.75 | 0.83 | 0.22x |
| typo | `contrller` | 13011 | 7.15 | 6.54 | 0.92x |
| mixed case | `Makefile` | 4735 | 3.59 | 3.02 | 0.84x |
| long path | `drivers/net/ethernet/intel` | 4737 | 27.75 | 24.94 | 0.90x |
| **total** | | | **82.03** | **71.41** | **0.87x** |

### fuzzy, 1 thread, with current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 97787 | 0.23 | 0.13 | 0.57x |
| short | `mo` | 97787 | 8.68 | 6.37 | 0.73x |
| filename | `controller` | 5947 | 5.83 | 5.34 | 0.92x |
| path | `drivers/net` | 40912 | 13.46 | 12.94 | 0.96x |
| multipart | `drivers ethernet` | 20110 | 12.04 | 11.25 | 0.93x |
| extension | `*.c` | 38164 | 3.72 | 0.83 | 0.22x |
| typo | `contrller` | 13011 | 7.17 | 6.53 | 0.91x |
| mixed case | `Makefile` | 4735 | 3.66 | 3.02 | 0.82x |
| long path | `drivers/net/ethernet/intel` | 4737 | 27.92 | 24.95 | 0.89x |
| **total** | | | **82.71** | **71.36** | **0.86x** |

### grep, 1 thread, first page (limit 50)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 50 | 2.91 | 2.21 | 0.76x |
| case-insensitive | `controller` | 50 | 1.98 | 1.21 | 0.61x |
| no match | `FFF_BENCH_absent_f891c75d` | 0 | 360.67 | 381.26 | 1.06x |
| **total** | | | **365.56** | **384.67** | **1.05x** |

### grep, 1 thread, all matches (no page limit)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 8559 | 364.30 | 386.50 | 1.06x |
| case-insensitive | `controller` | 90308 | 466.61 | 453.00 | 0.97x |
| **total** | | | **830.91** | **839.50** | **1.01x** |

### fuzzy, 2 threads, no current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 97787 | 0.18 | 0.13 | 0.73x |
| short | `mo` | 97787 | 4.39 | 3.43 | 0.78x |
| filename | `controller` | 5947 | 3.26 | 2.95 | 0.91x |
| path | `drivers/net` | 40912 | 6.89 | 6.66 | 0.97x |
| multipart | `drivers ethernet` | 20110 | 6.36 | 5.92 | 0.93x |
| extension | `*.c` | 38164 | 2.91 | 0.82 | 0.28x |
| typo | `contrller` | 13011 | 3.88 | 3.50 | 0.90x |
| mixed case | `Makefile` | 4735 | 2.10 | 1.64 | 0.78x |
| long path | `drivers/net/ethernet/intel` | 4737 | 14.38 | 12.80 | 0.89x |
| **total** | | | **44.34** | **37.87** | **0.85x** |

### fuzzy, 2 threads, with current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 97787 | 0.17 | 0.13 | 0.80x |
| short | `mo` | 97787 | 4.55 | 3.45 | 0.76x |
| filename | `controller` | 5947 | 3.30 | 2.93 | 0.89x |
| path | `drivers/net` | 40912 | 6.93 | 6.68 | 0.96x |
| multipart | `drivers ethernet` | 20110 | 6.47 | 5.94 | 0.92x |
| extension | `*.c` | 38164 | 3.10 | 0.83 | 0.27x |
| typo | `contrller` | 13011 | 3.96 | 3.50 | 0.88x |
| mixed case | `Makefile` | 4735 | 2.19 | 1.65 | 0.76x |
| long path | `drivers/net/ethernet/intel` | 4737 | 14.40 | 12.81 | 0.89x |
| **total** | | | **45.07** | **37.92** | **0.84x** |

### grep, 2 threads, first page (limit 50)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 50 | 2.27 | 1.88 | 0.83x |
| case-insensitive | `controller` | 50 | 1.68 | 1.10 | 0.65x |
| no match | `FFF_BENCH_absent_f891c75d` | 0 | 230.90 | 229.35 | 0.99x |
| **total** | | | **234.85** | **232.33** | **0.99x** |

### grep, 2 threads, all matches (no page limit)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 8559 | 245.09 | 242.74 | 0.99x |
| case-insensitive | `controller` | 90308 | 322.67 | 277.97 | 0.86x |
| **total** | | | **567.76** | **520.71** | **0.92x** |

