#!/bin/zsh
# Screenshot one sheet of a workbook WITHOUT bringing Excel to the front (the user may be typing elsewhere).
# Usage: tools/excel_snap_bg.sh <workbook.xlsx> <sheet name> <out.png>
# Opens the file in the background if needed (open -g), switches sheet by AppleScript (no activate), and captures
# Excel's window by id. The window-id helper is compiled from excel_winid.swift on first use.
set -e
WB="$1"; SHEET="$2"; OUT="$3"; NAME="${WB:t}"; HERE="${0:A:h}"
BIN="${TMPDIR:-/tmp}/excel_winid"
[[ -x "$BIN" ]] || swiftc -O "$HERE/excel_winid.swift" -o "$BIN"
if ! osascript -e "tell application \"Microsoft Excel\" to exists workbook \"$NAME\"" 2>/dev/null | grep -q true; then
  open -g -a "Microsoft Excel" "$WB"
  for i in {1..15}; do
    sleep 1
    osascript -e "tell application \"Microsoft Excel\" to exists workbook \"$NAME\"" 2>/dev/null | grep -q true && break
  done
fi
osascript -e "tell application \"Microsoft Excel\" to activate object worksheet \"$SHEET\" of workbook \"$NAME\"" >/dev/null
sleep 1.5
screencapture -x -o -l"$("$BIN" "${NAME:r}")" "$OUT"
echo "$OUT"
