#!/usr/bin/env python3
"""整页叠框（quad_page 原点在右上，画图时 x'=W-x）。用法：page_overlay.py <册> <页> <输出png> [缩放=0.4] [y0 y1]
读 products/<册>/row_segment/pNNNN.json 与 data_full/<册>/<页>.png；红框=格（有 seg_defect 的画黄粗框）。"""
import json, sys
from PIL import Image, ImageDraw

vol, page, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
sc = float(sys.argv[4]) if len(sys.argv) > 4 else 0.4
y0 = int(sys.argv[5]) if len(sys.argv) > 5 else 0
y1 = int(sys.argv[6]) if len(sys.argv) > 6 else None
im = Image.open(f"data_full/{vol}/{page}.png").convert("RGB")
W, H = im.size
d = ImageDraw.Draw(im)
cells = json.load(open(f"products/{vol}/row_segment/p{page:04d}.json"))["cells"]
cd = json.load(open(f"products/{vol}/char_decide/p{page:04d}.json"))["char_decide"]
bad = {ch["id"] for c in cd["columns"] for ch in c["chars"] if "seg_defect" in (ch.get("doubts") or [])}
for col in cells["columns"]:
    for ce in col["cells"]:
        q = ce.get("quad_page")
        if not q:
            continue
        pts = [(W - x, y) for x, y in q]
        cid = f"{vol}:{page}:{col['col']}:{ce.get('pos')}"
        d.polygon(pts, outline=(255, 200, 0) if cid in bad else (255, 0, 0), width=6 if cid in bad else 3)
if y1 is None:
    y1 = H
im = im.crop((0, y0, W, y1))
im = im.resize((int(im.width * sc), int(im.height * sc)))
im.save(out)
print(im.size)
