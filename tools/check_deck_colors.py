"""Checks the deck colors in a decks.csv export against the agreed rules.
Run: python3 -I tools/check_deck_colors.py decks.csv
The rules are in DECK_COPY_RULES.md, section "Deck colors"."""
import csv, sys, math, colorsys, itertools

FRONT, BACK, OUT = "card_background_color", "explanation_background_color", "card_outline_color"

def rgb(h): return tuple(int(h.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def lum(h):
    r, g, b = map(lin, rgb(h)); return 0.2126*r + 0.7152*g + 0.0722*b
def contrast(h): return 1.05 / (lum(h) + 0.05)
def sat(h): return colorsys.rgb_to_hsv(*[x/255 for x in rgb(h)])[1] * 100
def lab(h):
    r, g, b = map(lin, rgb(h))
    X, Y, Z = (0.4124564*r+0.3575761*g+0.1804375*b, 0.2126729*r+0.7151522*g+0.0721750*b, 0.0193339*r+0.1191920*g+0.9503041*b)
    f = lambda t: t ** (1/3) if t > 0.008856 else 7.787*t + 16/116
    x, y, z = f(X/0.95047), f(Y), f(Z/1.08883)
    return 116*y - 16, 500*(x - y), 200*(y - z)
def strength(h): return math.hypot(*lab(h)[1:])
def hue(h): return math.degrees(math.atan2(lab(h)[2], lab(h)[1])) % 360
def light_limit(h):  # the lightest a front may be: weak 5.4, warm 4.8, cool 5.2
    if strength(h) < 20: return 5.4
    return 4.8 if 20 <= hue(h) <= 110 else 5.2
def distance(p, q):  # CIEDE2000
    L1, a1, b1 = lab(p); L2, a2, b2 = lab(q)
    Cb = (math.hypot(a1, b1) + math.hypot(a2, b2)) / 2
    G = 0.5 * (1 - math.sqrt(Cb**7 / (Cb**7 + 25**7)))
    a1, a2 = a1*(1+G), a2*(1+G)
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2)
    h1, h2 = math.degrees(math.atan2(b1, a1)) % 360, math.degrees(math.atan2(b2, a2)) % 360
    dh = (h2 - h1 + 180) % 360 - 180
    hb = (h1 + dh/2) % 360
    dH = 2 * math.sqrt(C1*C2) * math.sin(math.radians(dh/2))
    Lb, Cm, r = (L1+L2)/2, (C1+C2)/2, math.radians
    T = 1 - .17*math.cos(r(hb-30)) + .24*math.cos(r(2*hb)) + .32*math.cos(r(3*hb+6)) - .2*math.cos(r(4*hb-63))
    Sl = 1 + .015*(Lb-50)**2 / math.sqrt(20 + (Lb-50)**2); Sc = 1 + .045*Cm; Sh = 1 + .015*Cm*T
    Rt = -math.sin(r(60*math.exp(-((hb-275)/25)**2))) * 2 * math.sqrt(Cm**7 / (Cm**7 + 25**7))
    x, y, z = (L2-L1)/Sl, (C2-C1)/Sc, dH/Sh
    return math.sqrt(x*x + y*y + z*z + Rt*y*z)

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
F = {r["number"]: r[FRONT] for r in rows}
print(len(rows), "decks")
print("\nAll fronts, lightest first: contrast, saturation, strength, light limit")
for r in sorted(rows, key=lambda r: contrast(r[FRONT])):
    h = r[FRONT]; c, s, v = contrast(h), sat(h), strength(h); note = []
    lim = light_limit(h)
    if not lim - 0.05 <= c <= 9.55: note.append(f"LIGHT OUTSIDE {lim} to 9.5")
    elif c > 8.05: note.append("darker than 8")
    if not 29.5 <= s <= 70.5: note.append("SATURATION OUTSIDE 30 to 70")
    if v > 55.5: note.append("STRENGTH OVER 55")
    print(f'{r["number"]} {r["title"]:<20} {h.upper()}  {c:4.1f}  {s:3.0f}  {v:3.0f}  {lim}  {", ".join(note)}')
print("\nBack: share of black against the front, rule 22 to 32 percent")
bad = [(r["number"], round(k)) for r in rows for k in [100*(1 - sum(rgb(r[BACK]))/sum(rgb(r[FRONT])))] if not 21.5 <= k <= 32.5]
print(bad or "all inside")
print("Outline: steps in L* above the front, rule 18 to 22")
bad = [(r["number"], round(d, 1)) for r in rows for d in [lab(r[OUT])[0] - lab(r[FRONT])[0]] if not 17.95 <= d <= 22.05]
print(bad or "all inside")
print("\nPairs of fronts closer than 6 (below 4 is almost the same)")
for d, a, b in sorted((distance(F[a], F[b]), a, b) for a, b in itertools.combinations(F, 2)):
    if d < 6: print(f"{d:.1f}  {a} {b}")
