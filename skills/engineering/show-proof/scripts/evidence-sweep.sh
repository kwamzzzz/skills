#!/bin/bash
# Moves Evidence Bank folders dated before today into "To be deleted". Never deletes.
# Run nightly at 00:00 by a LaunchAgent (see SKILL.md)
BANK="$HOME/Downloads/Evidence Bank"; BIN="$BANK/To be deleted"; TODAY=$(date +%Y-%m-%d)
echo "$(date '+%Y-%m-%d %H:%M:%S') sweep start"
[ -d "$BANK" ] || { echo "no Evidence Bank, nothing to do"; exit 0; }
mkdir -p "$BIN"
ls "$BANK" >/dev/null || { echo "ERROR: cannot list Evidence Bank (macOS privacy block?)"; exit 1; }
moved=0
for d in "$BANK"/[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]\ *; do
  [ -d "$d" ] || continue
  name=$(basename "$d"); day=${name:0:10}
  if [[ "$day" < "$TODAY" ]]; then
    if [ -e "$BIN/$name" ]; then echo "skip (already in bin): $name"; else mv -n "$d" "$BIN/" && echo "moved: $name" && moved=$((moved+1)); fi
  fi
done
echo "moved $moved folder(s)"
