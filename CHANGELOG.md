# Changelog

## 0.3.1 - 2026-12-28

Fixed: **0.2.0 and 0.3.0 could give wrong fuzzy search results when built with Clang 18**, which is the default on Ubuntu 24.04. Some files were missing, others appeared more than once, and with two or more threads the order changed on every run. If you built one of these versions with Clang 18, build again with 0.3.1.

- The cause is a bug in Clang 18: it turns the sum that finds the next slot of a queue into an invalid instruction. Clang 16, 17, 19, 20 and 21 build the old versions correctly. bfff now stores the slot itself, so the sum is gone. Search is as fast as before.
- Building the file list was not affected, and grep found the same lines as ripgrep in the searches that were compared.
- CI missed it because the unit tests only ran on the unoptimized build, and because GitHub's own build happened to come out right. The tests now also run on the optimized build, where they fail for 0.3.0 built with an affected Clang.

Checked with Clang 18: the complete output equals fff's on VS Code and Linux, and 9,000 random folders gave no difference.

New: `bench/rivals.py` compares bfff with ripgrep and fzf, and the README has the results, including where bfff loses.

## 0.3.0 - 2026-12-28

New: a content index, so that a grep reads only the files that can match. The output stays the same.

- `grep --indexed` saves the index in the user's cache folder, and later commands use it. Files that changed since are read as before.
- `grep --queries FILE --content-index` builds the index in memory for a batch of queries.
- `index DIR --content-index` prints the size of the index.

Without these options, grep is as fast as in 0.2.0, and memory is the same. The program grew from 1.03 to 1.11 MB.

Faster, measured on one laptop with VS Code's sources:

- Fuzzy search, about 1.1x: a file whose bound is too low is dropped before anything about it is read, and the scan of eight paths writes through one slice.
- Building the content index, about 1.25x to 1.3x: the groups of 32 runs are hashed at once.

Checks: the tests give the hot loops a budget of no allocations and no buffer copies, and `blood bench bfff_bench_tests.blood` times them. `bench/verify.sh` also compares grep with both kinds of content index to fff, `bench/fuzz_saved.py` changes files and damages indexes behind bfff's back, and `bench/bench.py` measures both programs with a content index.

## 0.2.0 - 2026-12-28

Faster:

- File search ranks only the files that can still reach the page. A bit-parallel scan of eight paths at a time gives each path an upper bound on its score, and most paths never reach Smith-Waterman.
- The index is built in parallel by workers that share folders.
- Grep tests three rare bytes of the pattern at once, reuses its buffers, and searches files in parallel without waiting between batches. A page that fills up after a few files no longer wakes the other threads.
- Folder and text filters (`src/`, `!test`) compare 32 positions at a time.

Fixed, all found by comparing with fff:

- Scores follow the SIMD layout that fff picks on the same CPU. 0.1.0 always used the AVX-512 layout, so on other CPUs some scores differed from fff's.
- The user's own ignore file (git's `core.excludesFile`) is obeyed inside repositories.
- `.rgignore` files are no longer obeyed; fff ignores them.
- A stray or broken `.git` no longer makes a folder count as a repository, and a `.git` that is a symbolic link counts as what it leads to.
- An uppercase letter of any alphabet makes a grep case-sensitive, not only A to Z.
- Git's ignore rules also apply in Jujutsu workspaces that have only a `.jj`.

More robust:

- `find` and `grep` print control characters in names and lines as `\xNN`.
- A huge sparse `.blp` file no longer exhausts memory.
- Files and folders that cannot be read are counted and reported, also when a file only turns out to be unreadable during a grep.
- `grep --limit 0` shows every matching line. It used to stop at 200 per file.
- Extreme `--limit` values work.
- Long repetitive grep patterns that almost match everywhere no longer take seconds.
- The package declares its capabilities, so the compiler refuses network and process access in its code.

Size: the program grew from 0.86 to 1.03 MB. It needs less memory: with 16 threads, a grep of all of VS Code peaks at 18 MB instead of 25, and a file search in Linux at 16 MB instead of 20.

Other: CI runs the complete comparison with fff and `bench/hostile.sh`, a set of folder trees, files and queries made to crash, hang or mislead bfff; `bench/fuzz_index.py` compares the index on random folder trees; and `bench/bench.py` alternates the programs and reports the spread.

## 0.1.0 - 2026-12-28

First release: fff's file index, fuzzy search and plain-text grep, ported from fff `a43001f` and neo_frizbee 0.13.3.
