fff's released library (0.12.2-nightly.a43001f, zlob walker) against bfff, on the laptop (Core i5-13450HX, WSL2), 2026-12-29.
Milliseconds, medians. bfff: 4 threads on 4 cores.

`bench/released.py`, 13 rounds, bfff 0.5.1:

| | fff, 4 cores | fff, 4 threads |
|---|---|---|
| vscode: index | 32.8 → 14.9, **2.20x** | 20.9 → 14.9, **1.41x** |
| vscode: index of paths and contents | 305.8 → 101.0, **3.03x** | 201.1 → 101.0, **1.99x** |
| linux: index | 92.7 → 42.7, **2.17x** | 66.5 → 42.7, **1.56x** |

The script that `released.py` was made from, bfff 0.5.0, 15 rounds (vscode) and 11 (linux). Here also fff's default build, `bench/fffref`:

| | vscode | linux |
|---|---:|---:|
| fff released, 4 cores | 24.9 | 95.1 |
| fff released, 8 cores (4 threads) | 16.0 | 58.0 |
| fff default build, 4 cores | 47.3 | 165.1 |
| fff default build, 4 cores, told to use every core | 32.7 | 115.6 |
| bfff, 2 threads on 2 cores | 18.9 | 59.5 |
| bfff, 4 threads on 4 cores | 13.8 | 40.4 |
