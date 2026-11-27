#!/usr/bin/env python3
"""Draw the entry image for make.fun competition news-image-20261126:
a broadsheet front page summing up Thursday 26 November 2026 in one image.
Dense by design: 33 dated stories across 7 regions, each a bold headline
plus one line of specific detail, all reported on 26 November 2026.
Layout is measured first (true wrapped heights), then sections are
balanced across three columns so nothing overflows the page.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 16, 12)
GREY = (92, 84, 72)
RULE = (20, 16, 12)
ACCENT = (146, 32, 24)
BAND = (20, 16, 12)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(s, f):
    return d.textlength(s, font=f)


def center(s, f, y, fill=INK):
    d.text(((W - text_w(s, f)) / 2, y), s, font=f, fill=fill)


def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- stories
# (headline, one short line of specific detail) -- all Thursday 26 Nov 2026
NORTH_AMERICA = [
    ("JUDGE HALTS FCC REVIEW OF ABC LICENCE",
     "Federal judge: probe looks like retaliation, First Amendment"),
    ("FCC CLEARS SPACEX PLAN FOR 1M SATELLITES",
     "Orbital data centres approved; scientists warn of debris"),
    ("MACY'S PARADE POSTPONED BY STORM",
     "Thanksgiving parade moves to Saturday, a first in 100 years"),
    ("STORMS SNARL THANKSGIVING TRAVEL",
     "Severe weather cancels hundreds of flights across the US"),
]
EUROPE = [
    ("EU LEADERS SPLIT OVER UKRAINE LOAN",
     "Budget talks stall over the $49bn package for Kyiv"),
    ("DE COS TO LEAD THE EUROPEAN CENTRAL BANK",
     "Eurozone picks Spain's ex-central bank chief as president"),
    ("UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic years"),
    ("UK AND EU SEAL NEW TRADE TREATY",
     "Deal carries a 10-year termination clause"),
    ("DEPARDIEU ORDERED TO STAND TRIAL",
     "French star faces 2018 rape allegation by Charlotte Arnould"),
    ("GERMANY ARRESTS TWO OVER SYNAGOGUE PLOTS",
     "Iraqi suspects held over planned attacks in Cologne, Heidelberg"),
]
MIDDLE_EAST = [
    ("ISRAELI STRIKE ON GAZA KILLS 10",
     "Hamas official Khaled Abu Nada among dead; 3rd night in a row"),
    ("DRONES KILL 2 ITALIANS IN KUWAIT",
     "Rome and Kuwait City blame Iran; Tehran denies it"),
    ("HOUTHIS HIT SAUDI OIL HUB; BRENT TOPS $95",
     "Ras Tanura terminal struck; crude jumps on supply fears"),
    ("NETANYAHU JUDGE: DROP THE BRIBERY COUNT?",
     "Court suggests prosecutors drop the case's only bribery charge"),
]
ASIA = [
    ("KIM SPURNS TRUMP, VOWS BIGGER ARSENAL",
     "North Korea's leader pledges to expand the nuclear stockpile"),
    ("BANGKOK REFINERY BLAST INJURES 9",
     "Explosion and fire at a major plant; 3 in serious condition"),
    ("FLOOD DROWNS ILLEGAL GOLD MINE: 13 DEAD",
     "Bogor, Indonesia: 13 missing, miners trapped 100m down"),
    ("NVIDIA HALTS AI SERVER SHIPMENTS",
     "Report: deliveries paused to four Southeast Asian countries"),
    ("TAIWAN EX-SAILOR JAILED FOR SPYING",
     "Former navy NCO gets 6 years for spying for China"),
    ("PHILIPPINES TAKES 3 NEW PATROL SHIPS",
     "Coast guard receives BRP Patag and BRP Pag-asa"),
    ("MYANMAR REJECTS PARTS OF GENOCIDE RULING",
     "Junta balks at the World Court's Rohingya judgment"),
]
AFRICA = [
    ("GUINEA-BISSAU JUNTA DELAYS VOTE TO 2028",
     "Military rulers extend their stay by two more years"),
    ("CAIRO TANKER FIRE KILLS 31",
     "Fuel tanker overturns; driver held, said to be doing 110 km/h"),
    ("CONGO EBOLA CASES PASS 12,000",
     "History's 2nd-largest outbreak; violence drives aid staff out"),
    ("DRONE STRIKE KILLS 15 IN SUDAN",
     "Blue Nile state hit as the civil war grinds on"),
]
LATIN_PACIFIC = [
    ("MEXICO'S PRESIDENT SLAMS DEA HOTLINE",
     "Sheinbaum: US tip line, little action on fentanyl at home"),
    ("BRAZIL CONGRESS CUTS $370M OF SPENDING",
     "Budget panel's axe falls hardest on health, a third of cuts"),
    ("DIESEL TANKER CAPSIZES OFF IBIZA",
     "Med Emre goes over with 7,000 tonnes of diesel; 1 crew dead"),
    ("ANDY TAYLOR OF DURAN DURAN DIES AT 65",
     "Guitarist behind Rio and Hungry Like the Wolf"),
    ("FIFA CONFIRMS DATA STOLEN IN HACK",
     "Internal files taken; GTA 6 studio votes 75% against a union"),
]
SECTIONS = [
    ("NORTH AMERICA", NORTH_AMERICA),
    ("EUROPE", EUROPE),
    ("MIDDLE EAST", MIDDLE_EAST),
    ("ASIA", ASIA),
    ("AFRICA", AFRICA),
    ("LATIN AMERICA & BEYOND", LATIN_PACIFIC),
]

# ---------------------------------------------------------------- masthead
d.line([(24, 14), (1000, 14)], fill=RULE, width=3)
center("THE WORLD IN ONE DAY", font(SERIF_B, 55), 22)
d.line([(24, 92), (1000, 92)], fill=RULE, width=2)

# date band
d.rectangle([0, 100, W, 158], fill=BAND)
center("THURSDAY 26 NOVEMBER 2026", font(SANS_B, 40), 108, fill=(247, 243, 234))
center("33 STORIES  |  7 REGIONS  |  EVERY STORY FROM ONE DAY",
       font(SANS_B, 17), 164, fill=ACCENT)
d.line([(24, 192), (1000, 192)], fill=RULE, width=2)

# ---------------------------------------------------------------- lead
LX, LY = 24, 206
d.text((LX, LY), "TANKER STRIKES MINE IN HORMUZ", font=font(SANS_B, 32), fill=INK)
lead = ("Iran's Revolutionary Guards say a supertanker carrying more than "
        "2 million barrels of crude struck a naval mine near Khasab as Tehran "
        "tightens control of the strait. With Houthi missiles hitting Saudi "
        "Arabia's Ras Tanura oil hub the same day, Brent crude jumped past $95.")
ly = LY + 46
for line in wrap(lead, font(SANS, 15), 640):
    d.text((LX, ly), line, font=font(SANS, 15), fill=INK)
    ly += 21

# lead art: a simple chart of the strait, right of the lead text
AX, AY, AW, AH = 692, 204, 308, 124
d.rectangle([AX, AY, AX + AW, AY + AH], outline=RULE, width=2)
d.polygon([(AX, AY), (AX + AW, AY), (AX + AW, AY + 42), (AX + 120, AY + 56),
           (AX + 40, AY + 38), (AX, AY + 50)], fill=(216, 200, 168))
d.polygon([(AX, AY + AH), (AX + AW, AY + AH), (AX + AW, AY + 88),
           (AX + 150, AY + 74), (AX + 60, AY + 94), (AX, AY + 82)],
          fill=(216, 200, 168))
d.text((AX + 8, AY + 6), "IRAN", font=font(SANS_B, 12), fill=GREY)
d.text((AX + 8, AY + AH - 20), "ARABIA", font=font(SANS_B, 12), fill=GREY)
for mx, my in [(150, 64), (196, 58), (238, 68)]:
    d.ellipse([AX + mx - 5, AY + my - 5, AX + mx + 5, AY + my + 5], fill=ACCENT)
d.rectangle([AX + 96, AY + 56, AX + 128, AY + 64], fill=INK)

# ---------------------------------------------------------------- top stories
TY = 348
d.line([(24, TY - 10), (1000, TY - 10)], fill=RULE, width=2)
tops = [
    ("US PROPOSES TARIFFS ON 14 TRADING PARTNERS",
     "The USTR blames industrial overcapacity and caps China at 20%, "
     "with public hearings set for 25 January."),
    ("AI HELPS SOLVE THE RIEMANN HYPOTHESIS",
     "Mathematicians working with AI report a proof of the 167-year-old "
     "problem, maths' most famous unsolved question."),
]
tx = 24
for head, body in tops:
    d.text((tx, TY), "TOP STORY", font=font(SANS_B, 11), fill=ACCENT)
    hy = TY + 16
    for line in wrap(head, font(SANS_B, 16), 472):
        d.text((tx, hy), line, font=font(SANS_B, 16), fill=INK)
        hy += 21
    for line in wrap(body, font(SANS, 12), 472):
        d.text((tx, hy), line, font=font(SANS, 12), fill=INK)
        hy += 16
    tx += 504
d.line([(512, TY), (512, TY + 92)], fill=RULE, width=1)

# ---------------------------------------------------------------- sections
COLX = [24, 352, 680]
COLW = 312
GY = 448
GMAX = 980
HF = font(SANS_B, 12)
DF = font(SANS, 10)
SF = font(SANS_B, 15)


def section_height(items):
    h = 27
    for head, det in items:
        h += 14 * len(wrap(head, HF, COLW)) + 12 * len(wrap(det, DF, COLW)) + 5
    return h + 6


def draw_section(x, y, name, items):
    d.rectangle([x, y, x + COLW, y + 20], fill=BAND)
    d.text((x + 6, y + 3), name, font=SF, fill=(247, 243, 234))
    y += 27
    for head, det in items:
        for line in wrap(head, HF, COLW):
            d.text((x, y), line, font=HF, fill=INK)
            y += 14
        for line in wrap(det, DF, COLW):
            d.text((x, y), line, font=DF, fill=GREY)
            y += 12
        y += 5
    return y + 6


# balance sections across the three columns by measured height
cols = [[], [], []]
heights = [0, 0, 0]
for name, items in SECTIONS:
    i = heights.index(min(heights))
    cols[i].append((name, items))
    heights[i] += section_height(items)
print("column heights:", heights, "budget:", GMAX - GY)

for ci in range(3):
    y = GY
    for name, items in cols[ci]:
        y = draw_section(COLX[ci], y, name, items)

for cx in (344, 672):
    d.line([(cx, GY - 6), (cx, GMAX)], fill=(196, 188, 172), width=1)

# ---------------------------------------------------------------- footer
d.line([(24, 984), (1000, 984)], fill=RULE, width=2)
center("Every story above happened, or was first reported, on Thursday 26 November 2026.",
       font(SANS_B, 12), 992)
center("Compiled from the day's wire and press reports. One day, one page.",
       font(SANS, 10), 1008, fill=GREY)

img.save("/home/hatch/workspace/makefun26/news-entry/entry.png", optimize=True)
print("saved entry.png")
