"""Generates the YTswift app icon in every accent colour, plus logo.png and ytswift.ico.

    python tools/accent_icons.py

Writes assets/accent/<rrggbb>.ico (Windows: window, taskbar, shortcuts) and
assets/accent/<rrggbb>.png (Linux menu icon). The gradient
math matches `accent_stops` in src/ui/app_icon.rs, so the in-app logo looks the same.
"""
import colorsys
import os
import shutil
from PIL import Image, ImageDraw

ACCENTS = [0xFF0033, 0xF0307E, 0xAB47BC, 0x3EA6FF, 0x00BFA5, 0x2BA640, 0xFFA000]
BRAND = 0xFF0033
ROOT = os.path.join(os.path.dirname(__file__), "..")
ASSETS = os.path.join(ROOT, "assets")
OUT = os.path.join(ASSETS, "accent")
S = 1024  # drawn large, scaled down for smooth edges
ICO_SIZES = [(16, 16), (20, 20), (24, 24), (32, 32), (40, 40), (48, 48), (64, 64), (128, 128), (256, 256)]


def rgb(c):
    return ((c >> 16) & 255, (c >> 8) & 255, c & 255)


def hsl_shift(c, dh, sk, lk):
    r, g, b = (x / 255 for x in rgb(c))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    h = (h + dh / 360.0) % 1.0
    s = max(0.0, min(1.0, s * sk))
    l = max(0.0, min(1.0, l * lk))
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return (round(r * 255), round(g * 255), round(b * 255))


def stops(accent):
    if accent == BRAND:
        return [rgb(0xFF4D5E), rgb(0xFF0033), rgb(0xA8002C)]
    return [hsl_shift(accent, -12, 1.0, 1.18), rgb(accent), hsl_shift(accent, 32, 0.95, 0.72)]


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(st):
    img = Image.new("RGB", (S, S))
    px = img.load()
    for y in range(S):
        for x in range(S):
            t = (x + y) / (2 * (S - 1))
            px[x, y] = lerp(st[0], st[1], t * 2) if t < 0.5 else lerp(st[1], st[2], (t - 0.5) * 2)
    return img


def dark_bg():
    img = Image.new("RGB", (S, S))
    px = img.load()
    c0, c1 = (0x1E, 0x22, 0x30), (0x0E, 0x10, 0x17)
    for y in range(S):
        for x in range(S):
            t = (x + y) / (2 * (S - 1))
            px[x, y] = lerp(c0, c1, t)
    return img


def logo(accent, grad_accent, grad_dark):
    k = S / 64
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    # Outer circular accent ring
    ring_mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(ring_mask).ellipse([2 * k, 2 * k, 62 * k, 62 * k], fill=255)
    out.paste(grad_accent, (0, 0), ring_mask)

    # Inner dark circular medallion
    bg_mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(bg_mask).ellipse([5.5 * k, 5.5 * k, 58.5 * k, 58.5 * k], fill=255)
    bg_layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bg_layer.paste(grad_dark, (0, 0), bg_mask)
    out.alpha_composite(bg_layer)

    # Subtle accent glow bolt behind the play arrow
    bolt_mask = Image.new("L", (S, S), 0)
    bolt_pts = [(29 * k, 14 * k), (18 * k, 33 * k), (28 * k, 33 * k), (25 * k, 50 * k), (46 * k, 28 * k), (34 * k, 28 * k)]
    ImageDraw.Draw(bolt_mask).polygon(bolt_pts, fill=int(255 * 0.28))
    bolt_layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bolt_layer.paste(grad_accent, (0, 0), bolt_mask)
    out.alpha_composite(bolt_layer)

    # White kinetic forward play arrow (notched tail)
    d = ImageDraw.Draw(out)
    arrow = [(21 * k, 17 * k), (49 * k, 32 * k), (21 * k, 47 * k), (26 * k, 32 * k)]
    d.polygon(arrow, fill=(255, 255, 255, 255))
    d.line(arrow + [arrow[0]], fill=(255, 255, 255, 255), width=int(round(2.2 * k)), joint="curve")
    r = 1.1 * k
    for (x, y) in arrow:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255))

    # Accent swift tail chevron nested into the notch
    tail_mask = Image.new("L", (S, S), 0)
    tail = [(26 * k, 32 * k), (15 * k, 24 * k), (21 * k, 32 * k), (15 * k, 40 * k)]
    ImageDraw.Draw(tail_mask).polygon(tail, fill=255)
    tail_layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    tail_layer.paste(grad_accent, (0, 0), tail_mask)
    out.alpha_composite(tail_layer)

    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    grad_dark = dark_bg()
    for a in ACCENTS:
        img = logo(a, gradient(stops(a)), grad_dark).resize((256, 256), Image.LANCZOS)
        name = f"{a:06x}"
        img.save(os.path.join(OUT, name + ".png"))
        img.save(os.path.join(OUT, name + ".ico"), sizes=ICO_SIZES)
        print("wrote", name)

    brand_png = os.path.join(OUT, f"{BRAND:06x}.png")
    brand_ico = os.path.join(OUT, f"{BRAND:06x}.ico")
    shutil.copyfile(brand_png, os.path.join(ASSETS, "logo.png"))
    shutil.copyfile(brand_ico, os.path.join(ASSETS, "ytswift.ico"))
    mobile_icon = os.path.join(ROOT, "mobile", "android", "assets", "icon.png")
    if os.path.isdir(os.path.dirname(mobile_icon)):
        shutil.copyfile(brand_png, mobile_icon)
    print("updated logo.png and ytswift.ico")


if __name__ == "__main__":
    main()
