#!/bin/sh
cd "$(dirname "$0")" && mkdir -p outputs
python3 algorithms_and_correctness.py | tee outputs/run_log.txt
