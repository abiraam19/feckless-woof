#!/bin/bash
# usage: mk.sh <film>  (compile)
cd "$(dirname "$0")"; mkdir -p $1/build; g++ -std=c++17 -O3 -march=native -ffast-math -fno-finite-math-only -o $1/build/film $1/film.cpp 2>&1 | grep -E "error" | head
