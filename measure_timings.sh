#!/usr/bin/env bash
# Measure the run time of each step and write timings.tsv (step, seconds, end date).
# Run it from the project root, after the cleaned data is in place. Each step is recomputed.
set -u
OUT=timings.tsv
: > "$OUT"
for step in job1b job2 job3 job4 job5 job6 theme1 theme2 theme3 theme4 theme5; do
  start=$(date +%s)
  make "$step" > "timing_$step.log" 2>&1
  rc=$?
  end=$(date +%s)
  printf '%s\t%s\t%s\t%s\n' "$step" "$((end-start))" "$(date -Iseconds)" "$rc" | tee -a "$OUT"
  if [ "$rc" -ne 0 ]; then echo "step $step failed, see timing_$step.log"; break; fi
done
echo "done: see $OUT (columns: step, seconds, end date, exit code)"