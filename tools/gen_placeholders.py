#!/usr/bin/env python3
"""Generate placeholder Whot card art + background + logo so the Defold
project builds and runs out of the box. Replace these by running
tools/slice_cards.py on your real whot.webp sheet."""
import os, math, sys
from PIL import Image, ImageDraw, ImageFont

OUT_CARDS = os.path.join(os.path.dirname(__file__), "..", "assets", "images", "cards")
OUT_UI    = os.path.join(os.path.dirname(__file__), "..", "assets", "images", "ui")
os.makedirs(OUT_CARDS, exist_ok=True)
os.makedirs(OUT_UI, exist_ok=True)

W, H = 200, 224

# OS-Agnostic Font Finder
def get_system_font():
    if sys.platform == "darwin":  # macOS
        mac_fonts = [
            "/Library/Fonts/Arial.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/System/Library/Fonts/Helvetica.ttc"
        ]
        for font in mac_fonts:
            if os.path.exists(font):
                return font
    elif sys.platform == "win32":  # Windows
        return "arial.ttf"
    
    # Fallback to the original Linux path
    return "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

FONT = get_system_font()

SHAPE_COLOR = {
    "C": (220, 60, 60),    # Circle  - red
    "T": (60, 110, 220),   # Triangle- blue
    "X": (70, 170, 90),    # Cross   - green
    "S": (150, 80, 200),   # Square  - purple
    "R": (230, 150, 40),   # Star    - orange
    "W": (30, 30, 30),     # Whot    - dark
}

# (value, shape) for every card present on the sheet
CARDS = []
for s, vals in [
    ("C", [1,2,3,4,5,7,8,10,11,12,13,14]),
    ("T", [1,2,3,4,5,7,8,10,11,12,13,14]),
    ("S", [1,2,3,5,7,10,11,13,14]),
    ("X", [1,2,3,5,7,10,11,13,14]),
    ("R", [1,2,3,4,5,7,8]),
]:
    for v in vals:
        CARDS.append((v, s))
CARDS.append((20, "W"))

def rounded_card(bg=(250, 250, 248), border=(40, 40, 40)):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([2, 2, W-3, H-3], radius=18, fill=bg, outline=border, width=4)
    return img, d

def draw_shape(d, cx, cy, r, shape, color):
    if shape == "C":
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color)
    elif shape == "T":
        d.polygon([(cx, cy-r), (cx-r, cy+r), (cx+r, cy+r)], fill=color)
    elif shape == "S":
        d.rectangle([cx-r, cy-r, cx+r, cy+r], fill=color)
    elif shape == "X":
        t = r * 0.45
        d.rectangle([cx-t, cy-r, cx+t, cy+r], fill=color)
        d.rectangle([cx-r, cy-t, cx+r, cy+t], fill=color)
    elif shape == "R":
        pts = []
        for i in range(10):
            ang = -math.pi/2 + i * math.pi/5
            rad = r if i % 2 == 0 else r*0.45
            pts.append((cx + rad*math.cos(ang), cy + rad*math.sin(ang)))
        d.polygon(pts, fill=color)
    elif shape == "W":
        f = ImageFont.truetype(FONT, 40)
        d.text((cx, cy), "WHOT", font=f, fill=color, anchor="mm")

def make_card(v, s):
    color = SHAPE_COLOR[s]
    img, d = rounded_card()
    if s == "W":
        for i, col in enumerate(SHAPE_COLOR.values()):
            if i >= 5: break
        draw_shape(d, W//2, H//2 - 6, 46, "W", (30,30,30))
        f = ImageFont.truetype(FONT, 30)
        d.text((W//2, 40), "20", font=f, fill=(30,30,30), anchor="mm")
        d.text((W//2, H-34), "20", font=f, fill=(30,30,30), anchor="mm")
    else:
        f = ImageFont.truetype(FONT, 34)
        label = str(v)
        d.text((26, 22), label, font=f, fill=color, anchor="mm")
        d.text((W-26, H-26), label, font=f, fill=color, anchor="mm")
        draw_shape(d, W//2, H//2, 46, s, color)
    img.save(os.path.join(OUT_CARDS, f"{v}{s}.png"))

def make_back():
    img, d = rounded_card(bg=(35, 60, 110), border=(20, 30, 60))
    for gx in range(0, W, 22):
        d.line([(gx, 0), (gx+H, H)], fill=(60, 90, 150), width=3)
        d.line([(gx, H), (gx+H, 0)], fill=(60, 90, 150), width=3)
    img2, d2 = rounded_card(bg=(35, 60, 110), border=(20, 30, 60))
    img2.paste(img, (0,0), img)
    f = ImageFont.truetype(FONT, 30)
    d2 = ImageDraw.Draw(img2)
    d2.ellipse([W//2-44, H//2-44, W//2+44, H//2+44], fill=(245,245,245), outline=(20,30,60), width=4)
    d2.text((W//2, H//2), "W", font=ImageFont.truetype(FONT, 52), fill=(35,60,110), anchor="mm")
    img2.save(os.path.join(OUT_CARDS, "BACK_DEFAULT.png"))

def make_background():
    BG_W = 1280
    BG_H = 720
    
    bg = Image.new("RGBA", (BG_W, BG_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(bg)
    
    for y in range(BG_H):
        t = y / BG_H
        r = int(18 + 10*t); g = int(60 + 25*t); b = int(40 + 15*t)
        d.line([(0, y), (BG_W, y)], fill=(r, g, b))
        
    bg.save(os.path.join(OUT_UI, "background.png"))

def make_logo():
    img = Image.new("RGBA", (256, 256), (0,0,0,0))
    d = ImageDraw.Draw(img)
    d.ellipse([8,8,248,248], fill=(245,245,245), outline=(30,30,30), width=8)
    d.text((128,128), "W", font=ImageFont.truetype(FONT, 150), fill=(35,60,110), anchor="mm")
    img.save(os.path.join(OUT_UI, "logo.png"))

def make_exit():
    img = Image.new("RGBA", (120, 120), (0,0,0,0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([4,4,116,116], radius=20, fill=(180,50,50), outline=(120,20,20), width=4)
    d.line([(40,40),(80,80)], fill=(255,255,255), width=10)
    d.line([(80,40),(40,80)], fill=(255,255,255), width=10)
    img.save(os.path.join(OUT_UI, "exit.png"))

if __name__ == "__main__":
    for v, s in CARDS:
        make_card(v, s)
    make_back()
    make_background()
    make_logo()
    make_exit()
    n = len(os.listdir(OUT_CARDS))
    print(f"Generated {n} card frames + background + logo + exit icon")