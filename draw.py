#!/usr/bin/env python3
"""Render the front page for Sunday 6 December 2026 as a 1024x1024 PNG.

Every story on the page takes place on Sunday 6 December 2026. Anything
mentioned that happened earlier is listed with its true date in the
DATE CHECK box at the foot of the page. No network, no clock, no
randomness: the same script always writes the same bytes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 243, 232)
INK = (22, 22, 22)
SOFT = (74, 74, 74)
RULE = (22, 22, 22)
RED = (166, 28, 28)
NAVY = (22, 50, 79)
GOLD = (178, 138, 44)
SKY = (183, 214, 235)
SKY_DEEP = (120, 168, 205)
GREEN = (46, 110, 64)
CARD_BG = (255, 252, 245)
BOX_BG = (238, 232, 214)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=1.28):
    """Draw wrapped paragraph; return y just below the last line."""
    size = fnt.size
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(size * leading)
    return y


def rule(draw, x0, y, x1, w=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def kicker(draw, x, y, text, fnt):
    draw.text((x, y), text, font=fnt, fill=RED)


def source_line(draw, x, y, text, fnt):
    draw.text((x, y), text, font=fnt, fill=SOFT)


# ---------------------------------------------------------------- scenes

def scene_f1(draw, x, y, w, h):
    """Yas Marina at dusk: sky, grandstand, track, checkered flag, F1 car."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y, x + w, y + int(h * 0.42)], fill=SKY_DEEP)
    # sun, top left so it never meets the flag
    cx, cy, r = x + 44, y + 30, 20
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 196, 90))
    # grandstand
    gx, gy, gw, gh = x + 14, y + int(h * 0.30), w - 28, int(h * 0.26)
    draw.rectangle([gx, gy, gx + gw, gy + gh], fill=(235, 228, 210))
    for i in range(5):
        sx = gx + 6 + i * ((gw - 12) // 5)
        draw.rectangle([sx, gy + 5, sx + (gw - 12) // 5 - 6, gy + gh - 5],
                       fill=(200, 190, 168))
    # track
    ty = y + int(h * 0.62)
    draw.rectangle([x, ty, x + w, y + h], fill=(52, 52, 52))
    draw.line([(x, ty + 12), (x + w, ty + 12)], fill=(250, 250, 250), width=3)
    # checkered start line
    for i in range(6):
        for j in range(2):
            c = (255, 255, 255) if (i + j) % 2 == 0 else (20, 20, 20)
            draw.rectangle([x + w - 46 + i * 7, ty + 18 + j * 7,
                            x + w - 40 + i * 7, ty + 25 + j * 7], fill=c)
    # F1 car (side view, facing right)
    bx, by = x + 30, y + h - 58
    # rear wing, body, nose, halo, wheels
    draw.polygon([(bx, by - 26), (bx + 8, by - 26), (bx + 8, by - 6),
                  (bx, by - 6)], fill=RED)
    draw.polygon([(bx + 6, by - 22), (bx + 150, by - 22), (bx + 196, by - 10),
                  (bx + 196, by - 2), (bx + 6, by - 2)], fill=(176, 32, 32))
    draw.polygon([(bx + 196, by - 10), (bx + 222, by - 6), (bx + 222, by - 2),
                  (bx + 196, by - 2)], fill=(140, 20, 20))
    draw.arc([bx + 96, by - 34, bx + 138, by - 8], 180, 360, fill=INK, width=4)
    draw.ellipse([bx + 104, by - 30, bx + 122, by - 14], fill=INK)
    for wx in (bx + 22, bx + 168):
        draw.ellipse([wx - 17, by - 17, wx + 17, by + 17], fill=(15, 15, 15))
        draw.ellipse([wx - 7, by - 7, wx + 7, by + 7], fill=(210, 210, 210))
    # checkered flag above the car
    fx, fy = x + w - 96, y + 12
    draw.line([(fx, fy), (fx, fy + 46)], fill=INK, width=3)
    for i in range(4):
        for j in range(3):
            c = (255, 255, 255) if (i + j) % 2 == 0 else (20, 20, 20)
            draw.rectangle([fx + 3 + i * 11, fy + j * 11,
                            fx + 14 + i * 11, fy + 11 + j * 11], fill=c)


def scene_temple(draw, x, y, w, h):
    """Tiered temple tower (gopuram) under a morning sun."""
    draw.rectangle([x, y, x + w, y + h], fill=(250, 226, 178))
    draw.ellipse([x + w - 42, y + 8, x + w - 14, y + 36], fill=(240, 196, 90))
    cx = x + w // 2
    base = y + h - 6
    # base hall first, then the tower stacked on top of it
    hall_top = base - 12
    draw.rectangle([cx - 62, hall_top, cx + 62, base], fill=NAVY)
    draw.rectangle([cx - 62, hall_top - 6, cx + 62, hall_top],
                   fill=(200, 160, 60))
    tower_h = hall_top - 6 - y - 10
    th = max(4, tower_h // 4)
    ty = hall_top - 6
    for tw in (86, 70, 54, 38):
        draw.rectangle([cx - tw // 2, ty - th, cx + tw // 2, ty], fill=RED)
        ty -= th
    draw.polygon([(cx - 10, ty), (cx + 10, ty), (cx, ty - 10)], fill=GOLD)
    # side trees
    for tx in (x + 16, x + w - 30):
        draw.rectangle([tx + 5, y + h - 24, tx + 9, y + h - 6],
                       fill=(90, 60, 30))
        draw.ellipse([tx - 6, y + h - 40, tx + 20, y + h - 20], fill=GREEN)


def scene_chess(draw, x, y, w, h):
    """Chessboard corner with a king and a pawn."""
    draw.rectangle([x, y, x + w, y + h], fill=(233, 224, 203))
    sq = max(9, (h - 14) // 3)
    ox, oy = x + 12, y + 7
    for r in range(3):
        for c in range(4):
            fill = (240, 232, 210) if (r + c) % 2 == 0 else (44, 44, 44)
            draw.rectangle([ox + c * sq, oy + r * sq,
                            ox + (c + 1) * sq, oy + (r + 1) * sq], fill=fill)
    # match score across the middle of the strip
    score = "5.5 – 3.5"
    sf = font(SERIF_B, 26)
    sw = draw.textlength(score, font=sf)
    draw.text((x + (w - sw) / 2, y + (h - 26) / 2), score, font=sf,
              fill=NAVY)
    # white king on the right, scaled to the strip height
    kx, ky = x + w - 52, y + h - 4
    kh = h - 10
    body_top = ky - int(kh * 0.62)
    draw.polygon([(kx - 14, ky), (kx + 14, ky), (kx + 9, body_top),
                  (kx - 9, body_top)], fill=(250, 250, 250),
                 outline=INK, width=2)
    hy2 = body_top - 7
    draw.ellipse([kx - 8, hy2 - 8, kx + 8, hy2 + 8], fill=(250, 250, 250),
                 outline=INK, width=2)
    draw.line([(kx, hy2 - 17), (kx, hy2 - 8)], fill=INK, width=3)
    draw.line([(kx - 5, hy2 - 13), (kx + 5, hy2 - 13)], fill=INK, width=3)
    # black pawn
    px, py = x + w - 92, y + h - 4
    ph = int(h * 0.55)
    draw.ellipse([px - 6, py - ph + 6, px + 6, py - ph + 18], fill=INK)
    draw.polygon([(px - 11, py), (px + 11, py), (px + 5, py - ph + 16),
                  (px - 5, py - ph + 16)], fill=INK)


def scene_ballot(draw, x, y, w, h):
    """A marble dropping into a ballot drum."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 230, 240))
    cx = x + w // 2
    # drum, scaled to the strip height
    drum_top = y + h - 40
    draw.rectangle([cx - 34, drum_top + 10, cx + 34, y + h - 8], fill=NAVY)
    draw.ellipse([cx - 34, drum_top, cx + 34, drum_top + 20], fill=(38, 84, 128))
    draw.ellipse([cx - 26, drum_top + 3, cx + 26, drum_top + 17],
                 fill=(16, 40, 60))
    # marble falling in
    draw.ellipse([cx - 9, y + 6, cx + 9, y + 24], fill=RED)
    draw.ellipse([cx - 5, y + 9, cx - 1, y + 13], fill=(255, 255, 255))
    # motion dashes
    for my in (drum_top - 14, drum_top - 8):
        draw.line([(cx, my), (cx, my + 4)], fill=SOFT, width=2)
    # check mark
    draw.line([(x + 14, y + h - 30), (x + 24, y + h - 18)], fill=GREEN, width=4)
    draw.line([(x + 24, y + h - 18), (x + 44, y + h - 42)], fill=GREEN, width=4)


def scene_cricket(draw, x, y, w, h):
    """Stumps, bat and ball on a green outfield."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 224, 178))
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(120, 170, 100))
    # pitch strip
    draw.rectangle([x + w // 2 - 46, y + 6, x + w // 2 + 46, y + h - 18],
                   fill=(226, 205, 160))
    # stumps
    sx = x + w // 2 - 22
    for i in range(3):
        draw.rectangle([sx + i * 11, y + h - 40, sx + i * 11 + 6, y + h - 18],
                       fill=(240, 220, 160))
    draw.rectangle([sx, y + h - 44, sx + 28, y + h - 40], fill=(240, 220, 160))
    # bat leaning
    draw.polygon([(x + w - 52, y + 12), (x + w - 38, y + 12),
                  (x + w - 30, y + h - 34), (x + w - 46, y + h - 34)],
                 fill=(200, 160, 100))
    # red ball
    draw.ellipse([x + 26, y + 16, x + 46, y + 36], fill=RED)
    draw.arc([x + 26, y + 16, x + 46, y + 36], 200, 340, fill=(255, 255, 255),
             width=2)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    CW = W - 2 * M  # 968

    f_mast = font(SERIF_B, 58)
    f_date = font(SANS_B, 17)
    f_tag = font(SANS, 14)
    f_kick = font(SANS_B, 15)
    f_lead_h = font(SERIF_B, 44)
    f_lead_b = font(SERIF, 20)
    f_card_h = font(SERIF_B, 24)
    f_card_b = font(SERIF, 15)
    f_src = font(SANS, 13)
    f_box_t = font(SANS_B, 14)
    f_box = font(SANS, 14)
    f_foot = font(SANS, 13)

    # ---- masthead
    y = 14
    d.text((M, y), "THE SUNDAY GAZETTE", font=f_mast, fill=INK)
    y += 68
    rule(d, M, y, W - M, 3)
    y += 8
    d.text((M, y), "SUNDAY 6 DECEMBER 2026", font=f_date, fill=RED)
    tag = "One day. One page. Every story sourced."
    tw = d.textlength(tag, font=f_tag)
    d.text((W - M - tw, y + 2), tag, font=f_tag, fill=SOFT)
    y += 24
    rule(d, M, y, W - M, 1)
    y += 8

    # ---- lead story: F1 season finale
    lead_top = y
    lead_h = 280
    lead_x0, lead_x1 = M, W - M
    text_w = 560
    img_x = M + text_w + 24
    img_w = W - M - img_x
    img_h = lead_h - 8
    scene_f1(d, img_x, lead_top + 4, img_w, img_h)
    d.rectangle([img_x, lead_top + 4, img_x + img_w, lead_top + 4 + img_h],
                outline=INK, width=2)
    kicker(d, M, lead_top + 6, "FORMULA 1  ·  ABU DHABI  ·  SEASON FINALE", f_kick)
    hy = lead_top + 28
    for line in ["HADJAR ON POLE", "FOR THE FINALE"]:
        d.text((M, hy), line, font=f_lead_h, fill=INK)
        hy += 48
    by = hy + 8
    by = para(d, M, by,
              "Isack Hadjar starts today's season-ending Abu Dhabi Grand Prix "
              "from the front of the grid after his first Formula 1 pole, "
              "0.117s ahead of Kimi Antonelli. The 58-lap race at Yas Marina "
              "starts at 5pm local time.",
              f_lead_b, text_w, leading=1.3)
    by += 8
    source_line(d, M, by, "Source: FIA · Autosport — 6 December 2026", f_src)
    y = lead_top + lead_h
    rule(d, M, y, W - M, 3)
    y += 10

    # ---- small cards, two rows of two
    card_w = (CW - 24) // 2
    card_h = 230
    row_gap = 10

    def card(x0, y0, scene, kick, head, body, src):
        d.rectangle([x0, y0, x0 + card_w, y0 + card_h], fill=CARD_BG,
                    outline=INK, width=1)
        sw, sh = card_w - 20, 56
        scene(d, x0 + 10, y0 + 8, sw, sh)
        d.rectangle([x0 + 10, y0 + 8, x0 + 10 + sw, y0 + 8 + sh],
                    outline=INK, width=1)
        ty = y0 + 72
        kicker(d, x0 + 12, ty, kick, f_kick)
        ty += 21
        head_lines = wrap(d, head, f_card_h, card_w - 24)
        if len(head_lines) > 2:
            raise ValueError(f"headline overflows card: {head!r}")
        for line in head_lines:
            d.text((x0 + 12, ty), line, font=f_card_h, fill=INK)
            ty += 28
        ty += 2
        body_lines = wrap(d, body, f_card_b, card_w - 24)
        if len(body_lines) > 3:
            raise ValueError(f"body overflows card: {body!r}")
        for line in body_lines:
            d.text((x0 + 12, ty), line, font=f_card_b, fill=INK)
            ty += 20
        source_line(d, x0 + 12, y0 + card_h - 20, src, f_src)

    card(M, y, scene_temple, "INDIA · POLICING",
         "Modi closes police chiefs' meet in Tirupati",
         "PM Narendra Modi attends the final day of the 61st police chiefs' "
         "conference in Tirupati, then visits the Subramaniya Swami Temple "
         "in Madurai at 4:45pm.",
         "Source: Press Information Bureau — 6 December 2026")
    card(M + card_w + 24, y, scene_chess, "CHESS · WORLD CHAMPIONSHIP",
         "Game 10: Gukesh must strike today",
         "After a rest day, defending champion Gukesh Dommaraju has White "
         "against Javokhir Sindarov in Geneva at 3pm CET. Sindarov leads "
         "5.5–3.5.",
         "Source: Chess.com · FIDE — 6 December 2026")
    y += card_h + row_gap

    card(M, y, scene_ballot, "THE GAMBIA · ELECTION",
         "Gambia awaits its verdict",
         "Results of Saturday's presidential vote are due tonight. Adama "
         "Barrow seeks a third term; over 1.1 million voters were "
         "registered.",
         "Source: Reuters — 6 December 2026")
    card(M + card_w + 24, y, scene_cricket, "CRICKET · INDIA",
         "Andhra chase a first title in Nagpur",
         "First-time finalists Andhra face two-time champions Baroda in the "
         "Syed Mushtaq Ali Trophy final at 4:30pm IST in Nagpur.",
         "Source: BCCI.tv · IANS — 6 December 2026")
    y += card_h + 12

    # ---- DATE CHECK box
    box_top = y
    box_h = 94
    d.rectangle([M, box_top, W - M, box_top + box_h], fill=BOX_BG,
                outline=INK, width=2)
    by = box_top + 8
    d.text((M + 12, by), "DATE CHECK — EARLIER NEWS, LISTED WITH ITS TRUE DATE",
           font=f_box_t, fill=RED)
    by += 21
    left = [
        "Hadjar's maiden pole — qualifying, 5 Dec 2026",
        "Chess, Game 9 draw — 4 Dec 2026",
        "Gambia's presidential vote — 5 Dec 2026",
    ]
    right = [
        "SMAT Super League deciders — 4 Dec 2026",
        "Henna joins UNESCO's heritage list — 3 Dec 2026",
        "New Asia Forum closes, $194bn pipeline — 4 Dec 2026",
    ]
    col_w = (CW - 24) // 2
    for i in range(3):
        d.text((M + 12, by), "•  " + left[i], font=f_box, fill=INK)
        d.text((M + 12 + col_w + 12, by), "•  " + right[i], font=f_box,
               fill=INK)
        by += 19
    # footer
    fy = box_top + box_h + 6
    foot = "Every story on this page takes place on Sunday 6 December 2026."
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, fy), foot, font=f_foot, fill=SOFT)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
