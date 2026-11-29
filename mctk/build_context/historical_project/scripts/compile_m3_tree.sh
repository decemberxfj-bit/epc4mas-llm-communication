#!/usr/bin/env bash
# Compile only an existing M3 work tree; clean reproductions use build_m3.sh.
set -euo pipefail
ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
TAG=${1:?Missing tag}
[[ "$TAG" =~ ^[a-zA-Z0-9_-]+$ ]] || exit 2
TREE="$ROOT/build/$TAG/MCTK-1.0.1"
OUT="$ROOT/results/m3/$TAG"
test -d "$TREE/nusmv/src/comm"
mkdir -p "$OUT"
exec > >(tee "$OUT/compile.log") 2>&1
set -x
LEGACY_FLAGS='-m32 -O2 -g -std=gnu89 -fcommon -Wno-error=implicit-function-declaration -Wno-error=incompatible-pointer-types -Wno-error=int-conversion'
(cd "$TREE/cudd-2.3.0.1" && make -j2 CC=gcc RANLIB=ranlib ICFLAGS="$LEGACY_FLAGS" \
 XCFLAGS='-DHAVE_IEEE_754 -DBSD -DSIZEOF_VOID_P=4 -DSIZEOF_LONG=4 -DSIZEOF_INT=4')
if [[ ! -f "$TREE/nusmv/config.status" ]]; then
  (cd "$TREE/nusmv" && CC="gcc $LEGACY_FLAGS" CFLAGS="$LEGACY_FLAGS" ./configure --cache-file=/dev/null)
fi
(cd "$TREE/nusmv" && make -j2 CC="gcc $LEGACY_FLAGS" LINKER='gcc -m32' LINK='gcc -m32' CFLAGS="$LEGACY_FLAGS")
file "$TREE/nusmv/NuSMV" > "$OUT/binary_identity.txt"
sha256sum "$TREE/nusmv/NuSMV" >> "$OUT/binary_identity.txt"
printf '%s\n' "$TREE/nusmv/NuSMV" > "$OUT/binary_path.txt"
date -Iseconds > "$OUT/build_finished_at.txt"
