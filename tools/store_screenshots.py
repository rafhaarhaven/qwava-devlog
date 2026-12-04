#!/usr/bin/env python3
"""Prepare the App Store screenshots of one release.

Usage:
    python3 -I store_screenshots.py RELEASE_FOLDER          check only, prints the report
    python3 -I store_screenshots.py RELEASE_FOLDER build    check, then write the files

RELEASE_FOLDER holds a subfolder Originals with the exports named
qwava-LANG-NN.png, qwava-LANG-ipad-NN.png, qwava-LANG-duo-NN.png and
qwava-LANG-duo-open-NN.png. The finished files are written next to Originals.
Originals is never changed. Needs Pillow.
"""
import collections
import os
import re
import sys

from PIL import Image

# device: (target size, extra file as (suffix, size) or None)
DEVICES = {
    "iphone": ((1320, 2868), ("_MediumDisplays", (1206, 2622))),
    "ipad": ((2064, 2752), None),
    "duo": ((1398, 2034), None),
    "duo-open": ((2853, 2007), None),
}
NAME = re.compile(r"^qwava-([a-z]{2})-(?:(ipad|duo-open|duo)-)?(\d{2})\.png$", re.I)
MAX_EXTRA = 1  # Illustrator adds one pixel when the artboard is not on whole pixels


def edge_band(im):
    """Rows at the bottom or columns at the right that are one flat grey, the canvas showing through."""
    rgb = im.convert("RGB")
    w, h = rgb.size
    px = rgb.load()

    def flat_grey(points):
        first = points[0]
        return max(first) - min(first) < 6 and all(p == first for p in points)

    rows = 0
    for y in range(h - 1, h - 40, -1):
        if flat_grey([px[x, y] for x in (3, w // 5, w // 2, 4 * w // 5, w - 4)]):
            rows += 1
        else:
            break
    cols = 0
    for x in range(w - 1, w - 40, -1):
        if flat_grey([px[x, y] for y in (3, h // 5, h // 2, 4 * h // 5, h - 4)]):
            cols += 1
        else:
            break
    return rows, cols


def check(folder):
    src = os.path.join(folder, "Originals")
    blockers, notes, jobs = [], [], []
    sets = collections.defaultdict(set)
    for name in sorted(os.listdir(src)):
        if not name.lower().endswith(".png"):
            continue
        m = NAME.match(name)
        if not m:
            blockers.append(f"{name}: the name does not follow qwava-LANG-NN.png, so I cannot tell which screen it is")
            continue
        lang, device, number = m.group(1).upper(), (m.group(2) or "iphone").lower(), int(m.group(3))
        size, extra = DEVICES[device]
        im = Image.open(os.path.join(src, name))
        dw, dh = im.size[0] - size[0], im.size[1] - size[1]
        if not (0 <= dw <= MAX_EXTRA and 0 <= dh <= MAX_EXTRA):
            blockers.append(f"{name}: is {im.size[0]} x {im.size[1]}, expected {size[0]} x {size[1]}")
            continue
        if "A" in im.getbands() and im.getchannel("A").getextrema()[0] < 255:
            blockers.append(f"{name}: has real transparency, the App Store rejects it")
            continue
        rows, cols = edge_band(im)
        if rows > 1 or cols > 1:
            blockers.append(f"{name}: flat grey band at the edge ({rows} rows at the bottom, {cols} columns at the right), the artboard is off the artwork")
        sets[device].add((lang, number))
        jobs.append((name, size, extra))

    langs = sorted({lang for group in sets.values() for lang, _ in group})
    for device, group in sets.items():
        numbers = {n for _, n in group}
        for lang in langs:
            missing = [n for n in range(1, max(numbers) + 1) if (lang, n) not in group]
            if missing:
                blockers.append(f"{lang} {device}: screen {', '.join(f'{n:02d}' for n in missing)} missing")
        notes.append(f"{device}: {len(numbers)} screens in {', '.join(langs)}")
    return blockers, notes, jobs


def build(folder, jobs):
    src = os.path.join(folder, "Originals")
    written = 0
    for name, size, extra in jobs:
        im = Image.open(os.path.join(src, name))
        icc = im.info.get("icc_profile")
        keep = {"icc_profile": icc} if icc else {}
        im = im.convert("RGB").crop((0, 0, size[0], size[1]))
        im.save(os.path.join(folder, name), compress_level=6, **keep)
        written += 1
        if extra:
            suffix, small = extra
            im.resize(small, Image.LANCZOS).save(os.path.join(folder, name[:-4] + suffix + ".png"), compress_level=6, **keep)
            written += 1
    return written


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    blockers, notes, jobs = check(folder)
    print("SET")
    for line in notes:
        print("  " + line)
    print(f"BLOCKERS: {len(blockers)}")
    for line in blockers:
        print("  " + line)
    if len(sys.argv) > 2 and sys.argv[2] == "build":
        if blockers:
            sys.exit("Nothing written. Report the blockers to Raf first.")
        print(f"WRITTEN: {build(folder, jobs)} files")


if __name__ == "__main__":
    main()
