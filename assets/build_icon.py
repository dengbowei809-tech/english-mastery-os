# -*- coding: utf-8 -*-
"""
Converts the generated artwork into:
- assets/app_icon_original.jpg (backup of original artwork)
- assets/app_icon.png (512x512 RGBA rounded-square Windows 11 style app icon)
- assets/app_icon.ico (multi-size 256/128/64/48/32/16 Windows Desktop ICO)
"""

from __future__ import annotations
import shutil
from pathlib import Path
from PIL import Image, ImageDraw

SRC = Path(r"C:\Users\16569\.gemini\antigravity\brain\fffd3abc-629a-4d5f-a650-8a9d9f1f53d3\english_mastery_os_icon_1797146419906.jpg")
ASSETS_DIR = Path(__file__).resolve().parent
ORIG_COPY = ASSETS_DIR / "app_icon_original.jpg"
PNG_OUT = ASSETS_DIR / "app_icon.png"
ICO_OUT = ASSETS_DIR / "app_icon.ico"


def make_rounded_icon(src_path: Path) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_path, ORIG_COPY)

    img = Image.open(src_path).convert("RGBA")
    w, h = img.size

    # Slight 6% center-zoom so the book/compass emblem fills small desktop icons boldly
    pad_x = int(w * 0.06)
    pad_y = int(h * 0.06)
    img = img.crop((pad_x, pad_y, w - pad_x, h - pad_y))

    # Supersample at 1024x1024 for ultra-smooth anti-aliased rounded corners & border
    hi = 1024
    img_hi = img.resize((hi, hi), Image.Resampling.LANCZOS)

    radius = int(hi * 0.215)  # Modern Windows 11 / macOS app icon corner radius
    mask = Image.new("L", (hi, hi), 0)
    draw_mask = ImageDraw.Draw(mask)
    draw_mask.rounded_rectangle((8, 8, hi - 9, hi - 9), radius=radius, fill=255)

    out_hi = Image.new("RGBA", (hi, hi), (0, 0, 0, 0))
    out_hi.paste(img_hi, (0, 0), mask=mask)

    # Subtle glass rim highlight
    overlay = Image.new("RGBA", (hi, hi), (0, 0, 0, 0))
    draw_rim = ImageDraw.Draw(overlay)
    draw_rim.rounded_rectangle(
        (10, 10, hi - 11, hi - 11),
        radius=radius,
        outline=(56, 189, 248, 95),
        width=6,
    )
    out_hi = Image.alpha_composite(out_hi, overlay)

    out_512 = out_hi.resize((512, 512), Image.Resampling.LANCZOS)
    out_512.save(PNG_OUT, format="PNG")

    ico_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    out_512.save(ICO_OUT, format="ICO", sizes=ico_sizes)
    print(f"[OK] Saved PNG -> {PNG_OUT}")
    print(f"[OK] Saved multi-size ICO -> {ICO_OUT} ({ICO_OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    make_rounded_icon(SRC)
