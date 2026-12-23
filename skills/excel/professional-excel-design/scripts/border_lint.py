"""Fail a build whose borders are heavier than The Office Lab's.

Tutorial videos filmed on a high-DPI screen draw a thin border 1 device pixel wide; Excel for Mac draws it 2, so borders that copy their colours look
twice as heavy here. Rules, checked on every border in styles.xml (cells, conditional formats,
table styles):
  - no medium/thick/double line unless it is white (his white gaps between year blocks);
  - no grey/black line darker than 808080.
Usage: python3 scripts/border_lint.py <file.xlsx>   (exit 1 on violations)
"""
import re
import sys
import zipfile


def lint(path):
    xml = zipfile.ZipFile(path).read("xl/styles.xml").decode()
    bad = []
    for m in re.finditer(r'<(left|right|top|bottom|horizontal|vertical) style="(\w+)"\s*>\s*<color rgb="[0-9A-Fa-f]{2}([0-9A-Fa-f]{6})"', xml):
        side, style, rgb = m.groups()
        rgb = rgb.upper()
        r, g, b = (int(rgb[i:i + 2], 16) for i in (0, 2, 4))
        if style in ("medium", "thick", "double", "mediumDashed") and rgb != "FFFFFF":
            bad.append(f"{style} {side} line in {rgb}: use thin")
        elif r == g == b and r < 0x80:
            bad.append(f"{style} {side} line in {rgb}: darker than 808080")
    for m in re.finditer(r'<(left|right|top|bottom) style="(medium|thick|double)"\s*/>', xml):
        bad.append(f"{m.group(2)} {m.group(1)} line in automatic (black): use thin")
    return sorted(set(bad))


if __name__ == "__main__":
    problems = lint(sys.argv[1])
    for p in problems:
        print("border_lint:", p)
    sys.exit(1 if problems else 0)
