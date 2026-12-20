#!/usr/bin/env bash
# A small, independent run of the same conversion as the book's two collections.
set -euo pipefail
if [[ $# != 1 || -e $1 || -L $1 ]]; then
  echo "Give one new directory for this experiment." >&2
  exit 2
fi
root=$(cd "$(dirname "$0")/.." && pwd)
antt=$(cd "$ANTT" && pwd)
tools="$antt/mathlib/tools"
tr="$tools/translate"
export PATH="$antt/target/release:$PATH"
export LEAN_SYSROOT="$(lean --print-prefix)"
export LEAN_STACK_SIZE_KB=200000
export TR_THREADS=1 JOBS=1 TASK_MEMORY=4GiB STEPS=500000000
ulimit -s unlimited || true
[[ $(lean --version) == *"version 4.35.0,"* ]]
for tool in antt antt-core python3 lean; do command -v "$tool" >/dev/null; done
mkdir -- "$1"
work=$(cd "$1" && pwd)
cd "$work"
export LEAN_PATH="$work"
if [[ -n "${BRIDGE_DIR:-}" ]]; then
  bridge=$(cd "$BRIDGE_DIR" && pwd)
  dump="$bridge/bin/lean-dump"
  translator="$bridge/bin/lean-to-antt"
  export TR_OV="$bridge/overrides.dump"
else
  dump="$work/lean-dump"
  translator="$work/target/release/tr"
  export TR_OV="$work/overrides.dump"
  (cd "$tr/lean"
   lean -j1 -c "$work/Dump.c" Dump.lean
   leanc -O2 -o "$dump" "$work/Dump.c" dump.c)
  cargo build --locked --offline --release --manifest-path "$tr/Cargo.toml" --target-dir "$work/target"
  (cd "$tr/base" && lean -j1 -o "$work/TrOv.olean" TrOv.lean)
  "$dump" "$TR_OV" -a TrOv
fi
cp "$root/evidence/Frogs.lean" .
lean -j1 -E hasSorry -o Frogs.olean Frogs.lean | tee lean.log
python3 "$root/scripts/compare-frogs.py" "$work" "$antt" "$dump" "$translator"
