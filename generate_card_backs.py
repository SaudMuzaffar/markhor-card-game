#!/usr/bin/env python3
"""Generate the 3 Markhor card BACKS as poker-sized PNGs (procedural vector art)."""
import os, math
from PIL import Image, ImageDraw, ImageFilter

OUT = "/home/saudmuzaffar/Downloads/Marhor/Markhor"
os.makedirs(OUT, exist_ok=True)
W, H = 750, 1050
CX, CY = W / 2, H / 2

def base(bg):
    img = Image.new("RGB", (W, H), bg)
    return img, ImageDraw.Draw(img)

def save(img, name):
    img.save(os.path.join(OUT, name), "PNG", dpi=(300, 300))
    return name

# ----------------------------------------------------------------------
# 1. MARKHOR MASTER BACK - forest green, gold geometric mountains + markhor
# ----------------------------------------------------------------------
def markhor_back():
    GREEN = (15, 46, 38)
    GREEN2 = (22, 64, 52)
    GOLD = (201, 162, 78)
    GOLD_D = (150, 117, 48)
    img, d = base(GREEN)

    # subtle vertical gradient panel
    grad = Image.new("RGB", (W, H), GREEN)
    gd = ImageDraw.Draw(grad)
    for y in range(H):
        t = y / H
        c = (int(15 + 12 * t), int(46 + 22 * t), int(38 + 16 * t))
        gd.line([(0, y), (W, y)], fill=c)
    img.paste(grad, (0, 0))
    d = ImageDraw.Draw(img)

    # gold geometric mountain outlines (layered triangles)
    def mtn(cx, baseY, w, h, col, wd):
        d.line([(cx - w, baseY), (cx, baseY - h), (cx + w, baseY)], fill=col, width=wd)
        # inner ridge
        d.line([(cx, baseY - h), (cx + w * 0.35, baseY - h * 0.45)], fill=col, width=max(1, wd - 1))
    mtn(CX, 720, 300, 360, GOLD_D, 3)
    mtn(CX - 180, 720, 200, 240, GOLD_D, 2)
    mtn(CX + 190, 720, 220, 260, GOLD_D, 2)
    # rocky edge ground
    d.polygon([(0, 720), (120, 690), (260, 715), (430, 685),
               (600, 712), (W, 690), (W, H), (0, H)], fill=GREEN2)
    d.line([(0, 720), (120, 690), (260, 715), (430, 685),
            (600, 712), (W, 690), (W, H)], fill=GOLD_D, width=2)

    # --- stylised Markhor silhouette (centered, standing on edge) ---
    bx, by = CX, 690  # feet baseline
    sil = []
    # body as filled polygon
    body = [(bx - 70, by - 150), (bx - 78, by - 110), (bx - 60, by - 60),
            (bx - 55, by - 5), (bx - 38, by - 5), (bx - 40, by - 60),
            (bx + 30, by - 62), (bx + 30, by - 5), (bx + 48, by - 5),
            (bx + 50, by - 70), (bx + 70, by - 120), (bx + 60, by - 165),
            (bx + 30, by - 185)]
    d.polygon(body, fill=GOLD)
    # neck + head
    d.polygon([(bx + 30, by - 185), (bx + 70, by - 250), (bx + 95, by - 250),
               (bx + 100, by - 225), (bx + 75, by - 205), (bx + 55, by - 180)],
              fill=GOLD)
    # beard
    d.polygon([(bx + 78, by - 210), (bx + 86, by - 175), (bx + 96, by - 208)], fill=GOLD)
    # spiral horns (the markhor signature) - two twisted arcs
    for side in (0, 1):
        ox = bx + 80
        oy = by - 250
        pts = []
        for i in range(0, 220, 6):
            ang = math.radians(i)
            r = 8 + i * 0.42
            px = ox + (1 if side else 1) * r * math.sin(ang) * (1 - 0.15 * side)
            py = oy - r * math.cos(ang) * 0.62 - i * 0.25
            px += side * 14
            pts.append((px, py))
        d.line(pts, fill=GOLD, width=7, joint="curve")
    # legs accent lines
    for lx in (bx - 55, bx - 40, bx + 30, bx + 48):
        d.line([(lx, by - 30), (lx, by - 4)], fill=GOLD_D, width=2)

    # ornate gold border frame
    for off, wd in ((34, 4), (48, 2)):
        d.rounded_rectangle([off, off, W - off, H - off], radius=30,
                            outline=GOLD, width=wd)
    # corner diamonds
    for cxp, cyp in [(64, 64), (W - 64, 64), (64, H - 64), (W - 64, H - 64)]:
        d.polygon([(cxp, cyp - 13), (cxp + 13, cyp), (cxp, cyp + 13), (cxp - 13, cyp)],
                  fill=GOLD)
    return save(img, "37_Markhor_Master_Card_Back.png")

