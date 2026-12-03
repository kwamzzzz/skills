#!/bin/zsh
# Open a workbook in desktop Excel, show one sheet, and screenshot the Excel window.
# Usage: tools/excel_snap.sh <workbook.xlsx> <sheet name> <out.png>
set -e
WB="$1"; SHEET="$2"; OUT="$3"; NAME="${WB:t}"
# Open like Finder does: AppleScript "open" raises macOS's Grant Access prompt for each new file.
if ! osascript -e "tell application \"Microsoft Excel\" to exists workbook \"$NAME\"" | grep -q true; then
  open -a "Microsoft Excel" "$WB"
  for i in {1..10}; do
    sleep 1
    osascript -e "tell application \"Microsoft Excel\" to exists workbook \"$NAME\"" | grep -q true && break
  done
fi
osascript -e "tell application \"Microsoft Excel\"
  activate
  activate object worksheet \"$SHEET\" of workbook \"$NAME\"
end tell" >/dev/null
sleep 1.5
B=$(osascript -e "tell application \"System Events\" to tell process \"Microsoft Excel\" to get {position, size} of (first window whose name contains \"${NAME:r}\")" | tr -d ' ')
screencapture -x -R"$B" "$OUT"
echo "$OUT"
