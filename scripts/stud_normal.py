"""Draws a stud normal map (2x2 studs per tile, seamless). Needs numpy and Pillow.
python stud_normal.py Stud_normal.png [size]     Upload the PNG to Roblox yourself and use its id in setup_studio.luau."""
import sys
import numpy as np
from PIL import Image
out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 512; n -= n % 2; c = n // 2
y, x = np.mgrid[0:c, 0:c]; r = np.hypot(x - (c - 1) / 2, y - (c - 1) / 2) / c          # 0 = stud centre, .5 = cell edge
t = np.clip((.33 - r) / .05, 0, 1); h = np.tile(t * t * (3 - 2 * t) * c * .07, (2, 2))   # flat top, soft rim
dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / 2
v = np.dstack([-dx, dy, np.ones_like(h)]); v /= np.linalg.norm(v, axis=2, keepdims=True)  # OpenGL direction (green = up)
Image.fromarray(np.round((v * .5 + .5) * 255).astype('uint8')).save(out); print('SAVED', out, n)
