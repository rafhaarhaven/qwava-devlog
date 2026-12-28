"""Check the two text colors of every deck against "Deck colors" in DECK_COPY_RULES.md.

Subtitle (subtitle_color) sits on the front, spot (explanation_spot_color) on the back.

All decks:     python3 -I tools/check_text_colors.py decks.csv
One new pair:  python3 -I tools/check_text_colors.py decks.csv "#10" "#F5FFFD" "#A8EBDF"
"""
import csv, math, sys, colorsys
def rgb(h): h = h.lstrip('#'); return [int(h[i:i+2], 16) for i in (0, 2, 4)]
def lin(c): c /= 255; return c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4
def light(h): r, g, b = map(lin, rgb(h)); return .2126*r + .7152*g + .0722*b
def contrast(a, b): x, y = sorted((light(a), light(b)), reverse=True); return (x+.05)/(y+.05)
def lab(h):
    r, g, b = map(lin, rgb(h))
    X = (.4124564*r+.3575761*g+.1804375*b)/.95047; Y = .2126729*r+.7151522*g+.072175*b; Z = (.0193339*r+.119192*g+.9503041*b)/1.08883
    f = lambda t: t**(1/3) if t > .008856 else 7.787*t+16/116
    return 116*f(Y)-16, 500*(f(X)-f(Y)), 200*(f(Y)-f(Z))
def strength(h): _, a, b = lab(h); return math.hypot(a, b)
def dist(p, q):
    L1, a1, b1 = lab(p); L2, a2, b2 = lab(q)
    C = (math.hypot(a1, b1)+math.hypot(a2, b2))/2; G = .5*(1-math.sqrt(C**7/(C**7+25**7)))
    a1 *= 1+G; a2 *= 1+G; c1 = math.hypot(a1, b1); c2 = math.hypot(a2, b2)
    x = math.degrees(math.atan2(b1, a1)) % 360; y = math.degrees(math.atan2(b2, a2)) % 360
    d = y-x; d = d-360 if d > 180 else d+360 if d < -180 else d
    if c1*c2 == 0: d = 0
    dL = L2-L1; dC = c2-c1; dH = 2*math.sqrt(c1*c2)*math.sin(math.radians(d/2)); L = (L1+L2)/2; C = (c1+c2)/2
    h = x+y if c1*c2 == 0 else (x+y)/2 if abs(x-y) <= 180 else (x+y+360)/2 if x+y < 360 else (x+y-360)/2
    co = lambda t: math.cos(math.radians(t))
    T = 1-.17*co(h-30)+.24*co(2*h)+.32*co(3*h+6)-.2*co(4*h-63)
    SL = 1+.015*(L-50)**2/math.sqrt(20+(L-50)**2); SC = 1+.045*C; SH = 1+.015*C*T
    R = -math.sin(math.radians(60*math.exp(-((h-275)/25)**2)))*2*math.sqrt(C**7/(C**7+25**7))
    return math.sqrt((dL/SL)**2+(dC/SC)**2+(dH/SH)**2+R*dC/SC*dH/SH)
def palest_with_color(front, hue, floor=4.5):
    "the most colorful tint of a hue (0 to 360) that still passes the floor on this front"
    for s in range(100, -1, -1):
        c = '#%02X%02X%02X' % tuple(round(v*255) for v in colorsys.hsv_to_rgb(hue/360, s/100, 1))
        if contrast(c, front) >= floor: return c
FIELDS = ('subtitle_color', 'explanation_spot_color', 'card_background_color', 'explanation_background_color')
def problems(s, p, f, b):
    w = []
    if contrast(s, f) < 4.5: w.append('subtitle fails AA')
    if contrast(p, b) < 5.55: w.append('spot below 5.6')
    if contrast(p, b) > 8: w.append('spot above 8')
    if strength(p) > 30.5: w.append('spot too strong')
    if strength(p) < 8: w.append('spot almost white')
    if s.lower() == p.lower(): w.append('same color twice')
    elif lab(s)[0] <= lab(p)[0]: w.append('subtitle darker than spot')
    return w
def line(r, s, p, f, b):
    return '%s %s  subtitle %s %.1f  spot %s %.1f  strength %.0f  %s' % (r['number'], r['title'], s, contrast(s, f), p, contrast(p, b), strength(p), ', '.join(problems(s, p, f, b)) or 'ok')
if __name__ == '__main__':
    rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
    if len(sys.argv) == 5:
        r = next(x for x in rows if x['number'] == sys.argv[2]); s, p = sys.argv[3:5]; f, b = r[FIELDS[2]], r[FIELDS[3]]
        print(line(r, s, p, f, b)); print('\nDecks with the closest fronts: distance of front, subtitle, spot')
        for d, q in sorted(((dist(f, q[FIELDS[2]]), q) for q in rows if q is not r), key=lambda x: x[0])[:6]:
            print('%s %s  %.1f  %.1f  %.1f' % (q['number'], q['title'], d, dist(s, q[FIELDS[0]]), dist(p, q[FIELDS[1]])))
    else:
        bad = [r for r in rows if problems(*(r[k] for k in FIELDS))]
        for r in bad: print(line(r, *(r[k] for k in FIELDS)))
        print(len(rows), 'decks,', len(bad), 'to fix')
        print('\nSimilar fronts (below 8) with similar spots (below 6): distance of front, subtitle, spot')
        for i, r in enumerate(rows):
            for q in rows[i+1:]:
                a, c, e = (dist(r[k], q[k]) for k in (FIELDS[2], FIELDS[0], FIELDS[1]))
                if a < 8 and e < 6: print('%s %s  %.1f  %.1f  %.1f' % (r['number'], q['number'], a, c, e))
