#!/usr/bin/env python3
"""Generate Markhor game cards as poker-sized PNGs."""
import os, glob, re
from PIL import Image, ImageDraw, ImageFont

OUT = "/home/saudmuzaffar/Downloads/Marhor/Markhor"
os.makedirs(OUT, exist_ok=True)

W, H = 750, 1050  # 2.5x3.5in @ 300dpi

# ---- fonts ----
def find_font(names):
    for n in names:
        hits = glob.glob(f"/usr/share/fonts/**/{n}", recursive=True)
        if hits:
            return hits[0]
    return None

BOLD = find_font(["DejaVuSans-Bold.ttf"])
REG  = find_font(["DejaVuSans.ttf"])
EMOJI = find_font(["NotoColorEmoji.ttf"])

def font(path, size):
    return ImageFont.truetype(path, size)

# ---- colour themes by card type ----
THEME = {
    "Master":   {"accent": (139, 30, 63),  "band": (176, 38, 78),  "ink": (60, 20, 30)},
    "Activity": {"accent": (19, 128, 134), "band": (24, 152, 158), "ink": (15, 55, 58)},
    "Action":   {"accent": (200, 110, 20), "band": (230, 126, 34), "ink": (90, 50, 10)},
    "Rule":     {"accent": (91, 44, 111),  "band": (118, 60, 140), "ink": (45, 22, 55)},
    "Penalty":  {"accent": (192, 30, 30),  "band": (231, 76, 60),  "ink": (90, 15, 15)},
}
CREAM = (253, 246, 227)

# ---- emoji rendering ----
def emoji_img(ch, target):
    ef = font(EMOJI, 109)
    tmp = Image.new("RGBA", (180, 180), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    d.text((10, 10), ch, font=ef, embedded_color=True)
    bbox = tmp.getbbox()
    if bbox:
        tmp = tmp.crop(bbox)
    tmp = tmp.resize((target, target), Image.LANCZOS)
    return tmp

# ---- text wrapping ----
def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=fnt) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def sanitize(s):
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")

# ---- card data (emoji added per icon description) ----
CARDS = [
 ("Markhor Master","Master","Markhor Master","\U0001F918","Put your hands on your head like Markhor horns. The last player to do this gets a new Desi Rule of your choice."),
 ("Markhor Master","Master","Naqal Master","\U0001F435","Choose a player. Whenever you do a specific action, they have 3 seconds to copy you, or they get a Jurmana."),
 ("Markhor Master","Master","Ratta Master","\U0001F4E2","Choose a word and a player. Whenever you say it, they must echo it within 3 seconds, or they get a Jurmana."),
 ("Markhor Master","Master","Phupho Master","\U0001F441","If you ask a question, players must ignore you or answer with a question. A normal answer equals a Jurmana."),
 ("Markhor Master","Master","Angootha Master","\U0001F44D","Place your thumb on the table at any time. The last player to copy you gets a Jurmana."),
 ("Markhor Master","Activity","Bijli Gayi!","\U0001F56F","Uh oh! Load shedding. You must immediately draw a Jurmana card."),
 ("Markhor Master","Activity","Categories","\U0001F4CB","Pick a category. Go clockwise naming items. First to repeat or blank out gets a Jurmana."),
 ("Markhor Master","Activity","Nautanki","\U0001F3AD","Do a simple physical action. The next player copies it and adds one. First to mess up the sequence gets a Jurmana."),
 ("Markhor Master","Activity","Name Game","\u2B50","Name a famous desi person. Next player starts a name with the first letter of the last name. First to fail gets a Jurmana."),
 ("Markhor Master","Activity","Tuk-Bandi","\U0001F3B5","Say a word. Go clockwise rhyming with it. First to repeat or fail gets a Jurmana."),
 ("Markhor Master","Activity","Akkad Bakkad","\u270A","Pick two players to battle in rock, paper, scissors. The loser of best 2-out-of-3 gets a Jurmana."),
 ("Markhor Master","Activity","Dastan","\U0001F4D6","Say one word to start a story. Go clockwise, repeating the whole story and adding one word. First to mess up gets a Jurmana."),
 ("Markhor Master","Action","Ulte Haath","\u2B05\uFE0F","Last player to point left gets a Jurmana."),
 ("Markhor Master","Action","Seedhe Haath","\u27A1\uFE0F","Last player to point right gets a Jurmana."),
 ("Markhor Master","Action","Asmaan Pe Dekho","\u261D\uFE0F","Last player to point at the ceiling gets a Jurmana."),
 ("Markhor Master","Action","Maiz Pe Mukka","\u270B","Last player to slap the table gets a Jurmana."),
 ("Desi Rules","Rule","Blank Rule","\u2B1C",""),
 ("Desi Rules","Rule","No 'Haan' or 'Jee'","\U0001F6AB","You cannot say yes in any language."),
 ("Desi Rules","Rule","No First Names","\U0001F3F7\uFE0F","You must call everyone Bhai, Baji, Uncle, or Aunty."),
 ("Desi Rules","Rule","No Teeth","\U0001F910","You cannot show your teeth (no smiling/laughing with an open mouth)."),
 ("Desi Rules","Rule","The Adaab","\U0001F64F","You must do an 'Adaab' hand gesture before speaking."),
 ("Desi Rules","Rule","Ammi's Glare","\U0001F440","You must keep eye contact with whoever is speaking."),
 ("Desi Rules","Rule","Tameez Se","\U0001F3A9","You must speak in high-formal Urdu (Aap, Janab)."),
 ("Desi Rules","Rule","No Pointing","\U0001F6AB","You cannot point with your fingers (use your chin or lips!)."),
 ("Desi Rules","Rule","The Chai Sip","\u2615","You must pretend to sip hot chai before your turn."),
 ("Desi Rules","Rule","No English","\U0001F524","You cannot use any English words."),
 ("Desi Rules","Rule","The Echo","\U0001F4AC","You must repeat the last word of your own sentence."),
 ("Desi Rules","Rule","Gossip Voice","\U0001F92B","You must whisper everything like it's a neighborhood scandal."),
 ("Desi Rules","Rule","Left Hand Only","\U0001F91A","You can only draw and hold cards with your left hand."),
 ("Desi Rules","Rule","No Phones","\U0001F4F5","Anyone who touches their phone immediately gets a Jurmana."),
 ("Desi Rules","Rule","The Nod","\U0001F646","You must vigorously nod while someone else is taking their turn."),
 ("Desi Rules","Rule","Wah Wah","\u2728","You must say 'Wah Wah' after someone reads a card."),
 ("Desi Rules","Rule","No 'Kyun'","\u2753","You cannot ask 'Why?' or 'Kyun?'."),
 ("Desi Rules","Rule","Statue","\U0001F5FF","You must freeze completely still when it is not your turn."),
 ("Desi Rules","Rule","The Host","\U0001F37D\uFE0F","You must offer food or water to the person on your right before you draw a card."),
 ("Jurmana","Penalty","JURMANA","\u274C","JURMANA! Keep this card in front of you. 7 of these and you are OUT."),
]

