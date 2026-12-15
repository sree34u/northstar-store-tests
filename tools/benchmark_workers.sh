#!/usr/bin/env bash

# Northstar Test Execution Benchmark
# Usage:
#   chmod +x tools/benchmark_workers.sh to make the file executable
#   ./tools/benchmark_workers.sh to run the file

set -e

WORKERS=(1 2 3 4 5 6)

echo "Northstar Test Execution Benchmark"
echo "==================================="

for n in "${WORKERS[@]}"; do
    if [ "$n" -eq 1 ]; then
        echo "Running sequential tests..."
        
        # -n 0 explicitly disables pytest-xdist for sequential execution.
        /usr/bin/time -f "Elapsed: %e seconds" pytest -q tests/ui/ -n 0
    else
        echo "Running with $n workers..."
        /usr/bin/time -f "Elapsed: %e seconds" pytest -q tests/ui/ -n "$n"
    fi

    echo "-----------------------------------"
done
