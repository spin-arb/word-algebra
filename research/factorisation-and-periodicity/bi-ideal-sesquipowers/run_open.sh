#!/bin/bash
# Re-run of the open threshold searches after the memory fix (LOG.md deviation 2).
cd "$(dirname "$0")"
run() { n=$(echo "$*" | tr ' ' _); (ulimit -v 4000000; python3 thresholds.py "$@" --cap-seconds 600 > runs/$n.txt 2>&1 || echo "exit=$?" >> runs/$n.txt); }
run sesq 3 3 & run sesq 2 4 & run zimin 3 3 & wait
run shirshov-bi 2 4 3 & run shirshov-bi 2 3 4 & wait
