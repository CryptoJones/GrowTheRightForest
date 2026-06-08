#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Aaron K. Clark
#
# Docs CI: verify every relative Markdown link resolves to a file that exists,
# and that no tracked Markdown file is empty. Portable bash — runs identically
# on GitHub-hosted runners and Forgejo/Codeberg container runners.
set -uo pipefail

fail=0

while IFS= read -r -d '' f; do
  [ -s "$f" ] || { echo "::error file=$f::empty Markdown file"; fail=1; }
  dir=$(dirname "$f")
  while IFS= read -r target; do
    case "$target" in
      http://*|https://*|mailto:*|"#"*|"") continue ;;
    esac
    path=${target%%#*}            # drop any #anchor
    [ -z "$path" ] && continue
    if [ ! -e "$dir/$path" ]; then
      echo "::error file=$f::broken relative link -> $target"
      fail=1
    fi
  done < <(grep -oE '\]\([^)]+\)' "$f" | sed -E 's/^\]\(//; s/\)$//')
done < <(find . -name '*.md' -not -path './.git/*' -print0)

if [ "$fail" -eq 0 ]; then
  echo "link check passed"
else
  echo "link check FAILED"
  exit 1
fi
