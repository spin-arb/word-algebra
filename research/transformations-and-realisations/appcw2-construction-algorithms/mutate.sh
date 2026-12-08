#!/bin/sh
# Mutation test: each mutant of algos.py must make check.py 2 7 fail.
set -u
here=$(cd "$(dirname "$0")" && pwd)
for m in \
  "s/if M.L\[p\] + 1 == M.L\[q\]:             # 10/if True:  # MUTANT 10/" \
  "s/                l = l - 1                        # 10/                pass  # MUTANT 10/" \
  "s/                sl\[f\] = M.initial                # 8/                pass  # MUTANT 8/" \
  "s/            set_edge(p, a, clone, first)         # 8/            set_edge(p, a, clone, True)  # MUTANT/" \
  "s/            M.add_edge(p, (jp + k - j, l - k + j), q)   # 11/            M.add_edge(p, (jp + k - j + 1, l - k + j - 1), q)  # MUTANT/" ; do
  d=$(mktemp -d)
  cp "$here"/check.py "$here"/oracles.py "$d"/
  sed "$m" "$here"/algos.py > "$d"/algos.py
  if cmp -s "$here"/algos.py "$d"/algos.py; then echo "MUTANT NOT APPLIED: $m"; continue; fi
  res=$(cd "$d" && python3 check.py 2 7 2>&1 | grep -E "^failures|fail-tag|Traceback|Error" | head -4 | tr '\n' ' ')
  echo "$m => $res"
  rm -rf "$d"
done
