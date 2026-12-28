## vscode

Index build (median of 7, warm page cache): fff 49.44 ms, bfff 49.65 ms

### fuzzy, 1 thread, no current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 21110 | 0.10 | 0.03 | 0.30x |
| short | `mo` | 21110 | 2.29 | 1.72 | 0.75x |
| filename | `controller` | 13035 | 5.44 | 5.28 | 0.97x |
| path | `src/vs/workbench` | 13729 | 10.21 | 9.15 | 0.90x |
| multipart | `workbench editor` | 7703 | 4.72 | 4.46 | 0.95x |
| extension | `*.ts` | 15711 | 1.00 | 0.18 | 0.18x |
| typo | `contrller` | 14782 | 5.48 | 5.25 | 0.96x |
| mixed case | `EditorService` | 3155 | 4.09 | 3.93 | 0.96x |
| long path | `src/vs/workbench/contrib/chat` | 7273 | 15.20 | 15.51 | 1.02x |
| **total** | | | **48.53** | **45.51** | **0.94x** |

### fuzzy, 1 thread, with current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 21110 | 0.11 | 0.03 | 0.29x |
| short | `mo` | 21110 | 2.49 | 1.72 | 0.69x |
| filename | `controller` | 13035 | 5.57 | 5.28 | 0.95x |
| path | `src/vs/workbench` | 13729 | 10.26 | 9.18 | 0.90x |
| multipart | `workbench editor` | 7703 | 4.78 | 4.46 | 0.93x |
| extension | `*.ts` | 15711 | 1.00 | 0.18 | 0.18x |
| typo | `contrller` | 14782 | 5.60 | 5.24 | 0.94x |
| mixed case | `EditorService` | 3155 | 4.13 | 3.91 | 0.95x |
| long path | `src/vs/workbench/contrib/chat` | 7273 | 15.21 | 15.53 | 1.02x |
| **total** | | | **49.13** | **45.54** | **0.93x** |

### grep, 1 thread, first page (limit 50)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 51 | 0.33 | 0.14 | 0.44x |
| case-insensitive | `controller` | 80 | 0.36 | 0.17 | 0.46x |
| no match | `FFF_BENCH_absent_f891c75d` | 0 | 59.90 | 64.53 | 1.08x |
| **total** | | | **60.59** | **64.84** | **1.07x** |

### grep, 1 thread, all matches (no page limit)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 6823 | 68.43 | 70.96 | 1.04x |
| case-insensitive | `controller` | 11891 | 81.98 | 82.18 | 1.00x |
| **total** | | | **150.41** | **153.14** | **1.02x** |

### fuzzy, 2 threads, no current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 21110 | 0.10 | 0.03 | 0.30x |
| short | `mo` | 21110 | 1.28 | 0.96 | 0.75x |
| filename | `controller` | 13035 | 3.04 | 2.93 | 0.96x |
| path | `src/vs/workbench` | 13729 | 5.37 | 4.82 | 0.90x |
| multipart | `workbench editor` | 7703 | 2.86 | 2.52 | 0.88x |
| extension | `*.ts` | 15711 | 0.74 | 0.18 | 0.24x |
| typo | `contrller` | 14782 | 2.94 | 2.79 | 0.95x |
| mixed case | `EditorService` | 3155 | 2.24 | 2.11 | 0.94x |
| long path | `src/vs/workbench/contrib/chat` | 7273 | 7.85 | 7.99 | 1.02x |
| **total** | | | **26.43** | **24.33** | **0.92x** |

### fuzzy, 2 threads, with current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 21110 | 0.11 | 0.03 | 0.29x |
| short | `mo` | 21110 | 1.38 | 0.96 | 0.70x |
| filename | `controller` | 13035 | 3.11 | 2.93 | 0.94x |
| path | `src/vs/workbench` | 13729 | 5.40 | 4.81 | 0.89x |
| multipart | `workbench editor` | 7703 | 2.92 | 2.53 | 0.87x |
| extension | `*.ts` | 15711 | 0.74 | 0.18 | 0.24x |
| typo | `contrller` | 14782 | 3.01 | 2.81 | 0.93x |
| mixed case | `EditorService` | 3155 | 2.28 | 2.08 | 0.91x |
| long path | `src/vs/workbench/contrib/chat` | 7273 | 7.90 | 8.00 | 1.01x |
| **total** | | | **26.85** | **24.33** | **0.91x** |

### grep, 2 threads, first page (limit 50)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 51 | 0.45 | 0.27 | 0.62x |
| case-insensitive | `controller` | 80 | 0.33 | 0.18 | 0.53x |
| no match | `FFF_BENCH_absent_f891c75d` | 0 | 35.42 | 39.10 | 1.10x |
| **total** | | | **36.20** | **39.55** | **1.09x** |

### grep, 2 threads, all matches (no page limit)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 6823 | 38.54 | 41.05 | 1.07x |
| case-insensitive | `controller` | 11891 | 45.02 | 47.87 | 1.06x |
| **total** | | | **83.56** | **88.91** | **1.06x** |

## linux

Index build (median of 7, warm page cache): fff 160.76 ms, bfff 123.42 ms

