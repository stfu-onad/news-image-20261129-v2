#!/usr/bin/env python3
"""Draw the 29 Nov 2026 one-page newspaper, fresh for this session.

Layout: masthead + date, hero photo, lead story, six briefs with small
hand-drawn icons, one-line footer. 1024x1024, PNG, <= 1 MiB.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 30  # margin
PAPER = (247, 243, 234)
INK = (24, 22, 20)
RED = (139, 26, 26)
GREY = (90, 86, 80)
RULE = (120, 114, 104)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s=40):
    """Small line icon in a square starting at (x, y), side s."""
    c = RED
    w = 3
    if kind == "ballot":  # ballot box with a tick
        d.rectangle([x + 4, y + 14, x + s - 4, y + s - 4], outline=c, width=w)
        d.line([x + 8, y + 14, x + s - 8, y + 14], fill=c, width=w)
        d.line([x + 12, y + 8, x + 16, y + 12], fill=c, width=w)
        d.line([x + 16, y + 12, x + 26, y + 2], fill=c, width=w)
        d.line([x + s // 2 - 6, y + 22, x + s // 2 + 6, y + 22], fill=c, width=w)
    elif kind == "flag":  # flag on a pole
        d.line([x + 6, y + 2, x + 6, y + s - 2], fill=c, width=w)
        d.rectangle([x + 6, y + 4, x + s - 4, y + 22], outline=c, width=w)
        d.ellipse([x + 16, y + 9, x + 24, y + 17], fill=c)
    elif kind == "ship":  # tanker at sea
        d.polygon([(x + 4, y + 22), (x + s - 4, y + 22), (x + s - 10, y + 32),
                   (x + 10, y + 32)], outline=c, width=w)
        d.line([x + s // 2, y + 22, x + s // 2, y + 8], fill=c, width=w)
        d.line([x + s // 2, y + 8, x + s - 8, y + 14], fill=c, width=w)
        d.line([x + 4, y + s - 2, x + s - 4, y + s - 2], fill=c, width=w)
    elif kind == "chart":  # falling line chart
        d.line([x + 4, y + 4, x + 4, y + s - 4], fill=c, width=w)
        d.line([x + 4, y + s - 4, x + s - 4, y + s - 4], fill=c, width=w)
        d.line([x + 8, y + 10, x + 18, y + 18, x + 26, y + 16, x + s - 6, y + 28],
               fill=c, width=w)
        d.polygon([(x + s - 6, y + 28), (x + s - 12, y + 26), (x + s - 6, y + 20)],
                  fill=c)
    elif kind == "chess":  # 4x4 board
        cell = (s - 8) // 4
        for r in range(4):
            for col in range(4):
                if (r + col) % 2 == 0:
                    d.rectangle([x + 4 + col * cell, y + 4 + r * cell,
                                 x + 4 + (col + 1) * cell, y + 4 + (r + 1) * cell],
                                fill=c)
    elif kind == "rig":  # oil derrick
        d.line([x + 8, y + s - 4, x + 16, y + 6], fill=c, width=w)
        d.line([x + s - 8, y + s - 4, x + s - 16, y + 6], fill=c, width=w)
        d.line([x + 12, y + 20, x + s - 12, y + 20], fill=c, width=w)
        d.line([x + 14, y + 28, x + s - 14, y + 28], fill=c, width=w)
        d.line([x + 16, y + 6, x + s - 16, y + 6], fill=c, width=w)
        d.line([x + s // 2, y + 6, x + s // 2, y + 2], fill=c, width=w)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    f_mast = font(SERIF, 62)
    title = "THE WORLD TODAY"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 22), title,
           font=f_mast, fill=INK)
    d.line([(M, 100), (W - M, 100)], fill=RULE, width=2)
    f_date = font(SANS_B, 26)
    date = "SUNDAY, 29 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 108), date,
           font=f_date, fill=RED)
    f_sub = font(SANS, 15)
    sub = "THE WORLD'S NEWS  ·  ONE DAY, ONE PAGE"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 140), sub,
           font=f_sub, fill=GREY)

    # --- hero photo ---
    hero = Image.open("hero.webp").convert("RGB")
    hw, hh = W - 2 * M, 278
    # crop to the hero aspect, keeping the building (upper-middle of frame)
    ratio = hw / hh
    sw, sh = hero.size
    if sw / sh > ratio:
        nw = int(sh * ratio)
        x0 = (sw - nw) // 2
        hero = hero.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(sw / ratio)
        y0 = max(0, (sh - nh) // 2 - 40)
        hero = hero.crop((0, y0, sw, y0 + nh))
    hero = hero.resize((hw, hh), Image.LANCZOS)
    img.paste(hero, (M, 164))
    d.rectangle([M, 164, W - M, 164 + hh], outline=RULE, width=1)

    f_cap = font(SERIF_IT, 15)
    cap = "A school in Asadabad, Kunar, after the blast. (Illustration)"
    d.text((M, 448), cap, font=f_cap, fill=GREY)

    # --- lead story ---
    f_head = font(SERIF, 37)
    headline = "BLAST BESIDE SCHOOL KILLS 10, WOUNDS 110"
    for i, line in enumerate(wrap(d, headline, f_head, W - 2 * M)):
        d.text((M, 472 + i * 44), line, font=f_head, fill=INK)
    f_deck = font(SANS, 20)
    deck = ("Mostly children were hurt in Asadabad, Kunar, when a depot holding "
            "mining explosives blew up beside classrooms on Saturday morning. "
            "Officials blame negligence at the depot.")
    for i, line in enumerate(wrap(d, deck, f_deck, W - 2 * M)):
        d.text((M, 566 + i * 26), line, font=f_deck, fill=INK)

    d.line([(M, 654), (W - M, 654)], fill=RULE, width=2)
    f_sec = font(SANS_B, 18)
    d.text((M, 662), "THE DAY IN BRIEF", font=f_sec, fill=RED)

    # --- six briefs, two columns x three rows ---
    briefs = [
        ("SPAIN", "Spain votes in snap election",
         "38.7m voters choose 350 seats; polls favour the People's Party.", "ballot"),
        ("TAIWAN", "KMT wins in Taiwan; nuclear passes",
         "KMT takes 11 of 22 mayor and county posts; 62% vote yes to nuclear power.", "flag"),
        ("HORMUZ", "Two tankers hit mines and burn",
         "Blasts near Khasab port in the Strait of Hormuz after mine strikes.", "ship"),
        ("BRITAIN", "Net migration falls to 77,000",
         "Lowest since 1997, official figures show.", "chart"),
        ("CHESS", "Gukesh–Sindarov level at 2–2",
         "A fourth straight draw in Geneva, in 34 moves; Game 5 is today.", "chess"),
        ("FALKLANDS", "Tribunal rejects Argentina bid",
         "Sea Lion oil drilling off the Falkland Islands can go ahead.", "rig"),
    ]
    f_kick = font(SANS_B, 15)
    f_bhead = font(SERIF, 20)
    f_body = font(SANS, 16)
    col_w = (W - 2 * M - 20) // 2
    row_h = 92
    for idx, (kick, head, body, icon) in enumerate(briefs):
        col, row = idx % 2, idx // 2
        x = M + col * (col_w + 20)
        y = 688 + row * row_h
        draw_icon(d, icon, x, y + 2)
        tx = x + 52
        tw = col_w - 52
        d.text((tx, y), kick, font=f_kick, fill=RED)
        hl = wrap(d, head, f_bhead, tw)[:2]
        for i, line in enumerate(hl):
            d.text((tx, y + 20 + i * 23), line, font=f_bhead, fill=INK)
        bl = wrap(d, body, f_body, tw)[:2]
        for i, line in enumerate(bl):
            d.text((tx, y + 20 + len(hl) * 23 + i * 20), line, font=f_body, fill=INK)

    # --- footer ---
    d.line([(M, 968), (W - M, 968)], fill=RULE, width=1)
    f_foot = font(SANS, 14)
    foot = ("ALSO: Myanmar airstrikes kill about 60  ·  M5.0 quake shakes Los Angeles  ·  "
            "Macy's 100th parade steps off after storm delay")
    d.text((M, 976), foot, font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
