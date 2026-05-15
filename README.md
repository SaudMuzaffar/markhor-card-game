# Markhor — The Desi Party Card Game

A printable party card game built around Pakistani/South Asian humour, social
challenges, and friendly penalties ("Jurmana"). This project takes the game's
card data and turns it into a complete, print-ready deck of card images.

---

## 1. What This Project Is (for everyone)

**Markhor** is a party game you play with friends and family. Players draw
cards that tell them to do something — strike a pose, copy a player, follow a
"Desi Rule", or take a penalty. Collect 7 penalty (Jurmana) cards and you're
out.

This project produced the **full visual deck**: every card in the game as its
own image file, ready to be printed, cut, and played with — or used in a
digital version of the game.

### The deck has three groups

- **Markhor Master** — the action cards: Master roles, mini activities, and
  quick physical actions.
- **Desi Rules** — extra rules that get added to the game to make it harder and
  funnier (e.g. "No English", "Whisper everything like a scandal").
- **Jurmana** — the penalty card. Collect too many and you lose.

### What was created

- **36 front cards** — one image per card, colour-coded by category, each with
  a matching icon, the card title, and its instructions.
- **3 card backs** — one decorative back design per group (Markhor Master,
  Desi Rules, Jurmana), so the deck looks finished and the groups are easy to
  tell apart face-down.
- **Total: 39 print-ready images.**

### Where it can be used

- **Print & play** — send the images to a print shop or home printer, cut them
  out, and play.
- **Digital game** — drop the images straight into a phone or web app version.
- **Prototyping** — quickly test rule changes by editing the data and
  regenerating the whole deck in seconds.

### How it was done, in plain terms

We started with a simple list describing every card — its name, its group, its
icon, and its instructions. A small program reads that list and "draws" each
card automatically: it lays out the colours, places the icon, writes the text,
and saves the finished card as an image. Doing this by hand in a design tool
would take hours and be hard to keep consistent — the program does all 39 in a
few seconds, and every card looks like it belongs to the same family.

---

## 2. Project Scope, Architecture & Execution

### Scope

Convert structured card data (provided as JSON) into a consistent, print-ready
set of PNG images — both card fronts and card backs — at standard playing-card
dimensions, with no manual design work per card.

### Design decisions

- **Style:** "Vibrant desi" — warm cream cards, bold category colours,
  decorative frames.
- **Icons:** each card's text icon description is mapped to the closest emoji,
  rendered as colour artwork.
- **Dimensions:** 750 × 1050 px — that's 2.5" × 3.5" at 300 DPI, the standard
  poker card size, so output is genuinely print-ready.
- **Card backs:** drawn procedurally as vector-style art (shapes, not
  AI-generated illustration), keeping everything reproducible from code.

### Architecture

The project is intentionally small and file-based — no framework, no build
step.

```
Marhor/
├── generate_cards.py        # builds the 36 card FRONTS
├── generate_card_backs.py   # builds the 3 card BACKS
├── README.md                # this file
└── Markhor/                 # OUTPUT — 39 generated PNGs
    ├── 01_Markhor_Master.png ... 36_JURMANA.png
    └── 37..39_*_Card_Back.png
```

Both scripts follow the same pipeline:

1. **Data** — card definitions are embedded directly in the script as a list of
   tuples (deck, type, title, emoji, text). For the backs, each card has a
   design description that is interpreted into drawing instructions.
2. **Theme lookup** — each card *type* (Master / Activity / Action / Rule /
   Penalty) maps to a colour theme (accent, header band, ink colour).
3. **Render** — using the Pillow (`PIL`) imaging library, each card is composed
   layer by layer: background, inner panel, header band, icon badge, title,
   divider, body text, footer.
4. **Save** — exported as PNG with embedded 300 DPI metadata into the `Markhor/`
   folder, with zero-padded numeric filenames for stable ordering.

### Key technical details

- **Library:** Python 3 + Pillow 10.x. No other dependencies.
- **Fonts:** DejaVu Sans / DejaVu Sans Bold for text; **Noto Color Emoji** for
  icon glyphs. Emoji are rendered with `embedded_color=True` onto a temporary
  canvas, cropped to their bounding box, and resized with LANCZOS resampling so
  they stay crisp at any size.
- **Text wrapping:** a small helper measures word widths with
  `draw.textlength()` and wraps lines to fit the card width — so long
  instructions never overflow.
- **Card backs:** built purely from primitive shapes — polygons, ellipses,
  pieslices, lines, rounded rectangles — plus a Gaussian-blur texture pass and a
  mask blend for the Jurmana "distressed paper" effect. This keeps the art
  100% reproducible: re-running the script always gives identical output.

### Execution / How to run it

Requirements: Python 3 and Pillow.

```bash
pip install pillow            # one-time setup

python3 generate_cards.py        # → 36 front PNGs in Markhor/
python3 generate_card_backs.py   # → 3 back PNGs in Markhor/
```

Each script prints a summary of what it created. Output paths are absolute
inside the scripts — adjust the `OUT` variable at the top of each file if you
move the project.

### How to extend it

- **Edit a card's text or icon:** change the relevant tuple in the `CARDS` list
  in `generate_cards.py` and re-run.
- **Add new cards:** append more tuples — filenames auto-number.
- **Re-theme a category:** edit the `THEME` dictionary (colours are plain RGB
  tuples).
- **Change card size:** edit `W, H` at the top of the script; everything is
  positioned relative to those values.
- **Restyle a card back:** each back is its own self-contained function
  (`markhor_back`, `desi_back`, `jurmana_back`) — edit the shapes and colours
  there.

### Known limitations

- Card backs are geometric/vector-style, not hand-illustrated. For richer
  artwork (true truck-art detail, a photoreal Markhor) an image-generation tool
  would be needed.
- Icons are emoji approximations of the written descriptions, not custom
  illustrations.
- Card data is embedded in the scripts rather than read from an external JSON
  file — fine for this size of deck, but worth externalising if the deck grows
  large.
