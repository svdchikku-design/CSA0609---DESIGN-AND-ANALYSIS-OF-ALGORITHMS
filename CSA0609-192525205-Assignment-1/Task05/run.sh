#!/bin/sh
cd "$(dirname "$0")" && mkdir -p outputs
python3 validation_for_large_n.py | tee outputs/run_log.txt
