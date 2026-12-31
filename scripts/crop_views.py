"""Cut single views out of a sheet (needs Pillow). Look at the sheet first and pass pixel boxes without labels and frame lines:
python crop_views.py sheet.png outdir three_quarter=20,30,470,385 front=... back=... left=... right=..."""
import sys, os
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
for a in sys.argv[3:]:
    n, b = a.split('='); c = im.crop(tuple(map(int, b.split(',')))); bg = c.getpixel((2, 2)); s = int(max(c.size) * 1.12)
    q = Image.new('RGB', (s, s), bg); q.paste(c, ((s - c.width) // 2, (s - c.height) // 2))
    if s < 1024: q = q.resize((1024, 1024), Image.LANCZOS)
    p = os.path.join(out, n + '.png'); q.save(p); print(p, 'source', c.size, '-> small source, prefer a separately drawn view' if max(c.size) < 500 else '')
