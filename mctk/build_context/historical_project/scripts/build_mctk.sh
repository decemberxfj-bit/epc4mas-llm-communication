#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
TAG=${1:-m0}
[[ "$TAG" =~ ^[a-zA-Z0-9_-]+$ ]] || { printf '%s\n' 'Invalid build tag'; exit 2; }
DEST="$ROOT/build/$TAG"
mkdir -p "$ROOT/results/m0"
exec > >(tee "$ROOT/results/m0/build.$TAG.log") 2>&1
set -x
test ! -e "$DEST"
mkdir -p "$DEST"
sha256sum "$ROOT/sources/MCTK-1.0.1.tar.gz"
test "$(sha256sum "$ROOT/sources/MCTK-1.0.1.tar.gz" | cut -d ' ' -f 1)" = fd186373f45c4132344334b9ef6ff878bc077f1a314352198b1c2e8ed5dd6e51
tar -xzf "$ROOT/sources/MCTK-1.0.1.tar.gz" -C "$DEST" \
  --exclude='*.o' --exclude='*.a' --exclude='*.d' \
  --exclude='MCTK-1.0.1/nusmv/obj/*' \
  --exclude='MCTK-1.0.1/nusmv/NuSMV' \
  --exclude='MCTK-1.0.1/nusmv/src/ltl/ltl2smv/ltl2smv' \
  --exclude='*/config.cache' --exclude='*/config.status'
TREE="$DEST/MCTK-1.0.1"
mkdir -p "$TREE/nusmv/obj"
if [[ -d "$ROOT/patches/compat" ]]; then
  for compatibility_patch in "$ROOT"/patches/compat/*.patch; do
    [[ -f "$compatibility_patch" ]] || continue
    (cd "$TREE" && patch -p1 < "$compatibility_patch")
  done
fi
LEGACY_FLAGS='-m32 -O2 -g -std=gnu89 -fcommon -Wno-error=implicit-function-declaration -Wno-error=incompatible-pointer-types -Wno-error=int-conversion'
(cd "$TREE/cudd-2.3.0.1" && make -j2 CC=gcc RANLIB=ranlib ICFLAGS="$LEGACY_FLAGS" XCFLAGS='-DHAVE_IEEE_754 -DBSD -DSIZEOF_VOID_P=4 -DSIZEOF_LONG=4 -DSIZEOF_INT=4')
for component in cudd/libcudd.a mtr/libmtr.a st/libst.a util/libutil.a; do
  test -s "$TREE/cudd-2.3.0.1/$component"
done
(cd "$TREE/nusmv" && CC='gcc -m32' CFLAGS="$LEGACY_FLAGS" ./configure --disable-zchaff)
(cd "$TREE/nusmv" && make -j2 CC='gcc -m32' LINKER='gcc -m32' CFLAGS="$LEGACY_FLAGS")
file "$TREE/nusmv/NuSMV"
sha256sum "$TREE/nusmv/NuSMV"
printf '%s\n' "$TREE/nusmv/NuSMV" > "$ROOT/results/m0/binary_path.txt"