def make_card(idx, deck, ctype, title, emoji_ch, text):
    th = THEME[ctype]
    img = Image.new("RGB", (W, H), th["accent"])
    d = ImageDraw.Draw(img)
    # inner cream panel
    m = 28
    d.rounded_rectangle([m, m, W - m, H - m], radius=36, fill=CREAM)
    # thin inner outline
    d.rounded_rectangle([m + 10, m + 10, W - m - 10, H - m - 10],
                        radius=28, outline=th["band"], width=3)
    # header band
    bx0, by0, bx1, by1 = m + 22, m + 22, W - m - 22, m + 122
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=18, fill=th["band"])
    f_deck = font(BOLD, 30)
    f_type = font(REG, 22)
    d.text(((bx0 + bx1) / 2, by0 + 34), deck.upper(), font=f_deck,
           fill=(255, 255, 255), anchor="mm")
    d.text(((bx0 + bx1) / 2, by0 + 74), ctype.upper(), font=f_type,
           fill=(255, 255, 255, 220), anchor="mm")
    # emoji badge
    badge_cy = 370
    br = 130
    d.ellipse([W / 2 - br, badge_cy - br, W / 2 + br, badge_cy + br],
              fill=(255, 255, 255), outline=th["band"], width=6)
    em = emoji_img(emoji_ch, 170)
    img.paste(em, (int(W / 2 - 85), int(badge_cy - 85)), em)
    # title
    f_title = font(BOLD, 46)
    title_y = 560
    tlines = wrap(d, title, f_title, W - 2 * (m + 50))
    for ln in tlines:
        d.text((W / 2, title_y), ln, font=f_title, fill=th["accent"], anchor="mm")
        title_y += 56
    # divider
    dy = title_y + 6
    d.line([W / 2 - 90, dy, W / 2 + 90, dy], fill=th["band"], width=4)
    # body text
    f_body = font(REG, 30)
    body_y = dy + 36
    if text:
        for ln in wrap(d, text, f_body, W - 2 * (m + 56)):
            d.text((W / 2, body_y), ln, font=f_body, fill=th["ink"], anchor="mm")
            body_y += 42
    else:
        d.text((W / 2, body_y + 30), "(Write your own rule!)", font=font(REG, 26),
               fill=(150, 140, 120), anchor="mm")
    # footer
    f_foot = font(BOLD, 22)
    d.text((W / 2, H - m - 46), "M A R K H O R", font=f_foot,
           fill=th["band"], anchor="mm")
    fname = f"{idx:02d}_{sanitize(title)}.png"
    img.save(os.path.join(OUT, fname), "PNG", dpi=(300, 300))
    return fname

made = []
for i, c in enumerate(CARDS, 1):
    made.append(make_card(i, *c))
print(f"Generated {len(made)} cards into {OUT}")
for f in made:
    print(" ", f)
