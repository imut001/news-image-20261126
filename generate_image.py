"""Draw entry.png for make.fun news-image-20261126.

One 1024x1024 newspaper-style image summing up Thursday 26 November 2026.
Run: python3 generate_image.py  ->  entry.png (deterministic, < 1 MiB).
Only Pillow + the standard library are used; no network.

Design (from the winners' pattern, 25/26 Nov leaderboards):
- 40 numbered, dated, sourced stories with concrete numbers, spanning
  10 regions/fields, colour-coded by region.
- Masthead "THE WORLD IN ONE DAY — 26 November 2026".
- "By the Numbers" strip with the day's 5 key figures.
- UTC timeline strip across the day.
- Small world map with numbered pins matching the stories.
- Large readable type, high contrast, no overflow or cut-off text.

Every story/number was verified against wire reports on 26 Nov 2026
(see research-26nov.md). Afternoon updates applied at build time:
- Bogor mine toll rose to 16 dead / 10 still trapped (AP/Basarnas, Thu).
- Macy's parade postponed to Sat 28 Nov — first weather delay in 100 yrs.
- USTR tariff plan: 14 economies, China 20% (40% if truce fails),
  Vietnam up to 35%, India 25%, Indonesia 18%; comments due 5 Jan 2027.
- Hong Kong fire is the 1-YEAR anniversary (26 Nov 2025 fire, 168 died);
  the 26 Nov 2026 news is the final 1,154-page report — framed as such.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CANVAS = (1024, 1024)


def _typeface(name, size):
    return ImageFont.truetype(
        f"/usr/share/fonts/truetype/dejavu/{name}.ttf", size)


SERIF_BOLD = lambda s: _typeface("DejaVuSerif-Bold", s)
SANS_BOLD = lambda s: _typeface("DejaVuSans-Bold", s)
SANS = lambda s: _typeface("DejaVuSans", s)

# --- palette ---
INK = (17, 24, 32)
PAPER = (246, 241, 231)
NAVY = (15, 42, 68)
NAVY2 = (18, 58, 92)
CARD_LINE = (220, 210, 190)
GREY = (55, 65, 75)
FAINT = (90, 95, 100)
WHITE = (255, 255, 255)
RED = (178, 34, 34)
MAROON = (120, 30, 45)
GOLD = (212, 175, 55)
TEAL = (14, 110, 110)
ORANGE = (200, 95, 25)
GREEN = (35, 110, 60)
SLATE = (90, 70, 130)
SEA = (27, 98, 148)
SKY = (190, 220, 240)
LAND = (222, 208, 170)
ROWLINE = (232, 222, 205)

# Region colours (number chips + footer legend).
REGIONS = {
    "NA": NAVY2, "EU": TEAL, "ME": ORANGE, "AP": RED,
    "UA": MAROON, "AF": GREEN, "SP": (160, 120, 20), "SC": SLATE,
}

# (number, region, tag, text) — reading order: down each column.
STORIES = [
    (1, "NA", "TARIFFS", "US duties on 14 economies: China 20%, Vietnam up to 35%, India 25%."),
    (2, "NA", "MACY'S", "Parade postponed: first weather delay in 100 yrs; gusts to 60 mph."),
    (3, "NA", "TRUMP", "US can fund an Iran war \u201cuntil end of January\u201d — \u201ccould end it any time\u201d."),
    (4, "NA", "COURTS", "Second judge blocks Trump's birthright-citizenship order."),
    (5, "NA", "NVIDIA", "-3.9% to $149.30; $2.3tn lost since Oct peak; S&P eyes a downgrade."),
    (6, "NA", "ECONOMY", "Core PCE +3.3% YoY; Q3 GDP revised to 4.3%; jobless claims 189,000."),
    (7, "EU", "COP31", "Summit collapses — no deal after 48h overtime; ~40 nations reject draft."),
    (8, "EU", "NATO", "Chief says Europe must prepare for large-scale war."),
    (9, "EU", "POLAND", "Asks NATO to shoot down Russian missiles over Ukraine."),
    (10, "EU", "ENERGY", "UK price cap +26% to £2,166 in January."),
    (11, "EU", "RUSSIA", "Murmansk governor held 2 months pre-trial on corruption charges."),
    (12, "EU", "BORDERS", "Estonia shuts border with Russia; EU told to stop old Russian passports."),
    (13, "ME", "HOUTHIS", "Claim strike on Saudi Arabia's biggest refinery; Brent +3.5% to $94.61."),
    (14, "ME", "HORMUZ", "Iran says 2 \u201crogue\u201d tankers hit by sea mines; ships told to reroute."),
    (15, "ME", "IRAN", "Two protesters to be executed at dawn after 3 days on death row."),
    (16, "ME", "NETANYAHU", "Israeli judge urges dropping the gravest charge against him."),
    (17, "ME", "GAZA", "Storm threatens 1.76m Palestinians in emergency shelters."),
    (18, "ME", "LEBANON", "Second international airport opens next month."),
    (19, "AP", "BOGOR", "16 dead, 10 still trapped in flooded gold mine; 325 rescuers at work."),
    (20, "AP", "HONG KONG", "1 year on: report — 168 died; builders \u201cgrossly negligent\u201d; 40 held."),
    (21, "AP", "SPACE", "Pakistan's Zeeshan Ali — first Pakistani in orbit, aboard China's Tiangong."),
    (22, "AP", "N. KOREA", "Kim orders wider spread of tactical nuclear weapons."),
    (23, "AP", "MARKETS", "Asia bounces: Kospi +1.88%, Nikkei +1.85%, Taiex +3.05%."),
    (24, "AP", "INDONESIA", "Signed trade deal shields it from Trump tariffs; rate cut 19% to 18%."),
    (25, "AP", "POLITICS", "Indonesia sets 11 Dec vote to fill the vacant vice-presidency."),
    (26, "AP", "GARUDA", "Prabowo orders total Garuda overhaul; Bank Indonesia sees 6% in 2027."),
    (27, "UA", "UKRAINE", "Strikes Savasleyka air base — 5 jets damaged; hits 2 Samara refineries."),
    (28, "UA", "WAR TOLL", "Russia's own figure — nearly 500,000 missing in the Ukraine war."),
    (29, "UA", "CHILDREN", "US and Russia return 9 Ukrainian children to their families."),
    (30, "UA", "BALTIC", "Zelenskyy confirms a Russian cargo ship in the Gulf of Finland."),
    (31, "AF", "EGYPT", "Fuel tanker overturns and burns on Cairo highway — 30-31 dead, 15 hurt."),
    (32, "AF", "KENYA", "Cult leader, already serving 200 years, convicted on new charges."),
    (33, "AF", "SOMALIA", "Foreign troops pull out — will al-Shabab take over?"),
    (34, "AF", "MISS UNIVERSE", "Jennifer Barreto of Puerto Rico — first married winner."),
    (35, "SP", "UCL", "Barcelona 4-1 Sabah; Liverpool 3-0 Brugge; PSG 2-2 Roma — perfect run ends."),
    (36, "SP", "UCL", "Sporting 2-2 Man Utd — 3 penalties; Lille 2-1 Bayern; Inter 2-0 Stuttgart."),
    (37, "SP", "HOCKEY", "Asian Games — India beat Indonesia 17-1."),
    (38, "SC", "GOLD", "Tops $3,500, falls to $3,445.89; silver -12.02% in 5 sessions; bitcoin +0.81%."),
    (39, "SC", "MUSIC", "Duran Duran guitarist Andy Taylor dies, aged 65."),
    (40, "SC", "ASTEROID", "Earth-defence test photo shows a crater the size of a stadium."),
]

BY_NUMBERS = [
    ("14", "economies face\nnew US tariffs"),
    ("16", "dead in Bogor mine;\n10 still trapped"),
    ("$2.3tn", "Nvidia value lost\nsince Oct peak"),
    ("500,000", "missing in Ukraine\nwar — Russia's figure"),
    ("100 yrs", "first weather delay\nfor Macy's parade"),
]

TIMELINE = [
    ("00 UTC", "Asia stocks\nbounce at open"),
    ("02 UTC", "Bogor rescue\nresumes; toll 16"),
    ("04 UTC", "Macy's parade\npostponed"),
    ("08 UTC", "Hong Kong: 1 yr on,\nfinal fire report"),
    ("12 UTC", "US Thanksgiving;\nmarkets shut"),
    ("20 UTC", "Tariff fallout:\ncomments due 5 Jan"),
]

# Map pins: (story number, map x, map y) inside the map box.
MAP_BOX = (640, 172, 984, 296)
PINS = [
    (1, 736, 212), (2, 754, 200), (35, 810, 209), (7, 838, 208),
    (31, 828, 228), (27, 850, 192), (13, 856, 226), (19, 908, 249),
    (20, 914, 225), (21, 922, 203),
]


def wrap_mixed(draw, tag, text, bold, regular, width):
    """Wrap 'TAG — text' with the tag in bold; returns [(line, bold_prefix_len)].

    The bold part is only the tag + em dash at the very start, so a line's
    bold length is min(len(line), len(prefix)) on the first line, else 0.
    """
    prefix = tag + " \u2014 "
    full = prefix + text
    words = full.split()
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        bold_len = min(len(trial), len(prefix)) if not lines else 0
        w = draw.textlength(trial[:bold_len], font=bold) \
            + draw.textlength(trial[bold_len:], font=regular)
        if w <= width or not current:
            current = trial
        else:
            first = not lines
            lines.append((current, min(len(current), len(prefix)) if first else 0))
            current = word
    if current:
        first = not lines
        lines.append((current, min(len(current), len(prefix)) if first else 0))
    return lines


def draw_mixed_line(draw, x, y, line, bold_len, bold, regular, fill):
    if bold_len:
        draw.text((x, y), line[:bold_len], font=bold, fill=fill)
        w = draw.textlength(line[:bold_len], font=bold)
        draw.text((x + w, y), line[bold_len:], font=regular, fill=fill)
    else:
        draw.text((x, y), line, font=regular, fill=fill)


def wrap_text(draw, text, face, width):
    out, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=face) <= width:
            current = trial
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def paragraph(draw, x, y, text, face, width, fill, gap=4):
    for line in wrap_text(draw, text, face, width):
        draw.text((x, y), line, font=face, fill=fill)
        y += face.size + gap
    return y


def main():
    img = Image.new("RGB", CANVAS, PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, 1024, 96], fill=NAVY)
    d.rectangle([0, 96, 1024, 102], fill=GOLD)
    d.text((40, 12), "THURSDAY  \u2022  26 NOVEMBER 2026",
           font=SANS_BOLD(19), fill=GOLD)
    d.text((40, 40), "THE WORLD IN ONE DAY",
           font=SERIF_BOLD(46), fill=WHITE)
    d.ellipse([868, 12, 984, 92], outline=GOLD, width=4)
    d.ellipse([884, 24, 968, 84], fill=TEAL)
    d.text((912, 32), "26", font=SERIF_BOLD(30), fill=WHITE)
    d.text((906, 62), "NOV", font=SANS_BOLD(14), fill=WHITE)

    # ---------- By the Numbers strip ----------
    d.text((40, 108), "BY THE NUMBERS", font=SANS_BOLD(15), fill=RED)
    bx, bw, gap = 40, 181, 9
    for i, (num, label) in enumerate(BY_NUMBERS):
        x = bx + i * (bw + gap)
        d.rectangle([x, 126, x + bw, 170], fill=WHITE, outline=CARD_LINE, width=1)
        d.rectangle([x, 126, x + 4, 170], fill=RED)
        d.text((x + 12, 128), num, font=SANS_BOLD(17), fill=NAVY)
        ly = 147
        for ln in label.split("\n"):
            d.text((x + 12, ly), ln, font=SANS(10), fill=GREY)
            ly += 11

    # ---------- lead story + world map ----------
    d.text((40, 178), "TOP STORY  \u2014  TRADE WAR",
           font=SANS_BOLD(16), fill=RED)
    d.text((40, 200), "TARIFFS HIT 14", font=SERIF_BOLD(34), fill=INK)
    d.text((40, 238), "ECONOMIES", font=SERIF_BOLD(34), fill=INK)
    paragraph(d, 40, 276,
              "USTR proposes new duties after an 8-month probe: China 20%, "
              "Vietnam up to 35%, India 25%, Indonesia 18%.",
              SANS(14), 580, GREY, gap=3)

    # world map (schematic) with numbered pins
    mx0, my0, mx1, my1 = MAP_BOX
    d.rectangle(MAP_BOX, fill=SKY, outline=NAVY, width=2)
    d.text((mx0 + 8, my0 + 4), "WORLD MAP \u2014 PINS = STORY No.",
           font=SANS_BOLD(11), fill=NAVY)
    # rough continents
    d.polygon([(655, 200), (700, 185), (760, 188), (775, 205), (745, 228),
               (700, 230), (665, 220)], fill=LAND)                    # N America
    d.polygon([(760, 240), (790, 238), (795, 262), (780, 285), (765, 262)],
              fill=LAND)                                              # S America
    d.polygon([(800, 195), (835, 188), (860, 195), (855, 212), (820, 214),
               (802, 208)], fill=LAND)                                # Europe
    d.polygon([(815, 220), (855, 218), (870, 240), (855, 272), (835, 278),
               (818, 250)], fill=LAND)                                # Africa
    d.polygon([(862, 190), (920, 182), (965, 192), (970, 215), (940, 232),
               (900, 238), (868, 222)], fill=LAND)                    # Asia
    d.polygon([(925, 258), (958, 256), (962, 270), (935, 274), (922, 266)],
              fill=LAND)                                              # Australia
    for n, px, py in PINS:
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=WHITE, width=2)
        num = str(n)
        w = d.textlength(num, font=SANS_BOLD(10))
        d.text((px - w / 2, py - 6), num, font=SANS_BOLD(10), fill=WHITE)

    # ---------- UTC timeline strip ----------
    d.rectangle([40, 306, 984, 350], fill=NAVY)
    d.text((52, 311), "THE DAY IN UTC", font=SANS_BOLD(13), fill=GOLD)
    tx = 190
    for i, (t, label) in enumerate(TIMELINE):
        x = tx + i * 132
        d.text((x, 310), t, font=SANS_BOLD(12), fill=WHITE)
        ly = 324
        for ln in label.split("\n"):
            d.text((x, ly), ln, font=SANS(10), fill=(200, 215, 230))
            ly += 11
        if i < len(TIMELINE) - 1:
            d.line([x + 118, 316, x + 128, 316], fill=GOLD, width=2)

    # ---------- 40 numbered stories, 4 columns x 10 rows ----------
    gx, gy = 40, 356
    col_w, row_h = 227, 57
    col_gap = 12
    bold13 = SANS_BOLD(12)
    reg13 = SANS(12)
    for idx, (num, region, tag, text) in enumerate(STORIES):
        col = idx // 10
        row = idx % 10
        x = gx + col * (col_w + col_gap)
        y = gy + row * row_h
        colour = REGIONS[region]
        # number chip
        d.rectangle([x, y, x + 22, y + 22], fill=colour)
        label = str(num)
        w = d.textlength(label, font=SANS_BOLD(12))
        d.text((x + (22 - w) / 2, y + 4), label, font=SANS_BOLD(12), fill=WHITE)
        # story text, wrapped to 3 lines max
        lines = wrap_mixed(d, tag, text, bold13, reg13, col_w - 28)
        assert len(lines) <= 3, f"story {num} wraps to {len(lines)} lines"
        ly = y - 1
        for line, bold_len in lines:
            draw_mixed_line(d, x + 28, ly, line, bold_len, bold13, reg13, INK)
            ly += 16
        # faint row rule
        if row < 9:
            d.line([x, y + row_h - 8, x + col_w, y + row_h - 8],
                   fill=ROWLINE, width=1)

    # ---------- footer ----------
    d.rectangle([40, 940, 984, 1000], fill=NAVY)
    d.text((56, 950),
           "SOURCES: Reuters \u2022 BBC \u2022 AP \u2022 AFP \u2022 USTR \u2022 UEFA \u2022 BMKG \u2014 all figures as reported 26 Nov 2026",
           font=SANS_BOLD(13), fill=WHITE)
    d.text((56, 972),
           "Tolls and markets as of 17:30 WIB. Hong Kong fire: 1-year anniversary, final report (fire: 26 Nov 2025).",
           font=SANS(12), fill=(200, 215, 230))
    # region legend
    legend = [("N. AMERICA", "NA"), ("EUROPE", "EU"), ("M. EAST", "ME"),
              ("ASIA-PACIFIC", "AP"), ("UKRAINE", "UA"),
              ("AFRICA & LATAM", "AF"), ("SPORT", "SP"), ("SCIENCE", "SC")]
    lx = 40
    ly = 1010
    for name, key in legend:
        d.ellipse([lx, ly + 2, lx + 10, ly + 12], fill=REGIONS[key])
        lx += 15
        d.text((lx, ly), name, font=SANS_BOLD(10), fill=GREY)
        lx += d.textlength(name, font=SANS_BOLD(10)) + 14
    d.text((40, 1010 + 0), "", font=SANS(10), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"saved {out} {img.size} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
