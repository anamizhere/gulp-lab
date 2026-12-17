"""python tools/thumb_sheet.py <out.png> <tile_h> <png>... : contact sheet row(s) of thumbnails scaled to tile_h tall."""
import sys
from PIL import Image
out, th, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
ims = []
for f in files:
    im = Image.open(f).convert("RGB"); ims.append(im.resize((round(im.width * th / im.height), th), Image.LANCZOS))
G = max(4, th // 40); W = sum(i.width for i in ims) + G * (len(ims) + 1)
sh = Image.new("RGB", (W, th + 2 * G), (20, 20, 24)); x = G
for i in ims: sh.paste(i, (x, G)); x += i.width + G
sh.save(out); print(out, sh.size)
