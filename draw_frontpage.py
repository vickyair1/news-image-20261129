#!/usr/bin/env python3
"""Draw the 29 November 2026 front page: THE WORLD IN ONE IMAGE.

One deterministic render of a 1024x1024 broadsheet: masthead, a lead
panel with a drawn illustration, eleven more panels, a numbers strip,
a region tally, a timeline of the day's clock, 28 briefs and a footer
with a DATE CHECK. No network, no clock, no randomness: two runs
write identical bytes. Run: python3 draw_frontpage.py [out.png]
"""
import sys
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

from data29 import (BRIEFS, DATE_CHECK_1, DATE_CHECK_2, NUMBERS, PANELS,
                    REGIONS, SOURCES_LINE, TIMELINE)

W, H = 1024, 1024
PAPER = (251, 247, 236)
INK = (17, 17, 17)
RED = (166, 25, 46)
NAVY = (20, 36, 62)
BLUE = (29, 78, 137)
GREY = (107, 107, 107)
GOLD = (212, 175, 55)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Word-wrap text to fit width; returns lines. Never hyphenates."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, width, max_lines, what):
    """Wrap and fail loudly if the copy does not fit its box."""
    lines = wrap(draw, text, fnt, width)
    if len(lines) > max_lines:
        raise SystemExit(f"OVERFLOW in {what}: {len(lines)} lines for "
                         f"'{text}' (max {max_lines})")
    return lines


def text(draw, xy, s, fnt, fill=INK):
    draw.text(xy, s, font=fnt, fill=fill)


def chip(draw, x, y, label):
    """Small taxonomy chip: blue box, white caps text."""
    fnt = font(SANS_B, 9)
    w = int(draw.textlength(label, font=fnt)) + 10
    draw.rectangle([x, y, x + w, y + 13], fill=BLUE)
    draw.text((x + 5, y + 2), label, font=fnt, fill=WHITE)
    return w


def panel(draw, x, y, w, h, p, head_size, body_size, kick_size, max_head=2,
          max_body=4, foot_y=None):
    """One story panel: kicker, headline, body, source + chip footer."""
    text(draw, (x, y), p["kicker"], font(SANS_B, kick_size), RED)
    hy = y + kick_size + 4
    head = fit(draw, p["headline"], font(SERIF_B, head_size), w, max_head,
               f"panel {p['num']} headline")
    for i, line in enumerate(head):
        text(draw, (x, hy + i * (head_size + 2)), line,
             font(SERIF_B, head_size))
    by = hy + len(head) * (head_size + 2) + 4
    body = fit(draw, p["body"], font(SANS, body_size), w, max_body,
               f"panel {p['num']} body")
    for i, line in enumerate(body):
        text(draw, (x, by + i * (body_size + 3)), line, font(SANS, body_size))
    fy = foot_y if foot_y is not None else y + h - 14
    text(draw, (x, fy), p["source"], font(SANS, 9), GREY)
    chip(draw, x + w - 62, fy - 1, p["chip"])


