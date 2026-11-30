#!/usr/bin/env python3
"""Draw the 28 November 2026 news collage deterministically to entry.png (1024x1024).

Layout "front page ledger": compact masthead, a hero block for the US STOCKS
RALLY story built around three large stat figures, then seven stories set as a
single airy ledger separated by hairline rules (no boxes), with category tags
right-aligned and a sources footer.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 56  # outer margin

# palette: deep navy/charcoal + one warm amber accent
BG = (14, 18, 28)
BG_SOFT = (22, 27, 39)
INK = (242, 238, 229)
GREY = (176, 172, 162)
DIM = (116, 114, 108)
RULE = (58, 62, 76)
AMBER = (240, 178, 70)
AMBER_DIM = (140, 110, 56)
UP = (110, 214, 150)
DOWN = (232, 106, 92)

FD = "/usr/share/fonts/truetype/dejavu/"

_cache = {}
def font(sz, bold=True, serif=False):
    key = (sz, bold, serif)
    if key not in _cache:
        if serif:
            name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
        else:
            name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
        _cache[key] = ImageFont.truetype(FD + name, sz)
    return _cache[key]

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

STORIES = [  # headline, summary, category, sources  (story 0 is the hero)
    ("US STOCKS RALLY — AI REBOUND LEADS",
     "Black Friday session: Anthropic popped about 11%, leading beaten-down AI and chip shares back up (SK Hynix, Broadcom, TSMC also up). Michael Burry reportedly closed his AI short bets.",
     "MARKETS", "Xinhua · Reuters · GuruFocus"),
    ("BLACK FRIDAY RECORD $13.1B ONLINE",
     "Record ~$13.1B online spending, up 11.1% (Adobe); Thanksgiving set a $7.1B record; AI had a bigger role.",
     "ECONOMY", "Adobe · MarketReview"),
    ("SPAIN VOTES IN SNAP ELECTION",
     "A Vox-in-coalition with PP could take power for the first time since Franco; Sánchez called the vote 8 months early.",
     "POLITICS", "Guardian · BBC · France 24"),
    ("EL NIÑO FLOODS PERU AND ECUADOR",
     "Deadly floods submerged cities; rescues underway. Red alert for Peru's Piura and Tumbes through Monday.",
     "CLIMATE", "Al Jazeera · AP"),
    ("JAMAICA QUALIFIES FOR WOMEN'S WORLD CUP 2027",
     "The Reggae Girlz beat Costa Rica 3-0; Khadija \"Bunny\" Shaw had a goal and an assist. Third straight qualification.",
     "SPORTS", "Reuters · Concacaf"),
    ("EU BUDGET TALKS STALL, UKRAINE LOAN HELD",
     "Leaders failed to bridge budget splits, holding up a key Ukraine loan; aim for a deal before year-end (Merz).",
     "EUROPE", "AP · BBC"),
    ("SWISS REFERENDUM ON ARMS EXPORTS",
     "Swiss voters decide Sunday (29 Nov) whether to ease strict weapons-export rules — a test of Swiss neutrality.",
     "EUROPE", "AP · swissinfo"),
    ("BITCOIN: \"NOT DELIVERING\"",
     "BTC ~$59,000, down 0.9%; a veteran questions whether the bear market has begun. Gold up 2.91%.",
     "CRYPTO", "CoinDesk · MetaCap"),
]

def text_w(t, f):
    return d.textlength(t, font=f)

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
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

# ---- masthead --------------------------------------------------------------
d.text((M, 40), "WORLD NEWS BRIEF", font=font(19, bold=True), fill=AMBER)
d.text((W - M, 40), "NO. 28 / 2026", font=font(15, bold=False), fill=DIM,
       anchor="ra")
d.text((M, 68), "SATURDAY 28 NOVEMBER 2026", font=font(46, serif=True),
       fill=INK)
d.line([M, 140, W - M, 140], fill=AMBER, width=3)
d.line([M, 147, W - M, 147], fill=RULE, width=1)

# ---- hero: story 1 with three large stats -----------------------------------
hy = 176
d.text((M, hy), "MARKETS", font=font(15, bold=True), fill=AMBER)
hh_y = hy + 26
for ln in wrap(STORIES[0][0], font(36, serif=True), W - 2 * M)[:1]:
    d.text((M, hh_y), ln, font=font(36, serif=True), fill=INK)
hh_y += 52
for ln in wrap(STORIES[0][1], font(17, bold=False), W - 2 * M)[:2]:
    d.text((M, hh_y), ln, font=font(17, bold=False), fill=GREY)
    hh_y += 24

# the three big numbers
stat_y = hh_y + 26
stats = [("+2.31%", "NASDAQ", UP), ("+11%", "ANTHROPIC", AMBER),
         ("+500", "DOW POINTS", AMBER), ("+1.60%", "S&P 500 · 7,297", UP)]
colw = (W - 2 * M) // len(stats)
d.text((M, stat_y), "+2.31%", font=font(44, bold=True), fill=UP)
for i, (num, lab, col) in enumerate(stats):
    x = M + i * colw
    if i:
        d.line([x - 12, stat_y + 6, x - 12, stat_y + 62], fill=RULE, width=1)
    d.text((x, stat_y), num, font=font(44, bold=True), fill=col)
    d.text((x, stat_y + 56), lab, font=font(14, bold=True), fill=DIM)
d.text((W - M, stat_y + 92), "Sources: Xinhua · Reuters · GuruFocus",
       font=font(14, bold=False), fill=DIM, anchor="ra")
hy_end = stat_y + 106

# ---- ledger: stories 2-8, hairline separators -------------------------------
foot_h = 52

tagf = font(13, bold=True)
hbf = font(23, bold=True)
smf = font(15, bold=False)
rows = []
for i in range(1, 8):
    head, summ, cat, src = STORIES[i]
    tw = W - 2 * M - 160
    hl = wrap(head, hbf, tw)[:2]
    sl = wrap(summ, smf, W - 2 * M - 6)[:2]
    h = 14 + len(hl) * 30 + 4 + len(sl) * 21 + 14   # padding + content + padding
    rows.append((hl, sl, cat, h))

gap = 22
avail = H - foot_h - (hy_end + 26) - gap * (len(rows) - 1) - 12
scale = avail / sum(h for _, _, _, h in rows)
rows = [(hl, sl, cat, max(64, int(h * scale))) for hl, sl, cat, h in rows]
over = sum(h for _, _, _, h in rows) + gap * (len(rows) - 1) - avail
if over > 0:
    gap = max(10, gap - over // len(rows))

y = hy_end + 26
for hl, sl, cat, rh in rows:
    y_mid = y + rh // 2
    d.line([M, y, W - M, y], fill=RULE, width=1)
    tx = M + 6
    hly = y + max(12, (rh - (len(hl) * 30 + 4 + len(sl) * 21)) // 2)
    for ln in hl:
        d.text((tx, hly), ln, font=hbf, fill=INK)
        hly += 30
    sly = hly + 4
    for ln in sl:
        d.text((tx, sly), ln, font=smf, fill=GREY)
        sly += 21
    d.text((W - M, y_mid - 8), cat, font=tagf, fill=AMBER, anchor="ra")
    d.line([W - M - text_w(cat, tagf) - 14, y_mid - 4, W - M - text_w(cat, tagf) - 4, y_mid - 4],
           fill=AMBER_DIM, width=2)
    y += rh + gap

# ---- footer -----------------------------------------------------------------
d.line([M, H - foot_h + 6, W - M, H - foot_h + 6], fill=AMBER, width=2)
d.text((M, H - foot_h + 16), "28.11.2026", font=font(14, bold=True),
       fill=AMBER)
foot = "SOURCES: Xinhua · Reuters · GuruFocus · Adobe · MarketReview · Guardian · BBC · France 24 · Al Jazeera · AP · Concacaf · swissinfo · CoinDesk"
d.text((M, H - foot_h + 30), foot, font=font(13, bold=False), fill=DIM)

out = os.environ.get("NEWS_OUT",
                     os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"))
img.save(out, "PNG", optimize=True)
print("wrote", out, img.size, os.path.getsize(out), "bytes")