### fuzzy, 1 thread, no current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 97787 | 0.23 | 0.13 | 0.58x |
| short | `mo` | 97787 | 8.29 | 6.36 | 0.77x |
| filename | `controller` | 5947 | 5.65 | 5.30 | 0.94x |
| path | `drivers/net` | 40912 | 13.36 | 12.94 | 0.97x |
| multipart | `drivers ethernet` | 20110 | 11.93 | 11.02 | 0.92x |
| extension | `*.c` | 38164 | 3.33 | 0.83 | 0.25x |
| typo | `contrller` | 13011 | 7.04 | 6.52 | 0.93x |
| mixed case | `Makefile` | 4735 | 3.47 | 3.02 | 0.87x |
| long path | `drivers/net/ethernet/intel` | 4737 | 27.63 | 24.74 | 0.90x |
| **total** | | | **80.94** | **70.85** | **0.88x** |

### fuzzy, 1 thread, with current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 97787 | 0.23 | 0.13 | 0.57x |
| short | `mo` | 97787 | 8.74 | 6.37 | 0.73x |
| filename | `controller` | 5947 | 5.76 | 5.34 | 0.93x |
| path | `drivers/net` | 40912 | 13.59 | 12.98 | 0.96x |
| multipart | `drivers ethernet` | 20110 | 12.22 | 11.30 | 0.92x |
| extension | `*.c` | 38164 | 3.37 | 0.82 | 0.24x |
| typo | `contrller` | 13011 | 7.25 | 6.52 | 0.90x |
| mixed case | `Makefile` | 4735 | 3.61 | 3.02 | 0.84x |
| long path | `drivers/net/ethernet/intel` | 4737 | 27.99 | 25.05 | 0.90x |
| **total** | | | **82.77** | **71.55** | **0.86x** |

### grep, 1 thread, first page (limit 50)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 50 | 3.13 | 2.20 | 0.70x |
| case-insensitive | `controller` | 50 | 2.01 | 1.19 | 0.59x |
| no match | `FFF_BENCH_absent_f891c75d` | 0 | 374.36 | 395.27 | 1.06x |
| **total** | | | **379.51** | **398.67** | **1.05x** |

### grep, 1 thread, all matches (no page limit)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 8559 | 385.07 | 410.46 | 1.07x |
| case-insensitive | `controller` | 90308 | 486.89 | 477.88 | 0.98x |
| **total** | | | **871.96** | **888.34** | **1.02x** |

### fuzzy, 2 threads, no current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 97787 | 0.16 | 0.13 | 0.81x |
| short | `mo` | 97787 | 4.47 | 3.45 | 0.77x |
| filename | `controller` | 5947 | 3.21 | 2.94 | 0.92x |
| path | `drivers/net` | 40912 | 6.90 | 6.71 | 0.97x |
| multipart | `drivers ethernet` | 20110 | 6.38 | 5.97 | 0.94x |
| extension | `*.c` | 38164 | 3.04 | 0.82 | 0.27x |
| typo | `contrller` | 13011 | 3.84 | 3.50 | 0.91x |
| mixed case | `Makefile` | 4735 | 2.06 | 1.64 | 0.80x |
| long path | `drivers/net/ethernet/intel` | 4737 | 14.42 | 12.83 | 0.89x |
| **total** | | | **44.48** | **38.00** | **0.85x** |

### fuzzy, 2 threads, with current file

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| empty | `` | 97787 | 0.17 | 0.13 | 0.78x |
| short | `mo` | 97787 | 4.66 | 3.47 | 0.75x |
| filename | `controller` | 5947 | 3.25 | 2.93 | 0.90x |
| path | `drivers/net` | 40912 | 7.03 | 6.68 | 0.95x |
| multipart | `drivers ethernet` | 20110 | 6.51 | 5.96 | 0.92x |
| extension | `*.c` | 38164 | 3.04 | 0.82 | 0.27x |
| typo | `contrller` | 13011 | 3.91 | 3.49 | 0.89x |
| mixed case | `Makefile` | 4735 | 2.13 | 1.66 | 0.78x |
| long path | `drivers/net/ethernet/intel` | 4737 | 14.46 | 12.83 | 0.89x |
| **total** | | | **45.16** | **37.99** | **0.84x** |

### grep, 2 threads, first page (limit 50)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 50 | 2.48 | 1.94 | 0.78x |
| case-insensitive | `controller` | 50 | 1.72 | 1.11 | 0.65x |
| no match | `FFF_BENCH_absent_f891c75d` | 0 | 235.42 | 233.32 | 0.99x |
| **total** | | | **239.62** | **236.37** | **0.99x** |

### grep, 2 threads, all matches (no page limit)

| case | query | results | fff (Rust) ms | bfff (Blood) ms | Blood / Rust |
|---|---|---:|---:|---:|---:|
| case-sensitive | `Controller` | 8559 | 229.97 | 237.54 | 1.03x |
| case-insensitive | `controller` | 90308 | 297.13 | 276.16 | 0.93x |
| **total** | | | **527.10** | **513.70** | **0.97x** |

