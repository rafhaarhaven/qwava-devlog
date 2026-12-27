"""Draws all decks as pure color fields in one continuous order: similar fronts sit next to each other.

Run: python3 -I tools/deck_colors_order.py decks.csv order.png
Each field: number, title, front hex; the strip below is the back color with the two nearest decks (bold when closer than 6).
The order is the shortest path through all fronts (CIEDE2000), so hue, light and saturation all count. No groups, no breaks.
Needs Pillow."""
import csv, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_text_colors import dist, lab
from PIL import Image, ImageDraw, ImageFont

FRONT, BACK, START = 'card_background_color', 'explanation_background_color', '#04'
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
N = len(rows)
D = [[dist(a[FRONT], b[FRONT]) for b in rows] for a in rows]
P = [[v**1.7 for v in r] for r in D]  # punishes big jumps
hue = lambda i: math.degrees(math.atan2(*lab(rows[i][FRONT])[:0:-1])) % 360
cost = lambda t: sum(P[t[i]][t[i+1]] for i in range(N-1))

def improve(t):
    again = True
    while again:
        again = False
        for i in range(1, N-1):
            for j in range(i+1, N):
                u = t[:i] + t[i:j+1][::-1] + t[j+1:]
                end = P[t[j]][t[j+1]] if j+1 < N else 0
                new = P[t[i]][t[j+1]] if j+1 < N else 0
                if P[t[i-1]][t[j]] + new < P[t[i-1]][t[i]] + end - 1e-9: t = u; again = True
        for size in (1, 2, 3):
            for i in range(1, N-size+1):
                seg, rest, best = t[i:i+size], t[:i] + t[i+size:], None
                for k in range(1, len(rest)+1):
                    for s in (seg, seg[::-1]):
                        x = P[rest[k-1]][s[0]]
                        if k < len(rest): x += P[s[-1]][rest[k]] - P[rest[k-1]][rest[k]]
                        if best is None or x < best[0]: best = (x, rest[:k] + s + rest[k:])
                if cost(best[1]) < cost(t) - 1e-9: t = best[1]; again = True
    return t

random.seed(3)
first = next((i for i, r in enumerate(rows) if r['number'] == START), 0)
path = improve([first] + sorted((i for i in range(N) if i != first), key=lambda i: (hue(i)-hue(first)) % 360))
for _ in range(45):
    a, b, c = sorted(random.sample(range(1, N), 3))
    t = improve(path[:a] + path[b:c] + path[a:b] + path[c:])
    if cost(t) < cost(path) - 1e-9: path = t
steps = [D[path[i]][path[i+1]] for i in range(N-1)]
print('step to the next deck: mean %.1f, largest %.1f' % (sum(steps)/len(steps), max(steps)))
print(' '.join(rows[i]['number'] for i in path))

def font(name, size):
    try: return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % name, size)
    except OSError: return ImageFont.load_default(size)
W, H, S, G, M = 300, 250, 72, 16, 44
lines = math.ceil(N/10)
im = Image.new('RGB', (2*M + 10*W + 9*G, 2*M + lines*(H+G) - G), '#111113')
mask = Image.new('L', (W*3, H*3), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, W*3-1, H*3-1), 54, fill=255)
mask = mask.resize((W, H), Image.LANCZOS)
for n, i in enumerate(path):
    r = rows[i]; c = Image.new('RGB', (W, H), r[FRONT]); q = ImageDraw.Draw(c)
    q.rectangle((0, H-S, W, H), fill=r[BACK])
    q.text((18, 18), r['number'], font=font('SemiBold', 26), fill='#FFF')
    q.text((18, 56), r['title'], font=font('Medium', 23), fill='#FFF')
    q.text((18, 92), r[FRONT].upper(), font=font('Regular', 22), fill='#FFF')
    for j, k in enumerate(sorted((k for k in range(N) if k != i), key=lambda k: D[i][k])[:2]):
        near = D[i][k] < 6
        q.text((18, H-S+10+j*27), '%.1f  %s %s' % (D[i][k], rows[k]['number'], rows[k]['title']),
               font=font('Bold' if near else 'Regular', 20), fill='#FFFFFF' if near else '#D5D5D8')
    im.paste(c, (M + (n % 10)*(W+G), M + (n//10)*(H+G)), mask)
im.save(sys.argv[2])