# ----------------------------------------------------------------------
# 2. DESI RULES BACK - Pakistani truck art inspired border
# ----------------------------------------------------------------------
def desi_back():
    CREAM = (252, 246, 224)
    YELLOW = (255, 201, 30)
    PINK = (240, 38, 133)
    CYAN = (28, 188, 207)
    GREEN = (20, 158, 96)
    RED = (214, 40, 40)
    NAVY = (28, 35, 82)
    img, d = base(NAVY)

    # layered colour border bands
    bands = [(18, RED), (34, YELLOW), (50, GREEN), (66, PINK), (82, CYAN)]
    for off, col in bands:
        d.rectangle([off, off, W - off, H - off], outline=col, width=16)
    d.rectangle([98, 98, W - 98, H - 98], fill=CREAM)

    # scalloped semicircles along inner frame
    def scallop(edge):
        step = 56
        r = 26
        if edge in ("top", "bottom"):
            y = 98 if edge == "top" else H - 98
            for x in range(98 + step // 2, W - 98, step):
                col = [PINK, YELLOW, CYAN, GREEN][(x // step) % 4]
                d.pieslice([x - r, y - r, x + r, y + r],
                           0 if edge == "top" else 180,
                           180 if edge == "top" else 360, fill=col)
        else:
            x = 98 if edge == "left" else W - 98
            for y in range(98 + step // 2, H - 98, step):
                col = [CYAN, GREEN, PINK, YELLOW][(y // step) % 4]
                d.pieslice([x - r, y - r, x + r, y + r],
                           270 if edge == "left" else 90,
                           90 if edge == "left" else 270, fill=col)
    for e in ("top", "bottom", "left", "right"):
        scallop(e)

    # corner floral rosettes
    def rosette(cx, cy, R):
        for k in range(8):
            a = math.radians(k * 45)
            px = cx + R * math.cos(a)
            py = cy + R * math.sin(a)
            col = [PINK, YELLOW][k % 2]
            d.ellipse([px - R * 0.45, py - R * 0.45, px + R * 0.45, py + R * 0.45], fill=col)
        d.ellipse([cx - R * 0.5, cy - R * 0.5, cx + R * 0.5, cy + R * 0.5], fill=CYAN)
        d.ellipse([cx - R * 0.22, cy - R * 0.22, cx + R * 0.22, cy + R * 0.22], fill=RED)
    for cxp, cyp in [(150, 150), (W - 150, 150), (150, H - 150), (W - 150, H - 150)]:
        rosette(cxp, cyp, 34)

    # central symmetrical medallion
    d.ellipse([CX - 150, CY - 150, CX + 150, CY + 150], fill=YELLOW, outline=RED, width=8)
    # petal ring (peacock-feather-ish teardrops)
    for k in range(12):
        a = math.radians(k * 30)
        px = CX + 110 * math.cos(a)
        py = CY + 110 * math.sin(a)
        col = [GREEN, CYAN, PINK][k % 3]
        d.ellipse([px - 26, py - 26, px + 26, py + 26], fill=col)
    d.ellipse([CX - 78, CY - 78, CX + 78, CY + 78], fill=PINK, outline=CREAM, width=5)
    d.ellipse([CX - 44, CY - 44, CX + 44, CY + 44], fill=CYAN)
    d.ellipse([CX - 16, CY - 16, CX + 16, CY + 16], fill=YELLOW)
    # little floral motifs above & below medallion (vertical symmetry)
    for dy in (-250, 250):
        for k in range(6):
            a = math.radians(k * 60)
            px = CX + 28 * math.cos(a)
            py = CY + dy + 28 * math.sin(a)
            d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=[GREEN, PINK][k % 2])
        d.ellipse([CX - 15, CY + dy - 15, CX + 15, CY + dy + 15], fill=YELLOW)
    return save(img, "38_Desi_Rules_Card_Back.png")

# ----------------------------------------------------------------------
# 3. JURMANA BACK - vintage red challan / police ticket
# ----------------------------------------------------------------------
def jurmana_back():
    OFFW = (240, 232, 216)
    RED = (168, 28, 28)
    RED_D = (120, 18, 18)
    img, d = base(OFFW)

    # red header & footer bands
    d.rectangle([0, 0, W, 150], fill=RED)
    d.rectangle([0, H - 150, W, H], fill=RED)
    # bold double border
    d.rectangle([26, 26, W - 26, H - 26], outline=RED, width=10)
    d.rectangle([46, 46, W - 46, H - 46], outline=RED_D, width=3)

    # perforated edge effect (top & bottom inside bands)
    for x in range(40, W - 30, 30):
        d.ellipse([x - 6, 156, x + 6, 168], fill=OFFW)
        d.ellipse([x - 6, H - 168, x + 6, H - 156], fill=OFFW)

    # faint repeating diagonal "VOID/challan" line texture
    tex = Image.new("RGB", (W, H), OFFW)
    td = ImageDraw.Draw(tex)
    for i in range(-H, W, 46):
        td.line([(i, 0), (i + H, H)], fill=(225, 214, 194), width=8)
    tex = tex.filter(ImageFilter.GaussianBlur(1))
    # blend texture only in the central off-white area
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.rectangle([60, 175, W - 60, H - 175], fill=110)
    img.paste(tex, (0, 0), mask)
    d = ImageDraw.Draw(img)

    # central concentric "official stamp" motif
    for r, col, wd in [(150, RED, 8), (120, RED_D, 4), (84, RED, 6)]:
        d.ellipse([CX - r, CY - r, CX + r, CY + r], outline=col, width=wd)
    # starburst inside stamp
    for k in range(16):
        a = math.radians(k * 22.5)
        d.line([(CX + 30 * math.cos(a), CY + 30 * math.sin(a)),
                (CX + 78 * math.cos(a), CY + 78 * math.sin(a))], fill=RED, width=5)
    d.ellipse([CX - 26, CY - 26, CX + 26, CY + 26], fill=RED)
    # ticks around stamp ring (like a seal)
    for k in range(36):
        a = math.radians(k * 10)
        d.line([(CX + 132 * math.cos(a), CY + 132 * math.sin(a)),
                (CX + 148 * math.cos(a), CY + 148 * math.sin(a))], fill=RED_D, width=3)

    # smaller corner stamp motifs (repeating)
    def mini(cx, cy):
        for r, wd in [(46, 5), (30, 3)]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=RED, width=wd)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED)
    for cxp, cyp in [(150, 320), (W - 150, 320), (150, H - 320), (W - 150, H - 320)]:
        mini(cxp, cyp)

    # bold bars in header/footer bands
    for yb in (75, H - 75):
        d.line([(70, yb), (W - 70, yb)], fill=OFFW, width=6)
        d.line([(70, yb - 22), (W - 70, yb - 22)], fill=(255, 255, 255), width=3)
        d.line([(70, yb + 22), (W - 70, yb + 22)], fill=(255, 255, 255), width=3)
    return save(img, "39_Jurmana_Card_Back.png")

made = [markhor_back(), desi_back(), jurmana_back()]
print("Generated card backs:")
for m in made:
    print("  ", m)
