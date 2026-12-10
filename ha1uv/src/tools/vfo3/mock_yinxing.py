# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Tempitor. Part of Tempest, see LICENSE and NOTICE at the repository root.
"""Tempest Yinxing boot logo (fork): black screen, dark red flying wing with faint green radar returns,
dark red TEMPEST wordmark standing on a green horizon line, YINXING mirrored and fading under it.
Everything is drawn from the same cheap primitives as before (rects, the 5-glyph rectangle font, the radio's
own fonts) and baked into filled rectangles by build_logo.py.   yx_image() = picture without the version line,
yx_final(ver) = with it (what the emulated firmware must reproduce).   usage: mock_yinxing.py out.png"""
import sys
from PIL import Image, ImageDraw, ImageOps
from mock_bootlogo import G, word_w, mix, q565, F8, F20
from mock import text
from font import width

GREEN = (46, 150, 78); RED = (150, 34, 34); WING = (70, 10, 10); WING_EDGE = (110, 20, 20); SPINE = (40, 6, 6)
RING = (30, 100, 56); RING_END = (4, 14, 8); VER_COL = (44, 52, 46); VER_Y = 116
SC, GAP, WY = 0.9, 3, 48          # wordmark scale, letter gap, top y
LINE_Y = WY + 32                  # horizon line
REFL_H, REFL_K = 20, 0.6          # mirrored YINXING: rows, peak brightness
WING_PTS = [(80, 5), (124, 32), (112, 35), (103, 30), (92, 36), (80, 31), (68, 36), (57, 30), (48, 35), (36, 32)]

def word(dr, x, y, s, c):
    cx = x
    for ch in s:
        for (a, b, e, f) in G[ch]:
            for yy in range(int(b * SC), int((f + 1) * SC)):
                dr.line((cx + int(a * SC), y + yy, cx + int((e + 1) * SC) - 1, y + yy), fill=c)
        cx += int(16 * SC) + GAP

def yx_image():
    im = Image.new('RGB', (160, 128), (0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.polygon(WING_PTS, fill=WING); dr.line(WING_PTS + [WING_PTS[0]], fill=WING_EDGE); dr.line((80, 5, 80, 31), fill=SPINE)
    for i, r in enumerate((10, 17, 24)):
        dr.arc((80 - r * 2, 40 - r, 80 + r * 2, 40 + r), 200, 340, fill=mix(RING, RING_END, i / 2))
    w = word_w('TEMPEST', SC, GAP); x = 80 - w // 2
    word(dr, x, WY, 'TEMPEST', RED); dr.line((14, LINE_Y, 145, LINE_Y), fill=GREEN)
    t = Image.new('RGB', (160, 24), (0, 0, 0)); s = 'YINXING'
    tw = sum(width(F20, c) for c in s); gap = (w - tw) / (len(s) - 1); cx = float(x)
    for c in s:
        text(t, F20, int(round(cx)), 0, c, GREEN); cx += width(F20, c) + gap
    t = ImageOps.flip(t.crop((0, 0, 160, REFL_H))); px = t.load()
    for r in range(REFL_H):
        k = REFL_K * (1 - r / REFL_H)
        for xx in range(160): px[xx, r] = tuple(int(v * k) for v in px[xx, r])
    im.paste(t, (0, LINE_Y + 3))
    px = im.load()
    for y in range(128):
        for xx in range(160): px[xx, y] = q565(px[xx, y])
    return im

def yx_final(ver):
    im = yx_image(); text(im, F8, 80 - width(F8, ver) // 2, VER_Y, ver, q565(VER_COL)); return im

if __name__ == '__main__':
    yx_final('v1.1.0 (stock V1.01.14.002)').resize((640, 512), Image.NEAREST).save(sys.argv[1]); print('ok')
