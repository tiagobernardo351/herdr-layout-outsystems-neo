"""Make the white background around Neo transparent.

Flood-fills from the image border through near-white pixels only, so white
inside the outlined suit is kept. Usage: python tools/cutout.py <in.webp> <out.png>
"""
import sys
from collections import deque
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
w, h = im.size
px = im.load()

def lum(p):
    return min(p[0], p[1], p[2])

HARD, SOFT = 242, 215  # >= HARD: background; SOFT..HARD: anti-aliased edge
seen = bytearray(w * h)
q = deque()
for x in range(w):
    q.append((x, 0)); q.append((x, h - 1))
for y in range(h):
    q.append((0, y)); q.append((w - 1, y))

edge = []
while q:
    x, y = q.popleft()
    i = y * w + x
    if seen[i]:
        continue
    seen[i] = 1
    p = px[x, y]
    l = lum(p)
    if l >= HARD:
        px[x, y] = (p[0], p[1], p[2], 0)
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx]:
                q.append((nx, ny))
    elif l >= SOFT:
        edge.append((x, y, p))

# Fade the anti-aliased fringe next to the removed background.
for x, y, p in edge:
    a = int(255 * (HARD - lum(p)) / (HARD - SOFT))
    px[x, y] = (p[0], p[1], p[2], max(0, min(255, a)))

im.save(dst)
print(f"saved {dst} {w}x{h}")
