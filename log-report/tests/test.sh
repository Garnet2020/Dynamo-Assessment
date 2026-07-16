#!/bin/bash
set -uo pipefail

pytest /tests/test_outputs.py \
  --ctrf=ctrf.json \
  -rA

pytest_exit=$?

if [ $pytest_exit -eq 0 ]; then
  echo 1 > /app/reward.txt
else
  echo 0 > /app/reward.txt
fi

exit $pytest_exit
