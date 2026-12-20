#!/usr/bin/env bash
set -euo pipefail
dir=$(dirname "$0")
check_probes() {
  "${Z3:-z3}" "$dir/$1.smt2" |
    awk '{print > "/dev/stderr"}
         /^(sat|unsat|unknown)$/ {print label, $0; label=""; next}
         /^[a-z][-a-zA-Z]*$/ {label=$0}' |
    diff -u "$dir/$2.txt" -
}
check_probes probes expected
check_probes disclosure disclosure
