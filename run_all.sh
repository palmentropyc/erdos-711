#!/bin/sh
set -eu

mkdir -p logs
python3 verify_all.py > logs/verify_all.log
cat logs/verify_all.log
python3 verify_independent.py > logs/verify_independent.log
cat logs/verify_independent.log