def draw_lead_illustration(draw, x0, y0, w, h):
    """Spain decides: navy sky, rising sun, a ballot slip dropping
    into a ballot box, a small skyline at the base."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=NAVY)
    # sun
    cx, cy, r = x0 + w - 78, y0 + 52, 30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD)
    # skyline
    base = y0 + h - 26
    for bx, bw, bh in [(0, 44, 34), (52, 30, 52), (90, 38, 26), (136, 30, 44),
                       (174, 42, 30), (224, 30, 48), (262, 38, 28),
                       (308, 32, 40)]:
        draw.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=(13, 24, 42))
    # ballot box
    box_x, box_y, box_w, box_h = x0 + 92, base - 74, 150, 74
    draw.rectangle([box_x, box_y, box_x + box_w, box_y + box_h],
                   fill=(233, 226, 205))
    draw.rectangle([box_x, box_y, box_x + box_w, box_y + 10], fill=RED)
    # ballot slip falling into the slot, red over gold
    slip = [(x0 + 138, box_y - 52), (x0 + 196, box_y - 52),
            (x0 + 196, box_y - 6), (x0 + 138, box_y - 6)]
    draw.polygon(slip, fill=WHITE)
    draw.rectangle([x0 + 138, box_y - 52, x0 + 196, box_y - 36], fill=RED)
    draw.rectangle([x0 + 138, box_y - 36, x0 + 196, box_y - 20], fill=GOLD)
    draw.rectangle([x0 + 138, box_y - 20, x0 + 196, box_y - 6], fill=RED)
    draw.text((x0 + 146, box_y - 48), "VOTA", font=font(SANS_B, 10), fill=INK)
    # caption
    cap = "SPAIN DECIDES"
    cw = draw.textlength(cap, font=font(SANS_B, 12))
    draw.text((x0 + (w - cw) / 2, y0 + h - 20), cap,
              font=font(SANS_B, 12), fill=WHITE)


def main(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.line([16, 10, 1008, 10], fill=INK, width=1)
    title = "THE WORLD IN ONE IMAGE"
    tw = d.textlength(title, font=font(SERIF_B, 52))
    d.text(((W - tw) / 2, 18), title, font=font(SERIF_B, 52), fill=INK)
    sub = "SUNDAY 29 NOVEMBER 2026 · No. 29 · 40 STORIES · $100 PRIZE POOL"
    sw = d.textlength(sub, font=font(SANS, 15))
    d.text(((W - sw) / 2, 78), sub, font=font(SANS, 15), fill=INK)
    d.line([16, 96, 1008, 96], fill=RED, width=3)
    d.line([16, 101, 1008, 101], fill=INK, width=1)

    # ---- lead panel ----
    lead = PANELS[0]
    text(d, (16, 108), lead["kicker"], font(SANS_B, 14), RED)
    head = fit(d, lead["headline"], font(SERIF_B, 28), 636, 2, "lead headline")
    for i, line in enumerate(head):
        text(d, (16, 130 + i * 30), line, font(SERIF_B, 28))
    by = 130 + len(head) * 30 + 6
    body = fit(d, lead["body"], font(SANS, 14), 636, 4, "lead body")
    for i, line in enumerate(body):
        text(d, (16, by + i * 17), line, font(SANS, 14))
    text(d, (16, 266), lead["source"], font(SANS, 9), GREY)
    chip(d, 16 + 636 - 62, 265, lead["chip"])
    draw_lead_illustration(d, 668, 108, 340, 172)
    d.line([16, 284, 1008, 284], fill=INK, width=1)

    # ---- top panels 2-7: 3 cols x 2 rows ----
    cols = [16, 352, 688]
    rows = [292, 428]
    for i, p in enumerate(PANELS[1:7]):
        x = cols[i % 3]
        y = rows[i // 3]
        panel(d, x, y, 320, 132, p, 15, 12, 11, foot_y=y + 118)

    # ---- lower panels 8-12: 5 narrow columns ----
    d.line([16, 556, 1008, 556], fill=INK, width=1)
    lcols = [16, 220, 424, 628, 832]
    for i, p in enumerate(PANELS[7:12]):
        panel(d, lcols[i], 564, 188, 116, p, 13, 11, 10, max_body=3,
              foot_y=564 + 102)

    # ---- numbers strip ----
    d.rectangle([16, 676, 1008, 730], fill=NAVY)
    cell = 992 / 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 16 + i * cell
        nw = d.textlength(num, font=font(SERIF_B, 24))
        d.text((cx + (cell - nw) / 2, 684), num, font=font(SERIF_B, 24),
               fill=WHITE)
        lw = d.textlength(label, font=font(SANS_B, 9))
        d.text((cx + (cell - lw) / 2, 714), label, font=font(SANS_B, 9),
               fill=(200, 205, 215))
        if i:
            d.line([cx, 682, cx, 724], fill=(70, 85, 110), width=1)

    # ---- tally + timeline ----
    text(d, (16, 740), "WHERE THE NEWS CAME FROM",
         font(SANS_B, 13))
    counts = Counter()
    for p in PANELS:
        counts[p["region"]] += 1
    for lead_in, _, region in BRIEFS:
        counts[region] += 1
    total = sum(counts[r] for r in REGIONS)
    assert total == 40, f"region tally sums to {total}, not 40"
    top = max(counts[r] for r in REGIONS)
    for i, region in enumerate(REGIONS):
        y = 762 + i * 11
        text(d, (16, y), region.upper(), font(SANS, 9))
        bw = int(300 * counts[region] / top) if counts[region] else 0
        d.rectangle([150, y + 1, 150 + bw, y + 9], fill=BLUE)
        text(d, (156 + bw, y), str(counts[region]), font(SANS_B, 9))

    text(d, (516, 740), "SUNDAY'S CLOCK — UTC", font(SANS_B, 13))
    d.line([516, 782, 1000, 782], fill=INK, width=2)
    # Labels are left-aligned at each node (columns are 96px wide and the
    # labels are kept under that, so neighbours never collide).
    xs = [526, 622, 718, 814, 910]
    for (t, what, note), x in zip(TIMELINE, xs):
        d.ellipse([x - 5, 777, x + 5, 787], fill=RED)
        tw = d.textlength(t, font=font(SANS_B, 11))
        d.text((x - tw / 2, 758), t, font=font(SANS_B, 11), fill=RED)
        d.text((x - 8, 792), what, font=font(SANS_B, 9))
        d.text((x - 8, 804), note, font=font(SANS, 9), fill=GREY)
    note = "Times as scheduled; results land after this paper went to press."
    d.text((516, 820), note, font=font(SANS, 9), fill=GREY)

    # ---- briefs ----
    text(d, (16, 842), "THE REST OF THE DAY — 28 BRIEFS", font(SANS_B, 13))
    d.line([16, 860, 1008, 860], fill=INK, width=1)
    bcols = [16, 212, 408, 604, 800]
    per_col = [6, 6, 6, 5, 5]
    idx = 0
    for c, n in enumerate(per_col):
        for r in range(n):
            lead_in, text_body, _ = BRIEFS[idx]
            idx += 1
            y = 868 + r * 21
            full = lead_in + ": " + text_body
            lines = fit(d, full, font(SANS, 10), 176, 2,
                        f"brief {idx}")
            for i, line in enumerate(lines):
                # bold the lead-in on the first line
                if i == 0:
                    lead = lead_in + ": "
                    d.text((bcols[c], y), lead, font=font(SANS_B, 10))
                    lx = d.textlength(lead, font=font(SANS_B, 10))
                    rest = line[len(lead):]
                    d.text((bcols[c] + lx, y), rest, font=font(SANS, 10))
                else:
                    d.text((bcols[c], y + 10), line, font=font(SANS, 10))

    # ---- footer ----
    for j, line in enumerate([DATE_CHECK_1, DATE_CHECK_2]):
        lines = fit(d, line, font(SANS, 9), 992, 1, f"date check {j + 1}")
        d.text((16, 995 + j * 10), lines[0], font=font(SANS, 9), fill=GREY)
    d.text((16, 1015), SOURCES_LINE, font=font(SANS, 9), fill=GREY)

    img.save(out_path, "PNG")
    print(f"wrote {out_path} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
