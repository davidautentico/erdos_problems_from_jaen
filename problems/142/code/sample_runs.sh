#!/bin/sh
# Run from this directory. Redirect stdout to a file. The last rows can be slow.
set -eu
work=$(mktemp -d)
trap 'rm -f "$work/sample"; rmdir "$work"' EXIT
clang++ -O3 -std=c++17 sample.cpp -o "$work/sample"
for n in 64 128 256 512 1024 2048 4096 8192; do
    for grid in 32 64; do
        for mode in 0 1; do
            "$work/sample" "$n" "$grid" 3000 "$((142+n+grid+mode))" "$mode"
        done
    done
done
