"""Generate assets/jarvis.ico and assets/jarvis.png (a glowing cyan orb)."""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent


def make_icon(size: int = 256) -> Image.Image:
    scale = 4  # draw big, then downscale for smooth edges
    s = size * scale
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # rounded dark background
    pad = int(s * 0.04)
    radius = int(s * 0.24)
    d.rounded_rectangle([pad, pad, s - pad, s - pad], radius=radius, fill=(10, 16, 30, 255), outline=(34, 211, 238, 110), width=max(1, int(s * 0.012)))
    # glow
    glow = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    c = s / 2
    r = s * 0.27
    gd.ellipse([c - r * 1.15, c - r * 1.15, c + r * 1.15, c + r * 1.15], fill=(34, 211, 238, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(int(s * 0.06)))
    img = Image.alpha_composite(img, glow)
    # orb body with radial gradient
    orb = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    px = orb.load()
    r_in = s * 0.23
    for y in range(int(c - r_in), int(c + r_in)):
        for x in range(int(c - r_in), int(c + r_in)):
            dx, dy = x - c, y - c
            dist = math.sqrt(dx * dx + dy * dy)
            if dist <= r_in:
                light = max(0.0, 1.0 - math.sqrt((x - c + r_in * 0.32) ** 2 + (y - c + r_in * 0.36) ** 2) / (r_in * 1.9))
                t = light
                col = (
                    int(20 + (190 - 20) * t),
                    int(120 + (245 - 120) * t),
                    int(160 + (255 - 160) * t),
                    255,
                )
                px[x, y] = col
    img = Image.alpha_composite(img, orb)
    return img.resize((size, size), Image.LANCZOS)


def main() -> None:
    sizes = [16, 24, 32, 48, 64, 128, 256]
    imgs = [make_icon(s) for s in sizes]
    imgs[-1].save(HERE / "jarvis.png")
    imgs[-1].save(HERE / "jarvis.ico", format="ICO", sizes=[(s, s) for s in sizes])
    print("Wrote", HERE / "jarvis.ico")


if __name__ == "__main__":
    main()
