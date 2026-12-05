"""Build-time renderer (not used at runtime).

Renders a professional news front page for Saturday 5 December 2026 into
news.png (PNG, <=1024x1024, <=1 MiB). Content is taken from verified,
sourced stories (make.fun official news edition, provisional). Facts are not
invented; provenance is noted in the footer. Run with Python + Pillow.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 36

FONT_DIR = r"C:\Windows\Fonts"
SEGOE = os.path.join(FONT_DIR, "segoeui.ttf")
SEGOE_B = os.path.join(FONT_DIR, "segoeuib.ttf")
ARIAL = os.path.join(FONT_DIR, "arial.ttf")
ARIAL_B = os.path.join(FONT_DIR, "arialbd.ttf")


def font(size, bold=False):
    for path in ((SEGOE_B if bold else SEGOE), (ARIAL_B if bold else ARIAL)):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


# Palette
INK = (17, 24, 39)
PAPER = (248, 249, 251)
CARD = (255, 255, 255)
MUTED = (90, 98, 112)
ACCENT = (176, 24, 32)
RULE = (214, 219, 227)
TAGBG = (238, 241, 246)

STORIES = [
    # (region, section, headline, detail, sources)
    ("EUROPE", "ENERGY & WAR", "Ukraine enforces all-day power cuts after grid strikes",
     "Russian strikes disrupted power in eight regions; Ukrenergo runs round-the-clock hourly outages.",
     "Ukrenergo · IAEA · ISW"),
    ("AMERICAS", "JUSTICE", "Fort Hood set for first military execution since 1961",
     "Nidal Hasan faces a firing squad at 1 p.m. CST; US Supreme Court refused a final stay.",
     "SCOTUS · AP · WSMV"),
    ("AFRICA", "ELECTION", "Gambia votes as Barrow seeks a third term",
     "Over 1.1 million voters choose among seven candidates; rising prices and blackouts shape the vote.",
     "IEC · ECOWAS · Al Jazeera"),
    ("OCEANIA", "WEATHER", "Total fire bans grip Sydney in 40°C heat",
     "Some areas hit 40°C; city-wide total fire ban, extended library hours, heat kits for residents.",
     "BoM · RFS · Guardian"),
    ("ASIA", "AVIATION", "SpiceJet halts scheduled flights for six days",
     "Cash-strapped carrier suspends commercial schedules 5-10 Dec; plans to resume on Dec 11.",
     "Reuters · The Hindu · AeroTime"),
    ("MIDDLE EAST", "DIPLOMACY", "24th Doha Forum opens on 'Global Trust'",
     "~6,750 participants from 126 countries; Guterres, Banga, Steinmeier; AI and food security.",
     "Doha Forum · Gulf Times · Anadolu"),
    ("AMERICAS", "SPACE", "SpaceX targets Falcon 9 NROL-132 launch from Vandenberg",
     "Scheduled Dec 5, 7:48 p.m. UTC; 16th batch of NRO reconnaissance satellites.",
     "SpaceX · Space Launch Schedule"),
]

KICKER = "SATURDAY · 5 DECEMBER 2026"
TITLE = "The World in One Day"
SUBTITLE = "A one-image summary of Saturday 5 December 2026 world news"
FOOTER = "Provisional · sourced · facts as reported, not invented"


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def line_height(fnt):
    asc, desc = fnt.getmetrics()
    return asc + desc


def draw_lines(draw, lines, x, y, fnt, fill, leading=1.18):
    lh = int(line_height(fnt) * leading)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def chip(draw, text, x, y, fnt, fg, bg):
    tw = draw.textlength(text, font=fnt)
    pad_x, pad_y = 8, 4
    h = line_height(fnt) + pad_y * 2
    draw.rounded_rectangle([x, y, x + tw + pad_x * 2, y + h], radius=5, fill=bg)
    draw.text((x + pad_x, y + pad_y), text, font=fnt, fill=fg)
    return x + tw + pad_x * 2


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_kicker = font(20, bold=True)
    f_title = font(46, bold=True)
    f_sub = font(21)
    f_sec = font(16, bold=True)
    f_head = font(23, bold=True)
    f_body = font(18)
    f_src = font(15)
    f_foot = font(15)

    # ---- Header ----
    d.rectangle([0, 0, W, 132], fill=INK)
    d.text((MARGIN, 24), KICKER, font=f_kicker, fill=(200, 206, 216))
    d.text((MARGIN, 50), TITLE, font=f_title, fill=(255, 255, 255))
    d.text((MARGIN, 104), SUBTITLE, font=f_sub, fill=(205, 211, 221))
    # accent tick
    d.rectangle([MARGIN, 133, MARGIN + 64, 139], fill=ACCENT)

    # ---- Content grid ----
    top = 156
    # Lead story band across full width
    lead = STORIES[0]
    lead_x0, lead_y0 = MARGIN, top
    lead_x1, lead_y1 = W - MARGIN, top + 150
    d.rounded_rectangle([lead_x0, lead_y0, lead_x1, lead_y1], radius=10, fill=CARD, outline=RULE, width=1)
    d.rectangle([lead_x0, lead_y0, lead_x0 + 6, lead_y1], fill=ACCENT)
    inner_x = lead_x0 + 22
    inner_w = lead_x1 - inner_x - 18
    cy = lead_y0 + 16
    end_x = chip(d, lead[0], inner_x, cy, f_sec, ACCENT, TAGBG)
    d.text((end_x + 10, cy + 4), lead[1], font=f_sec, fill=MUTED)
    cy += line_height(f_sec) + 8
    head_lines = wrap(d, lead[2], f_head, inner_w)
    cy = draw_lines(d, head_lines, inner_x, cy, f_head, INK)
    body_lines = wrap(d, lead[3], f_body, inner_w)
    cy = draw_lines(d, body_lines[:2], inner_x, cy + 4, f_body, MUTED)
    d.text((inner_x, lead_y1 - line_height(f_src) - 10), "Sources: " + lead[4], font=f_src, fill=MUTED)

    # ---- 2-col grid for remaining ----
    cards = STORIES[1:]
    grid_top = lead_y1 + 16
    cols = 2
    col_gap = 16
    col_w = (W - 2 * MARGIN - col_gap) // cols
    rows = (len(cards) + cols - 1) // cols
    footer_h = 34
    avail_h = H - grid_top - MARGIN - footer_h
    row_h = (avail_h - (rows - 1) * col_gap) // rows

    for i, (region, section, headline, detail, sources) in enumerate(cards):
        r = i // cols
        c = i % cols
        x0 = MARGIN + c * (col_w + col_gap)
        y0 = grid_top + r * (row_h + col_gap)
        x1 = x0 + col_w
        y1 = y0 + row_h
        d.rounded_rectangle([x0, y0, x1, y1], radius=9, fill=CARD, outline=RULE, width=1)
        inner_x = x0 + 14
        inner_w = col_w - 28
        cy = y0 + 12
        cy = chip(d, section, inner_x, cy, f_sec, ACCENT, TAGBG)
        d.text((inner_x + d.textlength(section, font=f_sec) + 18, y0 + 12), region, font=f_sec, fill=MUTED)
        cy = y0 + 12 + line_height(f_sec) + 6
        head_lines = wrap(d, headline, f_head, inner_w)
        cy = draw_lines(d, head_lines, inner_x, cy, f_head, INK, leading=1.14)
        body_lines = wrap(d, detail, f_body, inner_w)
        # fit body into remaining space
        max_body = max(0, (y1 - 26 - cy) // int(line_height(f_body) * 1.12))
        cy = draw_lines(d, body_lines[:max_body], inner_x, cy + 4, f_body, MUTED, leading=1.12)
        d.text((inner_x, y1 - line_height(f_src) - 8), "Sources: " + sources, font=f_src, fill=MUTED)

    # ---- Footer ----
    fy = H - MARGIN - footer_h + 6
    d.line([MARGIN, fy - 6, W - MARGIN, fy - 6], fill=RULE, width=1)
    d.text((MARGIN, fy + 4), FOOTER, font=f_foot, fill=MUTED)
    tag = "make.fun · news-image-20261205"
    d.text((W - MARGIN - d.textlength(tag, font=f_foot), fy + 4), tag, font=f_foot, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "news.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", os.path.abspath(out))


if __name__ == "__main__":
    main()
