#!/bin/bash
# Install the pinned Blood release into DIR and check its hash.
#   .github/install-blood.sh DIR
set -euo pipefail
version=0.0.25
sha256=0c5e90877eda2a174500dbe02f37b35b0c5e771a7e60919b3eb42cb517fd7e84
mkdir -p "$1"
curl -fsSL --retry 3 -o "$1/blood.tar.gz" "https://github.com/anomalyco/blood/releases/download/v$version/blood-$version-linux-x86_64.tar.gz"
echo "$sha256  $1/blood.tar.gz" | sha256sum -c -
tar xzf "$1/blood.tar.gz" -C "$1"
rm "$1/blood.tar.gz"
"$1/blood" --version
