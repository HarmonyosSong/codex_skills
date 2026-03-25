#!/usr/bin/env bash
set -euo pipefail

input="${1:-/dev/stdin}"
pattern='^[A-Za-z][A-Za-z0-9]*_[A-Za-z][A-Za-z0-9]*_[A-Za-z][A-Za-z0-9]*$'

awk -F '\t' -v pattern="$pattern" '
  BEGIN { total = 0; bad = 0; }
  NR == 1 && $1 == "id" { next; }
  {
    total++;
    id = $1;
    file = $2;
    line = $3;
    if (id !~ pattern) {
      bad++;
      printf "INVALID\t%s\t%s:%s\n", id, file, line;
    }
  }
  END {
    printf "checked=%d invalid=%d\n", total, bad > "/dev/stderr";
    if (bad > 0) {
      exit 1;
    }
  }
' "$input"
