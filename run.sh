#!/bin/sh
set -e
nice -n 10 python3 main.py > log.txt
cat results.csv
python3 verify.py
python3 check_trend.py
