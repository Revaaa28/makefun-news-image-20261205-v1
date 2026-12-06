#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - Saturday 5 December 2026.

Poster for the make.fun bounty news-image-20261205, drawn with Pillow
on a 2048x2048 canvas (SCALE = 2) and downscaled to 1024x1024 with
LANCZOS, so the small print (sources, chips, WHY lines, briefs) stays
crisp at the size the judge reads. Every coordinate below is written
in final-image pixels and multiplied by the single SCALE constant.

Content: 33 sourced stories - 3 heroes, 10 more pictured cards
(13 pictured, numbered 1-13, pins on the map), 20 briefs - plus a
numbers strip, a UTC timeline and a DATE CHECK strip.
"""

import os

from PIL import Image, ImageDraw, ImageFont

SCALE = 2
W = 1024
H = 1024

FD = os.path.expanduser("~/.local/share/fonts")
F_REG = os.path.join(FD, "Inter-Regular.ttf")
F_MED = os.path.join(FD, "Inter-Medium.ttf")
F_SEMI = os.path.join(FD, "Inter-SemiBold.ttf")
F_BOLD = os.path.join(FD, "Inter-Bold.ttf")
F_XBOLD = os.path.join(FD, "Inter-ExtraBold.ttf")

NAVY = (10, 24, 43)
NAVY2 = (18, 38, 63)
SKYTOP = (24, 46, 78)
INK = (22, 27, 34)
PAPER = (243, 237, 221)
CARD = (255, 255, 255)
CREAM = (246, 239, 222)
RED = (176, 22, 36)
REDD = (140, 16, 28)
GOLD = (198, 148, 44)
MUTED = (94, 101, 110)
LINEC = (204, 197, 179)
FAINT = (168, 178, 192)

WARNINGS = []


def font(path, size):
    return ImageFont.truetype(path, int(round(size * SCALE)))


def X(v):
    return v * SCALE


img = Image.new("RGB", (W * SCALE, H * SCALE), PAPER)
dr = ImageDraw.Draw(img)


def rect(x, y, w, h, fill, outline=None, ow=1):
    box = [X(x), X(y), X(x + w), X(y + h)]
    if outline:
        dr.rectangle(box, fill=fill, outline=outline, width=int(ow * SCALE))
    else:
        dr.rectangle(box, fill=fill)


def rrect(x, y, w, h, r, fill, outline=None, ow=1):
    box = [X(x), X(y), X(x + w), X(y + h)]
    if outline:
        dr.rounded_rectangle(box, radius=X(r), fill=fill,
                             outline=outline, width=int(ow * SCALE))
    else:
        dr.rounded_rectangle(box, radius=X(r), fill=fill)


def ellipse(x, y, w, h, fill, outline=None, ow=1):
    box = [X(x), X(y), X(x + w), X(y + h)]
    if outline:
        dr.ellipse(box, fill=fill, outline=outline, width=int(ow * SCALE))
    else:
        dr.ellipse(box, fill=fill)


def line(pts, fill, w=1):
    dr.line([(X(a), X(b)) for a, b in pts], fill=fill,
            width=max(1, int(round(w * SCALE))), joint="curve")


def poly(pts, fill, outline=None):
    p = [(X(a), X(b)) for a, b in pts]
    if outline:
        dr.polygon(p, fill=fill, outline=outline)
    else:
        dr.polygon(p, fill=fill)


def arc(x, y, w, h, a0, a1, fill, wd=1):
    dr.arc([X(x), X(y), X(x + w), X(y + h)], a0, a1, fill=fill,
           width=max(1, int(round(wd * SCALE))))


def tw(text, fnt):
    return dr.textlength(text, font=fnt) / SCALE


def T(x, y, text, fnt, fill, anchor="la"):
    dr.text((X(x), X(y)), text, font=fnt, fill=fill, anchor=anchor)


def T_spaced(x, y, text, fnt, fill, spacing=1.6, anchor="la"):
    """Draw letterspaced text; returns its width in final pixels."""
    total = sum(tw(c, fnt) + spacing for c in text) - spacing
    cx = x if anchor == "la" else x - total
    for c in text:
        dr.text((X(cx), X(y)), c, font=fnt, fill=fill, anchor="la")
        cx += tw(c, fnt) + spacing
    return total


def wrap(text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if tw(trial, fnt) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if tw(wd, fnt) > maxw:
                WARNINGS.append("wide word: %r (%.0f > %.0f)"
                                % (wd, tw(wd, fnt), maxw))
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def block(x, y, text, fnt, maxw, leading, fill, max_lines=None,
          label="block"):
    """Draw wrapped text; returns the y just past the last line."""
    lines = wrap(text, fnt, maxw)
    if max_lines is not None and len(lines) > max_lines:
        WARNINGS.append("%s: %d lines > %d allowed: %r"
                        % (label, len(lines), max_lines, text[:40]))
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        T(x, y + i * leading, ln, fnt, fill)
    return y + len(lines) * leading


def pill(x, y, text, fill, tfill=(255, 255, 255), fsize=8.0, pad=7,
         bold=True):
    fnt = font(F_BOLD if bold else F_SEMI, fsize)
    w = tw(text, fnt) + 2 * pad
    h = fsize + 7
    rrect(x, y, w, h, h / 2, fill)
    T(x + pad, y + 2.6, text, fnt, tfill)
    return w


def chip(x_right, y, text, fill=NAVY):
    fnt = font(F_BOLD, 7.2)
    w = tw(text, fnt) + 12
    rrect(x_right - w, y, w, 13.5, 3, fill)
    T(x_right - w + 6, y + 2.4, text, fnt, (255, 255, 255))
    return w


def numbadge(cx, cy, n, r=12.5, fsize=12):
    ellipse(cx - r, cy - r, 2 * r, 2 * r, RED)
    T(cx, cy - fsize * 0.62, str(n), font(F_XBOLD, fsize),
      (255, 255, 255), anchor="ma")


# ---------------------------------------------------------------- scenes
def scene_ukraine(x, y, w, h):
    rect(x, y, w, h, (13, 26, 48))
    rect(x, y + h * 0.45, w, h * 0.55, (20, 42, 70))
    # stars
    for sx, sy in [(0.08, 0.16), (0.3, 0.1), (0.55, 0.2), (0.78, 0.12),
                   (0.9, 0.3), (0.42, 0.3), (0.66, 0.36)]:
        ellipse(x + sx * w - 1.2, y + sy * h - 1.2, 2.4, 2.4,
                (210, 222, 240))
    # tracer arcs rising to interception bursts
    for i, fx in enumerate([0.16, 0.3, 0.46, 0.62]):
        bx, by = x + fx * w, y + h * 0.98
        ex, ey = x + (fx + 0.13) * w, y + h * (0.34 + 0.07 * i)
        arc(min(bx, ex) - 6, min(by, ey) - 26, abs(ex - bx) + 44,
            abs(ey - by) + 40, 250, 330, GOLD, 1.6)
        for a in range(6):
            import math
            ang = a * 1.047
            line([(ex, ey), (ex + 7 * math.cos(ang), ey + 7 * math.sin(ang))],
                 (255, 205, 90), 1.4)
    # drones (dark silhouettes with rotor ticks)
    for dx, dy, s in [(0.2, 0.3, 1.0), (0.52, 0.2, 0.8), (0.74, 0.42, 1.1),
                      (0.86, 0.18, 0.7)]:
        cx, cy = x + dx * w, y + dy * h
        ellipse(cx - 6 * s, cy - 2.2 * s, 12 * s, 4.4 * s, (6, 10, 16))
        for rx in (-7, 7):
            line([(cx + rx * s, cy - 4 * s), (cx + rx * s, cy - 1 * s)],
                 (6, 10, 16), 1.6)
    # dam silhouette + water
    dy0 = y + h * 0.78
    poly([(x, y + h), (x, dy0 + 8), (x + w * 0.34, dy0),
          (x + w * 0.66, dy0), (x + w, dy0 + 8), (x + w, y + h)],
         (8, 14, 24))
    for gx in (0.38, 0.47, 0.56):
        line([(x + gx * w, dy0 + 1), (x + gx * w, y + h)], (40, 70, 100), 2)
    for wy in (0.86, 0.93):
        line([(x + 4, y + wy * h), (x + w - 4, y + wy * h)],
             (52, 96, 128), 1.2)


def scene_hood(x, y, w, h):
    rect(x, y, w, h, (30, 34, 58))
    rect(x, y + h * 0.34, w, h * 0.3, (94, 52, 58))
    rect(x, y + h * 0.62, w, h * 0.38, (52, 30, 34))
    ellipse(x + w * 0.72, y + h * 0.4, 26, 26, (226, 150, 84))
    # fort wall + tower silhouettes
    base = y + h * 0.86
    rect(x, base, w, h * 0.14, (10, 10, 14))
    rect(x + w * 0.08, base - 16, w * 0.3, 16, (10, 10, 14))
    for mx in range(5):
        rect(x + w * 0.08 + 6 + mx * (w * 0.3 / 5), base - 21, 5, 5,
             (10, 10, 14))
    rect(x + w * 0.6, base - 30, 13, 30, (10, 10, 14))
    poly([(x + w * 0.6, base - 30), (x + w * 0.6 + 6.5, base - 38),
          (x + w * 0.6 + 13, base - 30)], (10, 10, 14))
    # flag pole + flag
    px = x + w * 0.47
    line([(px, base), (px, y + h * 0.14)], (12, 12, 16), 2)
    poly([(px, y + h * 0.14), (px + 22, y + h * 0.14 + 4),
          (px, y + h * 0.14 + 9)], REDD)


def scene_gambia(x, y, w, h):
    rect(x, y, w, h, (238, 226, 196))
    rect(x, y + h * 0.7, w, h * 0.3, (214, 190, 148))
    # sun
    ellipse(x + w * 0.8, y + h * 0.1, 20, 20, (232, 178, 84))
    # ballot drum: cylinder in Gambia stripes (red/blue/green)
    dx, dw = x + w * 0.4, w * 0.2
    dtop, dbot = y + h * 0.3, y + h * 0.92
    rect(dx, dtop, dw, dbot - dtop, (198, 178, 140))
    rect(dx, dtop, dw, (dbot - dtop) * 0.3, (176, 30, 44))
    rect(dx, dtop + (dbot - dtop) * 0.36, dw, (dbot - dtop) * 0.26,
         (38, 64, 140))
    rect(dx, dtop + (dbot - dtop) * 0.68, dw, (dbot - dtop) * 0.32,
         (28, 110, 60))
    ellipse(dx, dtop - 4, dw, 9, (222, 200, 158))
    ellipse(dx + dw * 0.36, dtop - 2.5, dw * 0.28, 6, (60, 44, 30))
    # hand + marble dropping in
    hx, hy = dx + dw * 0.5, y + h * 0.08
    ellipse(hx - 3, hy + 10, 6.5, 6.5, (245, 245, 245), outline=(90, 70, 40))
    poly([(hx - 12, hy - 4), (hx + 13, hy - 4), (hx + 8, hy + 12),
          (hx - 6, hy + 12)], (96, 62, 38))
    # crowd dots
    for i, fx in enumerate([0.06, 0.14, 0.22, 0.68, 0.78, 0.88]):
        cx = x + fx * w
        ellipse(cx - 3.4, y + h * 0.74, 6.8, 6.8, (70, 52, 36))
        rect(cx - 4.4, y + h * 0.74 + 7, 8.8, 9, (70, 52, 36))


def scene_f1(x, y, w, h):
    rect(x, y, w, h, (12, 22, 42))
    for fx in (0.14, 0.5, 0.86):
        poly([(x + fx * w - 2, y + 2), (x + fx * w + 2, y + 2),
              (x + fx * w + 13, y + h * 0.62), (x + fx * w - 13, y + h * 0.62)],
             (58, 74, 96))
        ellipse(x + fx * w - 3, y + 1, 6, 4, (240, 244, 250))
    # track sweep
    arc(x - w * 0.2, y + h * 0.3, w * 1.5, h * 1.5, 20, 90, (150, 160, 175), 7)
    arc(x - w * 0.2, y + h * 0.3, w * 1.5, h * 1.5, 20, 90, RED, 1.4)
    # simple F1 car silhouette
    cx, cy = x + w * 0.52, y + h * 0.66
    poly([(cx - 30, cy + 6), (cx - 26, cy - 2), (cx - 10, cy - 4),
          (cx - 4, cy - 10), (cx + 8, cy - 10), (cx + 14, cy - 3),
          (cx + 30, cy + 2), (cx + 31, cy + 6)], (8, 10, 14))
    rect(cx + 16, cy - 12, 15, 3.4, (8, 10, 14))
    ellipse(cx - 24, cy + 3, 10, 10, (4, 5, 7))
    ellipse(cx + 15, cy + 3, 10, 10, (4, 5, 7))


def scene_stadium(x, y, w, h, sky, turf, trim):
    rect(x, y, w, h, sky)
    arc(x + 6, y + h * 0.16, w - 12, h * 1.15, 180, 360, trim, 2.4)
    arc(x + 16, y + h * 0.3, w - 32, h * 1.0, 180, 360, trim, 1.2)
    rect(x, y + h * 0.68, w, h * 0.32, turf)
    line([(x + w * 0.5, y + h * 0.68), (x + w * 0.5, y + h)], (235, 240, 235), 1.2)
    ellipse(x + w * 0.44, y + h * 0.76, w * 0.12, h * 0.16, None or turf)
    ellipse(x + w * 0.485, y + h * 0.8, 5, 5, (250, 250, 250))


def scene_cricket(x, y, w, h):
    rect(x, y, w, h, (24, 84, 44))
    rect(x, y + h * 0.55, w, h * 0.45, (34, 110, 56))
    rect(x + w * 0.42, y + h * 0.3, w * 0.16, h * 0.7, (206, 188, 140))
    for sx in (0.45, 0.5, 0.55):
        line([(x + sx * w, y + h * 0.34), (x + sx * w, y + h * 0.52)],
             (240, 238, 220), 1.6)
    line([(x + w * 0.68, y + h * 0.2), (x + w * 0.6, y + h * 0.62)],
         (150, 104, 52), 3)
    ellipse(x + w * 0.3, y + h * 0.3, 6, 6, (196, 30, 44))


def scene_tents(x, y, w, h):
    rect(x, y, w, h, (104, 116, 128))
    for rx in range(0, int(w), 9):
        line([(x + rx, y + 2), (x + rx - 3, y + 9)], (170, 184, 198), 1)
    rect(x, y + h * 0.62, w, h * 0.38, (70, 84, 96))
    for i, fx in enumerate([0.05, 0.3, 0.55, 0.78]):
        bx, by = x + fx * w, y + h * 0.86
        poly([(bx, by), (bx + 11, by - 13), (bx + 22, by)], (196, 188, 168))
        poly([(bx + 8, by), (bx + 11, by - 8), (bx + 14, by)], (90, 84, 70))
    for fx in (0.16, 0.44, 0.68, 0.9):
        ellipse(x + fx * w, y + h * 0.9, 16, 3.6, (96, 130, 158))


def scene_cannon(x, y, w, h):
    rect(x, y, w, h, (30, 74, 104))
    rect(x, y + h * 0.6, w, h * 0.4, (22, 56, 84))
    for wy in (0.7, 0.84):
        line([(x + 3, y + wy * h), (x + w - 3, y + wy * h)], (60, 104, 138), 1.1)
    # grey ship left, white vessel right
    sx, sy = x + w * 0.1, y + h * 0.58
    poly([(sx, sy), (sx + 34, sy), (sx + 29, sy + 6), (sx + 4, sy + 6)], (52, 60, 68))
    rect(sx + 12, sy - 7, 12, 7, (52, 60, 68))
    tx, ty = x + w * 0.72, y + h * 0.58
    poly([(tx, ty), (tx + 30, ty), (tx + 25, ty + 6), (tx + 4, ty + 6)], (226, 230, 234))
    rect(tx + 9, ty - 6, 11, 6, (226, 230, 234))
    # spray arc from grey ship toward the white one
    for i in range(9):
        t = i / 8
        px = sx + 34 + t * (tx - sx - 36)
        py = sy - 4 - 13 * (t * (1 - t)) * 2 + t * 4
        ellipse(px - 1.3, py - 1.3, 2.6, 2.6, (235, 244, 250))


def scene_mine(x, y, w, h):
    rect(x, y, w, h, (226, 200, 164))
    poly([(x, y + h), (x + w * 0.3, y + h * 0.22), (x + w * 0.52, y + h)],
         (168, 128, 88))
    poly([(x + w * 0.34, y + h), (x + w * 0.62, y + h * 0.34),
          (x + w * 0.86, y + h)], (146, 108, 72))
    rect(x, y + h * 0.8, w, h * 0.2, (120, 92, 58))
    # haul truck
    tx, ty = x + w * 0.56, y + h * 0.6
    poly([(tx, ty), (tx + 20, ty), (tx + 17, ty + 7), (tx + 2, ty + 7)], (196, 148, 40))
    rect(tx + 20, ty + 3, 7, 6, (90, 84, 70))
    ellipse(tx + 3, ty + 7, 6, 6, (30, 28, 24))
    ellipse(tx + 16, ty + 7, 6, 6, (30, 28, 24))
    for dx in (0.12, 0.2, 0.86):
        ellipse(x + dx * w, y + h * 0.66, 7, 4, (206, 182, 140))


def scene_tunnel(x, y, w, h):
    rect(x, y, w, h, (96, 102, 92))
    poly([(x, y + h), (x + w * 0.24, y + h * 0.12), (x + w * 0.6, y + h * 0.2),
          (x + w, y + h * 0.55), (x + w, y + h)], (74, 80, 70))
    # tunnel mouth
    arc(x + w * 0.34, y + h * 0.3, w * 0.32, h * 0.95, 180, 360, (16, 16, 18), 3)
    rect(x + w * 0.34, y + h * 0.62, w * 0.32, h * 0.38, (16, 16, 18))
    # flames + smoke
    for fx, fs in [(0.44, 1.0), (0.52, 1.3), (0.6, 0.9)]:
        bx = x + fx * w
        poly([(bx - 4 * fs, y + h * 0.94), (bx, y + h * (0.94 - 0.3 * fs)),
              (bx + 4 * fs, y + h * 0.94)], (226, 110, 30))
        poly([(bx - 2 * fs, y + h * 0.94), (bx, y + h * (0.94 - 0.18 * fs)),
              (bx + 2 * fs, y + h * 0.94)], (246, 178, 60))
    for sx, sy, sr in [(0.42, 0.3, 6), (0.52, 0.2, 8), (0.62, 0.3, 5)]:
        ellipse(x + sx * w - sr, y + sy * h - sr, 2 * sr, 2 * sr, (120, 120, 118))


# ---------------------------------------------------------------- masthead
rect(0, 0, W, 124, NAVY)
rect(0, 120, W, 4, RED)
T_spaced(28, 13, "THE WORLD IN ONE DAY", font(F_XBOLD, 19),
         (255, 255, 255), 2.2)
T(996, 16, "33 STORIES · 13 PICTURED · ALL TIMES UTC",
  font(F_SEMI, 9), FAINT, anchor="ra")
T(28, 36, "Saturday 5 December 2026", font(F_XBOLD, 46), (255, 255, 255))
T(28, 95, "Ukraine stops 25 cruise missiles in one night · the US Army's "
          "first execution since 1961 · Gambia votes with marbles, "
          "no winner yet", font(F_SEMI, 11.5), (198, 214, 236))

# ---------------------------------------------------------------- numbers
rect(0, 124, W, 56, CREAM)
rect(0, 178, W, 2, LINEC)
T(28, 133, "SATURDAY", font(F_XBOLD, 12.5), RED)
T(28, 150, "IN NUMBERS", font(F_XBOLD, 12.5), RED)
STATS = [
    ("123", "1", "drones launched at Ukraine overnight; 92 downed"),
    ("1961", "2", "the year of the last US military execution"),
    ("1,146,474", "3", "registered voters in Gambia's marble ballot"),
    ("1:23.956", "4", "Hadjar's maiden pole lap at Yas Marina"),
    ("22,000", "9", "tents flooded in Gaza's winter storm"),
    ("26", "12", "killed in the Fujian tunnel fire"),
]
sx = 128
for num, sup, cap in STATS:
    fnt = font(F_XBOLD, 21)
    T(sx, 131, num, fnt, INK)
    T(sx + tw(num, fnt) + 2, 131, sup, font(F_XBOLD, 11), RED)
    block(sx, 158, cap, font(F_REG, 7.6), 138, 9.6, MUTED, max_lines=2,
          label="stat:" + num)
    sx += 148

# ---------------------------------------------------------------- heroes
def hero(x, y, w, h, n, scene, tag, kicker, headline, body, why,
         sources, chiptext, chipfill=NAVY):
    rect(x, y, w, h, CARD, outline=LINEC, ow=1)
    scene(x, y, w, 78)
    numbadge(x + 17, y + 17, n)
    tw_ = tw(tag, font(F_BOLD, 8.0)) + 14
    pill(x + w - tw_ - 8, y + 8, tag, RED)
    T_spaced(x + 14, y + 84, kicker, font(F_SEMI, 8.6), RED, 1.1)
    y2 = block(x + 14, y + 96, headline, font(F_BOLD, 16.5), w - 28, 20,
               INK, max_lines=3, label="hero headline %d" % n)
    y3 = block(x + 14, y2 + 2, body, font(F_REG, 9.0), w - 28, 11.8,
               (52, 58, 66), max_lines=4, label="hero body %d" % n)
    # WHY line: red label, then the text starts beside it and wraps
    # back to the full width on the next line.
    wf = font(F_SEMI, 8.7)
    lab = "WHY IT MATTERS - "
    labw = tw(lab, font(F_BOLD, 8.7))
    wy = y3 + 3
    T(x + 14, wy, lab, font(F_BOLD, 8.7), RED)
    words = why.split()
    first, rest = "", []
    for wd in words:
        trial = wd if not first else first + " " + wd
        if tw(trial, wf) <= w - 28 - labw and not rest:
            first = trial
        else:
            rest.append(wd)
    T(x + 14 + labw, wy, first, wf, INK)
    if rest:
        block(x + 14, wy + 11.6, " ".join(rest), wf, w - 28, 11.6, INK,
              max_lines=2, label="hero why %d" % n)
    T(x + 14, y + h - 15, sources, font(F_SEMI, 8), MUTED)
    chip(x + w - 10, y + h - 17.5, chiptext, chipfill)


HY = 190
HW = 316
hero(24, HY, HW, 250, 1, scene_ukraine, "123 DRONES",
     "UKRAINE · WAR",
     "Ukraine downs 92 drones and all 25 cruise missiles in the "
     "night's vast attack",
     "The Air Force counted 123 drones - 105 of them jet-powered - "
     "plus 25 Kh-101 missiles; impacts hit 36 locations. At least 12 "
     "people died and 59 were wounded across Ukraine on Saturday, and "
     "a ballistic strike shut the road over the Kaniv dam.",
     "the month's biggest air-defence test: every cruise missile "
     "stopped, but the dam is a new front.",
     "UKRINFORM · THE GUARDIAN", "OFFICIAL")
hero(354, HY, HW, 250, 2, scene_hood, "SINCE 1961",
     "USA · MILITARY JUSTICE",
     "US Army executes Hasan by firing squad, its first military "
     "execution since 1961",
     "Nidal Hasan, 56, was pronounced dead at 1:17 p.m. CT at Fort "
     "Hood after the Supreme Court declined on Friday to intervene. "
     "He murdered 13 people at the base in 2009; the sentence was "
     "carried out under military law, not Texas law.",
     "no US service member had been executed since 1961; a "
     "14-soldier squad carried it out.",
     "AP · REUTERS", "CONFIRMED")
hero(684, HY, HW, 250, 3, scene_gambia, "1.15M VOTERS",
     "GAMBIA · ELECTION",
     "Gambians vote with marbles and drums, and the count runs on "
     "with no winner",
     "1,146,474 registered voters dropped metal marbles into "
     "coloured drums at 1,773 polling stations in 53 constituencies, "
     "with President Barrow seeking a third term against six rivals. "
     "Polls closed at 17:00 GMT; results are due Sunday.",
     "a Barrow win extends his rule to 15 years in mainland "
     "Africa's smallest state.",
     "AP · IEC VIA QTV", "REPORTED")


# ---------------------------------------------------------------- cards
def card(x, y, w, h, n, scene, tag, kicker, headline, body, sources,
         chiptext, chipfill=NAVY):
    rect(x, y, w, h, CARD, outline=LINEC, ow=1)
    scene(x, y, w, 40)
    numbadge(x + 12, y + 12, n, r=9.5, fsize=9.5)
    tw_ = tw(tag, font(F_BOLD, 6.8)) + 11
    pill(x + w - tw_ - 5, y + 5, tag, RED, fsize=6.8, pad=5.5)
    T_spaced(x + 9, y + 45, kicker, font(F_SEMI, 7.3), RED, 0.8)
    y2 = block(x + 9, y + 55, headline, font(F_BOLD, 11.3), w - 18, 13.8,
               INK, max_lines=2, label="card headline %d" % n)
    block(x + 9, y2 + 1, body, font(F_REG, 8.0), w - 18, 10.4,
          (52, 58, 66), max_lines=3, label="card body %d" % n)
    T(x + 9, y + h - 12.5, sources, font(F_SEMI, 6.9), MUTED)
    chip(x + w - 7, y + h - 15, chiptext, chipfill)


CW, CH = 187, 130
CX = [24, 221, 418, 615, 812]
CY = [448, 586]


def stadium_blue(x, y, w, h):
    scene_stadium(x, y, w, h, (16, 32, 66), (26, 92, 52), (120, 140, 170))


def stadium_red(x, y, w, h):
    scene_stadium(x, y, w, h, (52, 26, 30), (30, 96, 54), (170, 120, 110))


def stadium_gold(x, y, w, h):
    scene_stadium(x, y, w, h, (40, 36, 22), (32, 98, 56), (188, 160, 100))


def scene_pitch(x, y, w, h):
    rect(x, y, w, h, (24, 88, 46))
    rect(x, y + h * 0.5, w, h * 0.5, (30, 102, 54))
    line([(x, y + h * 0.5), (x + w, y + h * 0.5)], (230, 238, 230), 1.1)
    ellipse(x + w * 0.42, y + h * 0.32, w * 0.16, h * 0.36, None)
    dr.ellipse([X(x + w * 0.42), X(y + h * 0.32), X(x + w * 0.58),
                X(y + h * 0.68)], outline=(230, 238, 230),
               width=max(1, SCALE))
    ellipse(x + w * 0.6, y + h * 0.55, 6, 6, (250, 250, 250))
    rect(x + w * 0.04, y + h * 0.28, 3, h * 0.44, (240, 240, 240))
    rect(x + w - 7, y + h * 0.28, 3, h * 0.44, (240, 240, 240))


card(CX[0], CY[0], CW, CH, 4, scene_f1, "POLE 1:23.956",
     "ABU DHABI · FORMULA 1",
     "Hadjar's maiden pole; third place tied 456-456",
     "The only lap under 1:24, fastest in every segment. Antonelli "
     "starts 2nd, Verstappen 4th; Piastri 5th, Norris 7th.",
     "FORMULA1.COM · FIA", "REPORTED")
card(CX[1], CY[0], CW, CH, 5, scene_cricket, "WON BY 1 WICKET",
     "AUSTRALIA · CRICKET",
     "Sixers beat Scorchers by one wicket with one ball to spare",
     "Perth made 123/9; Sydney reached 124/9 in 19.5 overs. Gardner "
     "- 40 and 3/15 - was player of the match and series.",
     "ESPNCRICINFO · CRICKET AUS", "CONFIRMED")
card(CX[2], CY[0], CW, CH, 6, stadium_gold, "27-17",
     "ATLANTA · COLLEGE FOOTBALL",
     "Georgia beat Texas 27-17 to take the SEC championship",
     "Stockton hit 20 of 25 passes for 255 yards as the Bulldogs "
     "closed out the Longhorns on Championship Saturday.",
     "USA TODAY · COVERS", "CONFIRMED")
card(CX[3], CY[0], CW, CH, 7, stadium_red, "34-33",
     "ARLINGTON · BIG 12 FINAL",
     "Utah rally from 33-14 down to stun Texas Tech at the death",
     "Dampier's 5-yard pass to Parker, 3 seconds left, gave 13-0 "
     "Utah its first lead and a playoff bye; he threw for 401 yards.",
     "AP · THESCORE", "CONFIRMED")
card(CX[4], CY[0], CW, CH, 8, stadium_blue, "3-0",
     "LONDON · PREMIER LEAGUE",
     "Chelsea thrash 10-man Liverpool 3-0",
     "Caicedo headed the opener; after Barcola's red card, "
     "substitutes Emegha and Estevao finished the rout at the Bridge.",
     "REUTERS · OPTA ANALYST", "CONFIRMED")
card(CX[0], CY[1], CW, CH, 9, scene_tents, "22,000 TENTS",
     "GAZA · HUMANITARIAN",
     "Storm floods 22,000 tents in Gaza's camps",
     "Aid groups count 22,000 tents flooded or destroyed and near "
     "a million people in flood-exposed areas.",
     "AL JAZEERA · ANADOLU", "REPORTED")
card(CX[1], CY[1], CW, CH, 10, scene_cannon, "9 DAYS IN EEZ",
     "SOUTH CHINA SEA",
     "China water-cannons vessel in Manila's EEZ",
     "The ship was hit near a Philippine research vessel Manila "
     "says has sat unauthorised in its EEZ for nine days.",
     "REUTERS · PHILIPPINE CG", "REPORTED")
card(CX[2], CY[1], CW, CH, 11, scene_mine, "9 KILLED",
     "BALOCHISTAN · PAKISTAN",
     "Militants storm Barrick's Reko Diq camp in night attack",
     "Officials say 1,000+ workers were rescued, nine people "
     "killed and seven attackers dead; a claim of 56 dead is "
     "unverified.",
     "AL JAZEERA · PAKISTAN GOVT", "REPORTED")
card(CX[3], CY[1], CW, CH, 12, scene_tunnel, "26 DEAD",
     "CHINA · DISASTER",
     "Tunnel fire kills 26 as a truck burns in Fujian's Jikeng",
     "The blaze began on Friday night in the 2,400 m tunnel at "
     "Fuding; 22 died inside and four in hospital. Ten were injured.",
     "CNA · ANADOLU", "CONFIRMED")
card(CX[4], CY[1], CW, CH, 13, scene_pitch, "0-1",
     "ITALY · SERIE A",
     "Lecce stun Napoli 1-0 as McTominay's penalty is saved",
     "Geubbels scored the winner in Naples on a day Frosinone and "
     "Inter drew 4-4 after Inter trailed 4-1.",
     "AFP · THESCORE", "CONFIRMED")


# ---------------------------------------------------------------- timeline
TY = 726
T_spaced(24, TY, "TIMELINE (UTC)", font(F_BOLD, 8.6), RED, 1.0)
TL = [
    ("04:56", "Tanker struck off Fujairah; crew safe"),
    ("08:00", "Polls open across Gambia"),
    ("17:00", "Gambia polls close; count begins"),
    ("17:25", "Water cannon in the South China Sea"),
    ("19:17", "Hasan pronounced dead at Fort Hood"),
    ("21:00", "NROL-132 lifts off from Vandenberg"),
    ("22:57", "NROL-132 declared a success"),
]
tx = 118
for tm, ev in TL:
    T(tx, TY - 1, tm, font(F_XBOLD, 9.5), INK)
    block(tx, TY + 12, ev, font(F_REG, 7.6), 124, 9.4, MUTED, max_lines=2,
          label="timeline " + tm)
    tx += 129
line([(24, TY + 38), (1000, TY + 38)], LINEC, 1)

# ---------------------------------------------------------------- map
MX, MY, MW, MH = 24, 784, 372, 138
T_spaced(MX, MY - 14, "THE DAY ON THE MAP", font(F_BOLD, 8.6), RED, 1.0)
rect(MX, MY, MW, MH, (233, 226, 205), outline=LINEC, ow=1)

EURASIA = [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (0, 50),
           (3, 52), (8, 55), (10, 58), (18, 56), (21, 55), (24, 58),
           (23, 60), (26, 66), (32, 70), (45, 68), (60, 69), (75, 72),
           (95, 75), (115, 74), (135, 72), (155, 70), (172, 66),
           (178, 65), (168, 62), (158, 58), (152, 52), (142, 50),
           (140, 40), (135, 35), (130, 33), (127, 39), (122, 38),
           (120, 31), (118, 25), (110, 20), (108, 14), (105, 8),
           (103, 5), (100, 8), (98, 13), (94, 17), (91, 22), (88, 22),
           (86, 20), (80, 13), (77, 8), (75, 13), (72, 20), (69, 22),
           (65, 25), (60, 25), (56, 26), (54, 24), (51, 28), (49, 30),
           (47, 29), (43, 30), (41, 37), (44, 42), (39, 46), (33, 46),
           (29, 41), (26, 40), (23, 36), (19, 40), (15, 38), (12, 38),
           (9, 37), (3, 37), (-2, 37), (-6, 36)]
NAMER = [(-168, 66), (-142, 70), (-126, 71), (-112, 73), (-96, 79),
         (-86, 69), (-81, 73), (-76, 62), (-66, 60), (-56, 52),
         (-65, 45), (-70, 42), (-74, 39), (-76, 35), (-80, 32),
         (-81, 26), (-84, 20), (-88, 15), (-93, 15), (-97, 16),
         (-98, 22), (-104, 20), (-109, 23), (-113, 29), (-119, 34),
         (-123, 39), (-124, 46), (-131, 54), (-150, 60), (-164, 60)]
GREENL = [(-46, 60), (-32, 68), (-22, 70), (-20, 76), (-30, 80),
          (-45, 80), (-55, 76), (-58, 68), (-53, 62)]
SAMER = [(-78, 7), (-71, 11), (-63, 10), (-53, 5), (-44, -3), (-35, -8),
         (-39, -18), (-47, -25), (-57, -34), (-64, -40), (-67, -50),
         (-70, -54), (-73, -49), (-73, -39), (-71, -29), (-70, -18),
         (-75, -14), (-79, -7), (-80, -3), (-78, 1)]
AFRICA = [(-6, 35), (0, 36), (10, 37), (12, 34), (21, 32), (30, 31),
          (34, 28), (38, 21), (41, 15), (44, 11), (49, 11), (51, 12),
          (45, 5), (41, -2), (40, -10), (38, -18), (36, -23),
          (33, -27), (28, -33), (20, -35), (17, -32), (15, -27),
          (13, -18), (12, -10), (13, -1), (9, 4), (4, 6), (-3, 5),
          (-8, 5), (-13, 8), (-17, 12), (-17, 16), (-16, 21),
          (-15, 26), (-13, 29), (-10, 31)]
UK = [(-5, 50), (-3, 52), (-4, 54), (-6, 56), (-5, 58), (-3, 57),
      (-2, 54), (-1, 52), (-1, 51)]
JAPAN = [(130, 31), (133, 34), (137, 35), (140, 37), (141, 41),
         (142, 44), (140, 45), (138, 38), (135, 34), (131, 32)]
AUSTR = [(113, -22), (114, -29), (116, -34), (120, -34), (126, -32),
         (131, -32), (134, -33), (136, -35), (139, -37), (143, -38),
         (147, -38), (150, -37), (153, -31), (153, -26), (151, -20),
         (146, -19), (143, -12), (142, -15), (141, -19), (139, -23),
         (136, -25), (135, -30), (132, -11), (129, -13), (125, -14),
         (121, -17), (117, -20)]
MADAG = [(44, -16), (47, -15), (50, -18), (48, -22), (46, -25),
         (45, -24), (44, -20)]
ISLES = [(104, -1), (110, -2), (114, -3), (119, -2), (113, -7),
         (119, -8), (124, -1), (131, -3), (136, -2), (141, -3),
         (95, 5), (100, 0)]
LAND = [EURASIA, NAMER, GREENL, SAMER, AFRICA, UK, JAPAN, AUSTR, MADAG]


def map_xy(lon, lat):
    return (MX + (lon + 170) / 360 * MW, MY + (75 - lat) / 130 * MH)


def in_poly(lon, lat, poly):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and \
                (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


for gx in range(2, 96):
    for gy in range(2, 46):
        lon = -170 + gx / 95 * 360
        lat = 75 - gy / 45 * 130
        hit = any(in_poly(lon, lat, p) for p in LAND)
        if not hit:
            hit = any(abs(lon - a) < 3.4 and abs(lat - b) < 4.5
                      for a, b in ISLES)
        if hit:
            px, py = map_xy(lon, lat)
            ellipse(px - 1.1, py - 1.1, 2.2, 2.2, (122, 138, 158))

PINS = [(1, 31, 49), (2, -97.8, 31.1), (3, -15.4, 13.4), (4, 54.4, 24.4),
        (5, 151.2, -33.9), (6, -84.4, 33.7), (7, -97.1, 32.7),
        (8, -0.1, 51.5), (9, 34.3, 31.4), (10, 114, 15),
        (11, 62.5, 28.9), (12, 119.6, 26.9), (13, 14.3, 40.8)]
for n, lon, lat in PINS:
    px, py = map_xy(lon, lat)
    if n == 7:
        px, py = px + 7, py - 7
    if n == 6:
        px, py = px - 6, py - 4
    ellipse(px - 5.2, py - 5.2, 10.4, 10.4, RED)
    T(px, py - 3.6, str(n), font(F_BOLD, 6.8), (255, 255, 255),
      anchor="ma")
T(MX + 6, MY + MH - 13, "Pins match the numbered stories above.",
  font(F_REG, 7.4), (110, 104, 88))

# ---------------------------------------------------------------- also
AX = 420
T_spaced(AX, 770, "ALSO ON SATURDAY - 20 MORE STORIES, ALL SOURCED",
         font(F_BOLD, 9.6), INK, 0.8)
BRIEFS = [
    ("Zaporizhzhia tree struck by drones; 5 wounded",
     "NATIONAL POLICE"),
    ("Gaza force to enter within 30-60 days, Mladenov says", "AP"),
    ("Hezbollah vows more protests after 13 arrests", "REUTERS"),
    ("Boat sinks off Tunisia - 23 drowned, incl. 4 children",
     "REUTERS"),
    ("NROL-132 spy launch lifts off, declared a success", "SPACEX"),
    ("Somalia's electoral deadline lapses with no deal", "SAHAN"),
    ("Plateau attacks kill 30+; first reported today", "REUTERS"),
    ("Doha Forum: US-Iran mediation at a 'stalemate'", "AP"),
    ("Trump names Waltz press secretary from 1 January", "REUTERS"),
    ("Hegseth presses a $1.5 trillion defence budget", "REUTERS"),
    ("Kremlin demands Europe clarify its Ukraine position",
     "STATE MEDIA"),
    ("F2: Beganovic wins; Dunne's lead cut to 2 pts",
     "RACINGNEWS365"),
    ("Wake Forest edge Miami 34-31 for a first CFP berth", "AP"),
    ("Leverkusen 3-1 Gladbach - Schick's late hat-trick", "REUTERS"),
    ("Frosinone 4-4 Inter after Inter trailed 4-1", "AFP"),
    ("Gagan Narang to head India's Olympic body, unopposed",
     "REUTERS"),
    ("Sensex rebounds +0.52% a day after RBI's shock hike",
     "REUTERS"),
    ("Jobs-miss fallout: futures price a 9 Dec Fed hike", "REUTERS"),
    ("Chess rest day: Sindarov leads Gukesh 5.5-3.5", "CHESSBASE"),
    ("F-16 pilot rescued near Hormuz, 'in good condition'",
     "REUTERS"),
]
bf = font(F_REG, 8.4)
tf = font(F_SEMI, 7.4)
for i, (txt, tag) in enumerate(BRIEFS):
    col = 0 if i < 10 else 1
    row = i % 10
    bx = AX + col * 292
    by = 790 + row * 14.6
    tagw = tw(tag, tf)
    lines = wrap(txt, bf, 282 - tagw - 8)
    if len(lines) > 1:
        WARNINGS.append("brief wraps: %r" % txt[:40])
    T(bx, by, txt, bf, (44, 50, 58))
    T(bx + tw(txt, bf) + 6, by + 0.6, tag, tf, RED)
line([(420, 782), (1000, 782)], LINEC, 1)

# ---------------------------------------------------------------- excluded
EY = 936
rect(0, EY, W, 46, NAVY)
T(24, EY + 6, "DATE CHECK - NOT SATURDAY'S NEWS:", font(F_BOLD, 8.8),
  (255, 120, 120))
block(24, EY + 19,
      "Chess Game 10 and the Abu Dhabi race (Sun 6 Dec) · Gambia's "
      "winner (expected 6 Dec) · Ladakh counting (6 Dec) · the US "
      "jobs report itself (Fri 4 Dec - only its fallout is today's) "
      "· CHORUS launch (4 Dec) · Gaza's 20,000-tents figure (2-3 Dec) "
      "· Kyiv mall strike (3 Dec) · Nepal's declaration (3 Dec) · "
      "Copernicus +2.05 C (2 Dec) · Sudan's 'Kalogi 114 killed' - a "
      "recycled Dec 2025 story",
      font(F_REG, 8.4), 976, 11.4, (206, 218, 234), max_lines=2,
      label="excluded strip")

# ---------------------------------------------------------------- footer
T(24, 992,
  "All 33 stories happened or were first reported on Saturday "
  "5 December 2026 (any time zone); follow-ups carry their origin "
  "dates. Scenes are drawn editorial artwork, not photographs.",
  font(F_REG, 8), MUTED)
T(1000, 1008,
  "WIRES: REUTERS · AP · AFP · AL JAZEERA · ANADOLU · UKRINFORM · "
  "THE GUARDIAN", font(F_SEMI, 7.6), MUTED, anchor="ra")

# ---------------------------------------------------------------- save
out = img.resize((W, H), Image.LANCZOS)
HERE = os.path.dirname(os.path.abspath(__file__))
out.save(os.path.join(HERE, "entry.png"))
out.resize((300, 300), Image.LANCZOS).save(
    os.path.join(HERE, "proof-300px.png"))
print("saved entry.png", os.path.getsize(os.path.join(HERE, "entry.png")),
      "bytes")
print("OVERFLOW WARNINGS:", len(WARNINGS))
for wtxt in WARNINGS:
    print(" -", wtxt)
