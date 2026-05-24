"""
Generate raster assets for automai.fr:
- og-image.png (1200x630, social previews)
- favicon.png (512x512, raster fallback)
- apple-touch-icon.png (180x180, iOS home screen)

All visual style matches index.html: dark #0a0a0f bg, cyan #00d4ff accent.

Usage: python generate_assets.py
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

BG = (10, 10, 15)
ACCENT = (0, 212, 255)
TEXT = (240, 240, 245)
TEXT_SEC = (136, 136, 160)
ROOT = Path(__file__).parent.resolve()

# Font candidates ordered Windows -> macOS -> Linux. All listed faces support
# full Latin Extended (French accents Récupérez, sur-mesure, gratuit, etc.).
BOLD_FONTS = [
    # Windows
    "C:/Windows/Fonts/seguibd.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    # macOS
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    # Linux (Ubuntu/Debian; Vercel build images include DejaVu)
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    # Bare name (last-chance lookup via Pillow's font path search)
    "DejaVuSans-Bold.ttf",
    "arialbd.ttf",
]
REGULAR_FONTS = [
    "C:/Windows/Fonts/segoeui.ttf",
    "C:/Windows/Fonts/arial.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/Library/Fonts/Arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "DejaVuSans.ttf",
    "arial.ttf",
]


def find_font(candidates, size):
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except (OSError, IOError):
            continue
    return ImageFont.load_default()


def og_image(path: Path):
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    heading_font = find_font(BOLD_FONTS, 80)
    sub_font = find_font(REGULAR_FONTS, 32)
    brand_font = find_font(BOLD_FONTS, 44)

    # Brand mark (top-left)
    draw.text((80, 70), "automai", fill=TEXT, font=brand_font)
    draw.ellipse((265, 105, 285, 125), fill=ACCENT)

    # Main headline
    draw.text((80, 220), "Récupérez 15 heures", fill=TEXT, font=heading_font)
    draw.text((80, 310), "par semaine.", fill=ACCENT, font=heading_font)

    # Subtitle
    draw.text(
        (80, 430),
        "Automatisation IA sur-mesure pour PME, agences et e-commerces.",
        fill=TEXT_SEC,
        font=sub_font,
    )
    draw.text(
        (80, 478),
        "Audit gratuit en 30 minutes.",
        fill=TEXT_SEC,
        font=sub_font,
    )

    # Accent bar bottom
    draw.rectangle((0, 620, W, 630), fill=ACCENT)

    img.save(path, "PNG", optimize=True)
    print(f"Wrote {path} ({path.stat().st_size // 1024} KB)")


def favicon_png(path: Path, size: int):
    img = Image.new("RGB", (size, size), BG)
    draw = ImageDraw.Draw(img)

    font = find_font(BOLD_FONTS, int(size * 0.62))

    # Centered 'a'
    bbox = draw.textbbox((0, 0), "a", font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (size - tw) // 2 - bbox[0]
    y = (size - th) // 2 - bbox[1] - int(size * 0.04)
    draw.text((x, y), "a", fill=TEXT, font=font)

    # Cyan dot (bottom-right of 'a')
    dot_r = max(int(size * 0.06), 3)
    cx = x + tw + int(size * 0.06)
    cy = y + th
    draw.ellipse((cx - dot_r, cy - dot_r, cx + dot_r, cy + dot_r), fill=ACCENT)

    img.save(path, "PNG", optimize=True)
    print(f"Wrote {path} ({path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    og_image(ROOT / "og-image.png")
    favicon_png(ROOT / "favicon.png", 512)
    favicon_png(ROOT / "apple-touch-icon.png", 180)
