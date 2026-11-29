#!/usr/bin/env bash
# Clean, isolated M3 build. --prepare-only is for editing the development tree.
set -euo pipefail
export TZ=Asia/Shanghai
ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
TAG=${1:?Usage: build_m3.sh NEW_TAG [--prepare-only]}
MODE=${2:-build}
[[ "$TAG" =~ ^[a-zA-Z0-9_-]+$ ]] || exit 2
[[ "$MODE" == build || "$MODE" == --prepare-only ]] || exit 2
DEST="$ROOT/build/$TAG"
OUT="$ROOT/results/m3/$TAG"
test ! -e "$DEST" || { printf 'Build exists: %s\n' "$DEST"; exit 2; }
test ! -e "$OUT" || { printf 'Result id exists: %s\n' "$OUT"; exit 2; }
mkdir -p "$DEST" "$OUT"
exec > >(tee "$OUT/build.log") 2>&1
set -x
date -Iseconds > "$OUT/build_started_at.txt"
{ date -Iseconds; uname -a; gcc --version; make --version; bison --version; flex --version; } > "$OUT/environment.txt"
ARCHIVE="$ROOT/sources/MCTK-1.0.1.tar.gz"
test "$(sha256sum "$ARCHIVE" | cut -d ' ' -f 1)" = fd186373f45c4132344334b9ef6ff878bc077f1a314352198b1c2e8ed5dd6e51
sha256sum "$ARCHIVE" "$ROOT"/patches/compat/*.patch > "$OUT/build_inputs.sha256"
tar -xzf "$ARCHIVE" -C "$DEST" --exclude='*.o' --exclude='*.a' --exclude='*.d' \
 --exclude='MCTK-1.0.1/nusmv/obj/*' --exclude='MCTK-1.0.1/nusmv/NuSMV' \
 --exclude='MCTK-1.0.1/nusmv/src/ltl/ltl2smv/ltl2smv' --exclude='*/config.cache' --exclude='*/config.status'
TREE="$DEST/MCTK-1.0.1"
mkdir -p "$TREE/nusmv/obj"
for p in "$ROOT"/patches/compat/*.patch; do (cd "$TREE" && patch -p1 < "$p"); done
for p in "$ROOT"/patches/m1/*.patch; do
  sha256sum "$p" >> "$OUT/build_inputs.sha256"
  (cd "$TREE" && patch -p1 < "$p")
done
for p in "$ROOT"/patches/m2/*.patch; do
  sha256sum "$p" >> "$OUT/build_inputs.sha256"
  (cd "$TREE" && patch -p1 < "$p")
done
if [[ "$MODE" == --prepare-only ]]; then exit 0; fi
for p in "$ROOT"/patches/m3/*.patch; do
  sha256sum "$p" >> "$OUT/build_inputs.sha256"
  (cd "$TREE" && patch -p1 < "$p")
done
bash "$ROOT/scripts/compile_m3_tree.sh" "$TAG"
