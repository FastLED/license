#!/usr/bin/env bash
set -euo pipefail
dir=$(dirname "$0")
"${Z3:-z3}" "$dir/probes.smt2" |
  awk '{print > "/dev/stderr"}
       /^(sat|unsat|unknown)$/ {print label, $0; label=""; next}
       /^[a-z][-a-zA-Z]*$/ {label=$0}' |
  diff -u "$dir/expected.txt" -
