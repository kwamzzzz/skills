#!/usr/bin/env python3
"""Draw a highlight box on a screenshot so you can check it points at the right thing.

  check_hl.py <image> <x> <y> <w> <h> [--label TEXT] [--out PREFIX]

x, y, w, h are fractions of the picture (0-1), exactly as in the card's "hl".
Writes PREFIX-box.png (the whole screenshot, box drawn in orange) and PREFIX-crop.png
(the box with a little margin, enlarged). Open both: the crop must show what the label says.
"""
import argparse
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument("image")
for k in "xywh":
    ap.add_argument(k, type=float)
ap.add_argument("--label", default="")
ap.add_argument("--out", default="hl")
a = ap.parse_args()
if not (0 <= a.x < 1 and 0 <= a.y < 1 and 0 < a.w <= 1 and 0 < a.h <= 1 and a.x + a.w <= 1.001 and a.y + a.h <= 1.001):
    raise SystemExit("The box must be fractions 0-1 and stay inside the picture.")
im = Image.open(a.image).convert("RGB")
W, H = im.size
box = (round(a.x * W), round(a.y * H), round((a.x + a.w) * W), round((a.y + a.h) * H))
full = im.copy()
d = ImageDraw.Draw(full)
for i in range(4):
    d.rectangle((box[0] - i, box[1] - i, box[2] + i, box[3] + i), outline=(255, 160, 40))
if a.label:
    d.rectangle((box[0], max(0, box[1] - 30), box[0] + 9 * len(a.label) + 16, max(0, box[1] - 4)), fill=(255, 160, 40))
    d.text((box[0] + 8, max(0, box[1] - 26)), a.label, fill=(40, 25, 0))
full.thumbnail((1600, 1600))
full.save(f"{a.out}-box.png")
mx, my = round(0.03 * W), round(0.03 * H)
crop = im.crop((max(0, box[0] - mx), max(0, box[1] - my), min(W, box[2] + mx), min(H, box[3] + my)))
scale = max(1, min(4, 900 // max(1, crop.width)))
crop = crop.resize((crop.width * scale, crop.height * scale), Image.LANCZOS)
crop.save(f"{a.out}-crop.png")
print(f"{a.out}-box.png\n{a.out}-crop.png  ({box[2] - box[0]}x{box[3] - box[1]} px of a {W}x{H} picture)")
