#!/bin/sh
cd "$(dirname "$0")" && mkdir -p outputs
python3 nonrecursive_analysis.py | tee outputs/run_log.txt
