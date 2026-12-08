#!/bin/sh
# splitrun.sh FORMULA D JOBS OUTDIR: exact split of the SYM=1 ternary tree at depth D, subtrees run on JOBS cores.
# Each prefix's result line goes to OUTDIR/sub.txt (append-only); OUTDIR/top.txt holds the depth<D part.
F=$1; D=$2; J=$3; O=$4; BIN=${BIN:-/tmp/ftree3}
mkdir -p "$O"
TBITS=18 SYM=1 SPLIT=$D $BIN "$F" 3 400000000000 400 > "$O/top.txt"
grep '^PREFIX' "$O/top.txt" | awk '{print $2}' > "$O/prefixes.txt"
done_list=$(mktemp); [ -f "$O/sub.txt" ] && awk '{print $3}' "$O/sub.txt" > "$done_list"
grep -vxFf "$done_list" "$O/prefixes.txt" | xargs -P "$J" -I{} sh -c "TBITS=18 SYM=1 PREFIX={} $BIN '$F' 3 400000000000 400 >> '$O/sub.txt'"
