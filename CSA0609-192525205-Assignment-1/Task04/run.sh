#!/bin/sh
cd "$(dirname "$0")" && mkdir -p outputs
python3 recurrences.py | tee outputs/run_log.txt
