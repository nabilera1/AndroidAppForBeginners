"""SVG 그림을 PNG로 바꾼다 (위키독스·README용).  python3 tools/svg2png.py docs/images docs/images/png"""
import glob
import os
import sys

import cairosvg

src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
for f in sorted(glob.glob(os.path.join(src, "*.svg"))):
    out = os.path.join(dst, os.path.basename(f)[:-4] + ".png")
    cairosvg.svg2png(url=f, write_to=out, scale=1.5)
    print("wrote", out)
