#!/usr/bin/env bash
# Freshness rule: date stamps may only change when the page meaningfully
# changes in the same commit range.
#   - "Last updated" / dateModified: file-local. Needs a content change in the
#     same file.
#   - sitemap <lastmod>: correlates across files. Bumping the lastmod for page
#     X requires page X itself to change in the same range.
# Fails (exit 1) otherwise.
#
# Correction escape hatch: a commit whose message has a line starting with
# "freshness-ok: <reason>" may change stamps alone (retroactive fixes).
#
# Usage: tools/check-freshness.sh [BASE_REF] [HEAD_REF]
#   no args  -> compare working tree against HEAD (pre-commit use)
#   two args -> compare commit range, e.g. tools/check-freshness.sh $BEFORE $SHA
set -uo pipefail

STAMP_RE='last updated|last-updated|dateUpdated|dateModified'
fail=0

# collect changed (added/removed) lines, ignoring headers and whitespace-only
changed_lines() { # $1 = diff text
  printf '%s\n' "$1" | grep -E '^[+-]' | grep -vE '^(\+\+\+|---)' | grep -vE '^[+-][[:space:]]*$'
}

check_file() { # $1 = label, $2 = diff text (-U0)
  local label="$1" diff="$2" changed stamps content
  changed=$(changed_lines "$diff")
  [ -z "$changed" ] && return 0
  stamps=$(printf '%s\n' "$changed" | grep -iE "$STAMP_RE" || true)
  [ -z "$stamps" ] && return 0
  content=$(printf '%s\n' "$changed" | grep -viE "$STAMP_RE" || true)
  if [ -z "$content" ]; then
    echo "FRESHNESS FAIL [$label]: date stamp changed with no content change:"
    printf '%s\n' "$stamps" | sed 's/^/    /'
    echo "  -> only bump a date when the page meaningfully changes (same commit)."
    fail=1
  fi
}

# print the <loc> of every lastmod line that changed, "fileloc:page" per line
changed_lastmod_pages() { # $1 = diff text (-U2)
  local loc="" line page
  while IFS= read -r line; do
    if [[ "$line" =~ \<loc\>([^<]+) ]]; then loc="${BASH_REMATCH[1]}"; fi
    if [[ "$line" == [+-]* && "$line" != '+++' && "$line" != '---' ]] \
       && [[ "$line" == *\<lastmod\>* ]] && [ -n "$loc" ]; then
      page=$(basename "$loc")
      [ "$page" = "$loc" ] && page="index.html"
      echo "$page"
    fi
  done <<< "$1" | sort -u
}

check_sitemap() { # $1 = label, $2 = diff text (-U2), $3.. = optional "base head"
  local label="$1" diff="$2" page any_bad=0
  local pages
  pages=$(changed_lastmod_pages "$diff")
  [ -z "$pages" ] && return 0
  while IFS= read -r page; do
    if [ $# -ge 4 ]; then
      if git diff --name-only "$3" "$4" -- "$page" 2>/dev/null | grep -q .; then continue; fi
    else
      if git diff --name-only HEAD -- "$page" 2>/dev/null | grep -q .; then continue; fi
    fi
    echo "FRESHNESS FAIL [$label]: lastmod bumped for $page but the page did not change"
    any_bad=1
  done <<< "$pages"
  if [ "$any_bad" != 0 ]; then
    echo "  -> bump lastmod in the same commit as the page's content change."
    fail=1
  fi
}

if [ $# -ge 2 ]; then
  base="$1"; head="$2"
  if ! git rev-parse -q --verify "$base" >/dev/null 2>&1; then
    echo "freshness: base ref $base not found (first push?) - skipping range check"
    exit 0
  fi
  if git log --format=%B "$base..$head" | grep -qi '^freshness-ok:'; then
    echo "freshness: waiver found in commit message - allowing stamp-only change"
    exit 0
  fi
  files=$(git diff --name-only "$base" "$head" -- '*.html' '*.xml' '*.md' || true)
  for f in $files; do
    case "$f" in
      *sitemap*.xml) check_sitemap "$f" "$(git diff -U2 "$base" "$head" -- "$f")" "$base" "$head" ;;
      *)             check_file "$f" "$(git diff -U0 "$base" "$head" -- "$f")" ;;
    esac
  done
else
  files=$(git diff --name-only HEAD -- '*.html' '*.xml' '*.md' || true)
  for f in $files; do
    case "$f" in
      *sitemap*.xml) check_sitemap "$f (uncommitted)" "$(git diff -U2 HEAD -- "$f")" ;;
      *)             check_file "$f (uncommitted)" "$(git diff -U0 HEAD -- "$f")" ;;
    esac
  done
fi

if [ "$fail" -ne 0 ]; then
  echo "freshness check FAILED"
  exit 1
fi
echo "freshness check: OK"
