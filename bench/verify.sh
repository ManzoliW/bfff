#!/bin/bash
# Differential verification: the Blood port must print byte-identical output to the Rust
# reference harness (real fff-search) for the index, the matcher, fuzzy search and grep.
#
#   FFFREF=path/to/fffref BFFF=path/to/bfff bench/verify.sh CORPUS_DIR [CORPUS_DIR...]
#
# Each corpus must be a plain directory (no .git): git status/recency boosts are not ported.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
FFFREF=${FFFREF:-$HERE/fffref/target/release/fffref}
BFFF=${BFFF:-$HERE/../bfff-bin}
export FFFREF BFFF
WORK=${WORK:-$(mktemp -d)}
FUZZY_N=${FUZZY_N:-3000}; GREP_N=${GREP_N:-500}; NEEDLES=${NEEDLES:-300}
fail=0
check() { # name fileA fileB
  if cmp -s "$2" "$3"; then printf 'PASS  %-58s %s\n' "$1" "$4"; else printf 'FAIL  %-58s %s\n' "$1" "$4"; fail=1; fi
}
for dir in "$@"; do
  name=$(basename "$dir"); w=$WORK/$name; mkdir -p "$w"
  if [ -e "$dir/.git" ]; then echo "SKIP  $name: has .git (git boosts are not ported)"; continue; fi
  "$FFFREF" index "$dir" > "$w/r.idx" 2>/dev/null; "$BFFF" index "$dir" > "$w/b.idx" 2>/dev/null
  files=$(wc -l < "$w/r.idx")
  check "$name: index (paths, sizes, mtimes, binary flags, order)" "$w/r.idx" "$w/b.idx" "$files files"
  cut -f1 "$w/r.idx" > "$w/paths"
  python3 "$HERE/fuzz_frizbee.py" "$w/paths" "$NEEDLES" 7 > "$w/frizbee.log" 2>&1
  if grep -q "mismatches=0" "$w/frizbee.log"; then printf 'PASS  %-58s %s\n' "$name: matcher vs neo_frizbee (score, end col, exact)" "$NEEDLES needles x $files paths"; else printf 'FAIL  %-58s\n' "$name: matcher vs neo_frizbee"; tail -3 "$w/frizbee.log"; fail=1; fi
  python3 "$HERE/gen_queries.py" "$w/paths" "$FUZZY_N" 11 > "$w/q.txt"
  cur=$(sed -n "$((files / 3))p" "$w/paths")
  "$FFFREF" fuzzy "$dir" --queries "$w/q.txt" --threads 1 > "$w/r.fz"
  rows=$(grep -c '^R' "$w/r.fz"); nq=$(grep -c '^Q' "$w/r.fz")
  for t in 1 2; do
    "$BFFF" fuzzy "$dir" --queries "$w/q.txt" --threads $t > "$w/b.fz"
    check "$name: fuzzy search, $t thread(s)" "$w/r.fz" "$w/b.fz" "$nq queries, $rows result rows"
  done
  head -n $((FUZZY_N / 4)) "$w/q.txt" > "$w/qc.txt"; printf '%s\n' "$(basename "$cur")" "$cur" >> "$w/qc.txt"
  "$FFFREF" fuzzy "$dir" --queries "$w/qc.txt" --threads 2 --current "$cur" --limit 20 > "$w/r.fc"
  "$BFFF" fuzzy "$dir" --queries "$w/qc.txt" --threads 2 --current "$cur" --limit 20 > "$w/b.fc"
  check "$name: fuzzy search with a current file, limit 20" "$w/r.fc" "$w/b.fc" "$(grep -c '^Q' "$w/r.fc") queries, $(grep -c '^R' "$w/r.fc") rows"
  python3 "$HERE/gen_grep.py" "$dir" "$w/paths" "$GREP_N" 21 > "$w/g.txt"
  "$FFFREF" grep "$dir" --queries "$w/g.txt" > "$w/r.gr"
  for t in 1 2; do
    "$BFFF" grep "$dir" --queries "$w/g.txt" --threads $t > "$w/b.gr"
    check "$name: plain grep, page limit 50, $t thread(s)" "$w/r.gr" "$w/b.gr" "$(grep -c '^Q' "$w/r.gr") queries, $(grep -c '^M' "$w/r.gr") match rows"
  done
  head -n $((GREP_N / 4)) "$w/g.txt" > "$w/gs.txt"
  for lim in 1 1000; do
    "$FFFREF" grep "$dir" --queries "$w/gs.txt" --limit $lim > "$w/r.gl"; "$BFFF" grep "$dir" --queries "$w/gs.txt" --limit $lim --threads 2 > "$w/b.gl"
    check "$name: plain grep, page limit $lim" "$w/r.gl" "$w/b.gl" "$(grep -c '^Q' "$w/r.gl") queries, $(grep -c '^M' "$w/r.gl") match rows"
  done
  u=$(cat "$w"/b.fz "$w"/b.gr | grep -c '^U'); [ "$u" -gt 0 ] && { echo "NOTE  $name: $u queries reported unsupported by the port"; fail=1; }
done
[ $fail -eq 0 ] && echo "ALL IDENTICAL" || echo "DIFFERENCES FOUND"
exit $fail
