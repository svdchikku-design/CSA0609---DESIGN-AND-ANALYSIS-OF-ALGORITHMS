#!/bin/sh
cd "$(dirname "$0")" && mkdir -p outputs
python3 basic_operation.py | tee outputs/run_log.txt
