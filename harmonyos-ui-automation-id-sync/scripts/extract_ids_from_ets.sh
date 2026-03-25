#!/usr/bin/env bash
set -euo pipefail

target_dir="${1:-.}"

if ! command -v rg >/dev/null 2>&1; then
  echo "ERROR: rg is required but not found." >&2
  exit 1
fi

printf "id\tfile\tline\tcode\n"

rg -n --no-heading --glob '*.ets' '\.id\(\s*("([^"\\]|\\.)*"|`([^`\\]|\\.)*`)\s*\)' "$target_dir" \
  | perl -ne '
      next unless /^(.*?):(\d+):(.*)$/;
      my ($file, $line, $code) = ($1, $2, $3);
      while ($code =~ /\.id\(\s*(?:"((?:[^"\\]|\\.)*)"|`((?:[^`\\]|\\.)*)`)\s*\)/g) {
        my $id = defined $1 ? $1 : $2;
        $id =~ s/\\(["`\\])/$1/g;
        print "$id\t$file\t$line\t$code\n";
      }
    '
