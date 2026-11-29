"""Regenerate entry.png (1024x1024) with Pillow -- stdlib + Pillow only.

A newspaper front page, "THE WORLD IN ONE DAY", summing up Sunday
29 November 2026. Six panels, each with a small drawn scene, a headline
and a caption, all verified against reporting published on 29 Nov 2026
(BBC, NYT, Reuters, The Hindu, India Today):

1. ISRAEL -- Netanyahu offers rival Gadi Eisenkot the first turn as prime
   minister in a unity government; coalition talks due Sunday.
2. SPAIN -- general election on Sunday; cost of living and housing
   dominate, and the right could win for the first time in 50 years.
3. CALIFORNIA -- magnitude 5.0 quake off the coast rattles Los Angeles,
   followed by a 4.5 aftershock; smoke seen at Chevron's El Segundo
   refinery.
4. AFGHANISTAN -- explosion at a school in the east kills at least 10
   people and injures more than 100.
5. DAVIS CUP -- Carlos Alcaraz powers Spain into the final with a 2-0
   win over Britain.
6. SAUDI ARABIA -- Saudi Arabia intercepts Houthi missiles claimed
   against Riyadh airport and energy sites.

Run: python3 gen_image.py   (writes entry.png next to this file)
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width, word by word."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def scene_israel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 90, 140))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(30, 55, 95))
    # parliament dome
    d.rectangle([x + w // 2 - 90, y + h - 96, x + w // 2 + 90, y + h - 34], fill=(210, 220, 235))
    d.pieslice([x + w // 2 - 45, y + 8, x + w // 2 + 45, y + 62], 180, 360, fill=(210, 220, 235))
    d.rectangle([x + w // 2 - 4, y - 2, x + w // 2 + 4, y + 16], fill=(210, 220, 235))
    # two figures at podiums, shaking hands
    for fx, col in ((x + w // 2 - 78, (240, 240, 240)), (x + w // 2 + 78, (180, 200, 225))):
        d.ellipse([fx - 13, y + h - 78, fx + 13, y + h - 52], fill=(232, 190, 150))
        d.polygon([(fx - 20, y + h - 52), (fx + 20, y + h - 52), (fx + 14, y + h - 34), (fx - 14, y + h - 34)], fill=col)
    d.line([x + w // 2 - 58, y + h - 58, x + w // 2 + 58, y + h - 58], fill=(232, 190, 150), width=5)


def scene_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 30, 35))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 20, 25))
    # ballot box in Spanish red/yellow
    bx, by, bw, bh = x + w // 2 - 70, y + 52, 140, 62
    d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 196, 0))
    d.rectangle([bx, by, bx + bw, by + 16], fill=(170, 30, 35))
    d.rectangle([bx + bw // 2 - 22, by + 5, bx + bw // 2 + 22, by + 11], fill=(20, 20, 20))
    # ballot paper going in
    d.polygon([(bx + 18, by - 34), (bx + 62, by - 34), (bx + 62, by + 2), (bx + 18, by + 2)], fill=(255, 255, 255))
    d.line([bx + 26, by - 24, bx + 54, by - 24], fill=(170, 30, 35), width=3)
    d.line([bx + 26, by - 14, bx + 46, by - 14], fill=(170, 30, 35), width=3)
    # big check mark
    d.line([x + 26, y + h - 52, x + 48, y + h - 30, x + 92, y + h - 78], fill=(255, 255, 255), width=7)


def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 180))
    # skyline
    for i, bh in enumerate((58, 84, 66, 96, 74)):
        sx = x + 30 + i * 86
        d.rectangle([sx, y + h - 40 - bh, sx + 64, y + h - 40], fill=(90, 80, 70))
    d.rectangle([x, y + h - 40, x + w, y + h], fill=(70, 60, 50))
    # crack zigzag through the ground
    pts = [(x + 60, y + h - 40), (x + 110, y + h - 18), (x + 160, y + h - 34),
           (x + 230, y + h - 10), (x + 300, y + h - 30), (x + 380, y + h - 12),
           (x + 440, y + h - 26)]
    d.line(pts, fill=(20, 20, 20), width=6, joint="curve")
    # seismograph line
    pts = [(x + 10, y + 26), (x + 60, y + 26), (x + 90, y + 12), (x + 120, y + 44),
           (x + 150, y + 8), (x + 185, y + 46), (x + 215, y + 26), (x + 300, y + 26),
           (x + 330, y + 14), (x + 360, y + 40), (x + 390, y + 26), (x + w - 10, y + 26)]
    d.line(pts, fill=(170, 30, 35), width=4, joint="curve")
    d.text((x + w - 108, y + 44), "M 5.0", font=font(SANS_B, 26), fill=(170, 30, 35))


def scene_school(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
    # schoolhouse
    d.rectangle([x + 110, y + 58, x + w - 110, y + h - 22], fill=(214, 196, 160))
    d.polygon([(x + 92, y + 60), (x + w // 2, y + 14), (x + w - 92, y + 60)], fill=(120, 40, 35))
    d.rectangle([x + w // 2 - 14, y + h - 58, x + w // 2 + 14, y + h - 22], fill=(70, 50, 40))
    for wx in (x + 132, x + w - 168):
        d.rectangle([wx, y + 76, wx + 30, y + 100], fill=(52, 58, 74))
    # candle of remembrance
    d.rectangle([x + 34, y + h - 52, x + 48, y + h - 22], fill=(240, 240, 230))
    d.ellipse([x + 34, y + h - 66, x + 48, y + h - 48], fill=(255, 190, 60))
    d.ellipse([x + 38, y + h - 60, x + 44, y + h - 52], fill=(255, 230, 120))


def scene_tennis(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(46, 125, 70))
    d.rectangle([x + 40, y + 18, x + w - 40, y + h - 18], outline=(255, 255, 255), width=4)
    d.line([x + w // 2, y + 18, x + w // 2, y + h - 18], fill=(255, 255, 255), width=4)
    d.line([x + 40, y + h // 2, x + w - 40, y + h // 2], fill=(255, 255, 255), width=3)
    # ball with motion trail
    for i, r in enumerate((26, 20, 14)):
        cx = x + w - 110 - i * 46
        d.ellipse([cx - r, y + 34 - r, cx + r, y + 34 + r], fill=(210, 225, 40))
    d.arc([x + w - 136, y + 8, x + w - 84, y + 60], 300, 60, fill=(120, 140, 20), width=3)
    # racket
    d.ellipse([x + 52, y + h - 78, x + 108, y + h - 22], outline=(240, 240, 240), width=6)
    d.line([x + 80, y + h - 50, x + 44, y + h - 8], fill=(200, 170, 120), width=6)


def scene_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 48))
    for sx, sy in ((40, 30), (140, 60), (260, 26), (360, 70), (420, 34)):
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # rising missile trails
    d.line([x + 90, y + h - 30, x + 190, y + 40], fill=(255, 190, 60), width=4)
    d.line([x + 330, y + h - 30, x + 260, y + 52], fill=(255, 190, 60), width=4)
    # intercept bursts
    for cx, cy in ((x + 190, y + 40), (x + 260, y + 52)):
        for dx, dy in ((0, -16), (11, -11), (16, 0), (11, 11), (0, 16), (-11, 11), (-16, 0), (-11, -11)):
            d.line([cx, cy, cx + dx, cy + dy], fill=(255, 220, 120), width=4)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 240, 180))
    # city skyline
    for i, bh in enumerate((34, 52, 40, 58)):
        sx = x + 30 + i * 108
        d.rectangle([sx, y + h - 26 - bh, sx + 70, y + h - 26], fill=(8, 12, 30))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(8, 12, 30))


PANELS = [
    ("ISRAEL", (58, 90, 140), scene_israel,
     "Netanyahu offers rival first turn as PM",
     "Unity-government offer: Eisenkot would lead first; coalition talks due Sunday."),
    ("SPAIN", (170, 30, 35), scene_spain,
     "Spain votes in a general election",
     "Cost of living and housing dominate; the right could win for the first time in 50 years."),
    ("CALIFORNIA", (170, 30, 35), scene_quake,
     "Magnitude 5.0 quake rattles Los Angeles",
     "Offshore tremor and a 4.5 aftershock; smoke seen at El Segundo refinery."),
    ("AFGHANISTAN", (52, 58, 74), scene_school,
     "Blast at school kills at least 10",
     "Explosion in eastern Afghanistan injures more than 100, officials say."),
    ("DAVIS CUP", (46, 125, 70), scene_tennis,
     "Alcaraz sends Spain into the final",
     "Spain beat Britain 2\u20130 in the semi-final; Alcaraz won the decisive rubber."),
    ("SAUDI ARABIA", (16, 22, 48), scene_missile,
     "Saudi intercepts Houthi missiles",
     "Houthis claim attacks on Riyadh airport and energy sites; defences intercept."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 124], fill=GOLD)
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 56)
    d.text(((W - d.textlength(title, font=tf)) / 2, 12), title, font=tf, fill=(247, 242, 231))
    sub = "SUNDAY  \u2022  29 NOVEMBER 2026  \u2022  WORLD NEWS IN ONE IMAGE"
    sf = font(SANS_B, 21)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 80), sub, font=sf, fill=GOLD)
    # Grid of six panels
    margin, gap = 24, 16
    pw = (W - 2 * margin - gap) // 2
    ph = 272
    y0 = 140
    for i, (kicker, colour, scene, headline, caption) in enumerate(PANELS):
        px = margin + (i % 2) * (pw + gap)
        py = y0 + (i // 2) * (ph + gap)
        d.rectangle([px, py, px + pw, py + ph], fill=(255, 255, 255), outline=(180, 175, 165), width=2)
        scene(d, px + 2, py + 2, pw - 4, 128)
        d.text((px + 16, py + 140), kicker, font=font(SANS_B, 17), fill=colour)
        hl = wrap(d, headline, font(SANS_B, 25), pw - 32)
        yy = py + 164
        for line in hl[:2]:
            d.text((px + 16, yy), line, font=font(SANS_B, 25), fill=INK)
            yy += 30
        cap = wrap(d, caption, font(SANS, 17), pw - 32)
        yy = py + 164 + 30 * len(hl[:2]) + 2
        for line in cap[:2]:
            d.text((px + 16, yy), line, font=font(SANS, 17), fill=(70, 70, 70))
            yy += 22
    # Footer
    fy = H - 30
    foot = "29 NOVEMBER 2026  \u2022  Sources: BBC, The New York Times, Reuters, The Hindu"
    ff = font(SANS, 16)
    d.text(((W - d.textlength(foot, font=ff)) / 2, fy), foot, font=ff, fill=(110, 105, 95))
    img.save("entry.png", "PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
