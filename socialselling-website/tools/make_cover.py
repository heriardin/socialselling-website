"""Buat cover artikel Playbook Socialselling.id (1200x630, JPG).

Pakai:  python make_cover.py "Judul artikel" "Kategori" output.jpg
Warna dan huruf mengikuti design system Social Selling (navy #171938, oranye #f7941d, Roboto).
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf"
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "ss-mark.png")
NAVY, ORANGE, INK, MUTED, WHITE = (23, 25, 56), (247, 148, 29), (35, 31, 32), (208, 200, 190), (255, 255, 255)


def font(size, weight):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([weight, 100])  # Weight, Width
    except Exception:
        pass
    return f


def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def make_cover(title, category, out, W=1200, H=630):
    S = 2  # draw at 2x, downscale for smooth edges
    im = Image.new("RGB", (W * S, H * S), NAVY)
    d = ImageDraw.Draw(im)
    # brand arc, bottom-right
    r = 360 * S
    cx, cy = W * S - 40 * S, H * S + 60 * S
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ORANGE, width=56 * S)
    r2 = 220 * S
    d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), outline=(38, 38, 104), width=36 * S)
    x0 = 72 * S
    # eyebrow
    d.rectangle((x0, 86 * S, x0 + 40 * S, 89 * S), fill=ORANGE)
    d.text((x0 + 56 * S, 74 * S), "B2B OMNICHANNEL PLAYBOOK", font=font(22 * S, 300), fill=MUTED, spacing=0)
    # category pill
    pf = font(22 * S, 700)
    pw = d.textlength(category, font=pf) + 44 * S
    d.rounded_rectangle((x0, 128 * S, x0 + pw, 128 * S + 46 * S), radius=23 * S, fill=ORANGE)
    d.text((x0 + 22 * S, 128 * S + 9 * S), category, font=pf, fill=INK)
    # title: largest size that fits in 3 lines
    max_w = 820 * S
    for size in (72, 66, 60, 54, 48):
        tf = font(size * S, 900)
        lines = wrap(d, title, tf, max_w)
        if len(lines) <= 3:
            break
    y = 214 * S
    for ln in lines:
        d.text((x0, y), ln, font=tf, fill=WHITE)
        y += int(size * 1.12) * S
    # footer: mark + domain
    if os.path.exists(LOGO):
        mk = Image.open(LOGO).convert("RGBA").resize((52 * S, 52 * S), Image.LANCZOS)
        im.paste(mk, (x0, (H - 100) * S), mk)
    d.text((x0 + 68 * S, (H - 92) * S), "socialselling.id", font=font(28 * S, 700), fill=WHITE)
    d.text((x0 + 68 * S, (H - 60) * S), "oleh Heri Ardin", font=font(18 * S, 300), fill=MUTED)
    im = im.resize((W, H), Image.LANCZOS)
    im.save(out, quality=88)
    return out


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    print(make_cover(sys.argv[1], sys.argv[2], sys.argv[3]))
