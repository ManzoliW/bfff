#!/bin/bash
# Pack a program for a release, with the licences of everything in it, and write its checksum.
#   .github/pack.sh PROGRAM BLOOD_DIR OUT_DIR
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
name=bfff-linux-x86_64
mkdir -p "$3/$name"
install -m 755 "$1" "$3/$name/bfff"
cp "$here"/LICENSE "$here"/LICENSE-fff "$here"/LICENSE-frizbee "$3/$name/"
# the program contains parts of Blood's standard library and its `walk` package
cp "$2/LICENSE" "$3/$name/LICENSE-blood"
cp "$2/THIRD-PARTY-NOTICES.md" "$2/UNICODE-LICENSE.txt" "$3/$name/"
tar -C "$3" --sort=name --owner=0 --group=0 --numeric-owner -czf "$3/$name.tar.gz" "$name"
rm -r "${3:?}/$name"
(cd "$3" && sha256sum "$name.tar.gz" | tee "$name.tar.gz.sha256")
