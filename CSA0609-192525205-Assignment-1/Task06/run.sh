#!/bin/sh
cd "$(dirname "$0")" && mkdir -p outputs
python3 design_challenge.py | tee outputs/run_log.txt
