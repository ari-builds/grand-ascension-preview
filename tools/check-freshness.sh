#!/usr/bin/env bash
# Freshness rule: a date stamp ("Last updated:", sitemap <lastmod>) may only
# change when the page itself meaningfully changes in the same commit range.
# Fails if a stamp changed and the same file has no other content diff.
#
# Usage: tools/check-freshness.sh [BASE_REF] [HEAD_REF]
#   no args  -> compare working tree against HEAD (pre-commit use)
#   two args -> compare commit range, e.g. tools/check-freshness.sh $BEFORE $SHA
set -uo pipefail

STAMP_RE='last updated|lastmod|last-updated|dateUpdated|dateModified'
fail=0

check_file() {
  # $1 = label, $2 = diff text (unified, -U0) for one file
  local label="$1" diff="$2"
  # changed (added/removed) lines, ignoring +++/--- headers and whitespace-only
  local changed
  changed=$(printf '%s\n' "$diff" | grep -E '^[+-]' | grep -vE '^(\+\+\+|---)' | grep -vE '^[+-][[:space:]]*$')
  [ -z "$changed" ] && return 0
  local stamps content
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

if [ $# -ge 2 ]; then
  base="$1"; head="$2"
  if ! git rev-parse -q --verify "$base" >/dev/null 2>&1; then
    echo "freshness: base ref $base not found (first push?) - skipping range check"
    exit 0
  fi
  # Correction escape hatch: a commit whose message has a line starting with
  # "freshness-ok: <reason>" may change stamps alone (retroactive fixes).
  if git log --format=%B "$base..$head" | grep -qi '^freshness-ok:'; then
    echo "freshness: waiver found in commit message - allowing stamp-only change"
    exit 0
  fi
  files=$(git diff --name-only "$base" "$head" -- '*.html' '*.xml' '*.md' || true)
  for f in $files; do
    check_file "$f" "$(git diff -U0 "$base" "$head" -- "$f")"
  done
else
  files=$(git diff --name-only HEAD -- '*.html' '*.xml' '*.md' || true)
  for f in $files; do
    check_file "$f (uncommitted)" "$(git diff -U0 HEAD -- "$f")"
  done
fi

if [ "$fail" -ne 0 ]; then
  echo "freshness check FAILED"
  exit 1
fi
echo "freshness check: OK"
