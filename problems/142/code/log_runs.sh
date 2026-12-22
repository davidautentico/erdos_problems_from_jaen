#!/bin/sh
set -eu
work=$(mktemp -d)
trap 'rm -f "$work/log_grid"; rmdir "$work"' EXIT
clang++ -O3 -std=c++17 log_grid.cpp -o "$work/log_grid"
for n in 64 128 256 512 1024 2048 4096 8192; do
    for mode in 0 1; do
        "$work/log_grid" "$n" 64 1000 "$((30000+n+mode))" "$mode"
    done
done
