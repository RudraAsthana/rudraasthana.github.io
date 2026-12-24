#!/usr/bin/env python3
r"""Prepare shadowless award cutouts and clean certificates for rudraasthana.github.io.

Examples:
  # 3D gavel, shield, or trophy (removes background, auto-trims padding, saves transparent .webp):
  python scripts/cutout_prep.py "C:\Users\01cri\Desktop\gavel.jpg" --name dpss-mun-gavel

  # Flat certificate scan (keeps clean paper rectangle, compresses to .webp):
  python scripts/cutout_prep.py "C:\Users\01cri\Desktop\cert.jpg" --name kkl-mun-cert --certificate
"""

from __future__ import annotations

import argparse
import io
import re
import unicodedata
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    raise SystemExit("Pillow is required. Install once with:\n  python -m pip install Pillow")

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "img" / "awards"
VALID_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}


def slugify(text: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-zA-Z0-9]+", "-", norm.lower()).strip("-") or "award"


def trim_transparent(im: Image.Image, alpha_threshold: int = 12, pad: int = 6) -> Image.Image:
    """Tightly trim empty transparent margins so every trophy scales evenly in CSS."""
    rgba = im.convert("RGBA")
    mask = rgba.getchannel("A").point(lambda a: 255 if a > alpha_threshold else 0)
    bbox = mask.getbbox()
    if not bbox:
        return rgba
    x0, y0, x1, y1 = bbox
    x0 = max(0, x0 - pad)
    y0 = max(0, y0 - pad)
    x1 = min(rgba.width, x1 + pad)
    y1 = min(rgba.height, y1 + pad)
    return rgba.crop((x0, y0, x1, y1))


def resize_longest(im: Image.Image, max_side: int) -> Image.Image:
    longest = max(im.width, im.height)
    if longest <= max_side:
        return im
    ratio = max_side / longest
    new_size = (max(1, round(im.width * ratio)), max(1, round(im.height * ratio)))
    return im.resize(new_size, Image.Resampling.LANCZOS)


def process_one(
    src: Path,
    name_override: str | None,
    certificate: bool,
    max_side: int,
    quality: int,
    rembg_remove=None,
) -> None:
    stem = slugify(name_override) if name_override else slugify(src.stem)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    dest = OUT_DIR / f"{stem}.webp"

    with Image.open(src) as raw:
        im = ImageOps.exif_transpose(raw)
        if certificate:
            out = im.convert("RGB")
        else:
            buf = io.BytesIO()
            im.convert("RGBA").save(buf, format="PNG")
            cut_bytes = rembg_remove(buf.getvalue())
            cut_im = Image.open(io.BytesIO(cut_bytes))
            out = trim_transparent(cut_im)

    out = resize_longest(out, max_side)
    out.save(dest, format="WEBP", quality=quality, method=6)

    new_kb = dest.stat().st_size / 1024
    rel_url = f"/assets/img/awards/{dest.name}"
    kind = "certificate" if certificate else "object"
    print(f"[OK] {src.name} -> {dest.relative_to(ROOT)} ({out.width}x{out.height}, {new_kb:.1f} KB)")
    print(f'     YAML: kind: "{kind}" | image: "{rel_url}"')


def main() -> None:
    parser = argparse.ArgumentParser(description="Create transparent cutouts or clean certificate .webp files")
    parser.add_argument("source", help="Path to an image file or folder of photos")
    parser.add_argument("--name", help="Output filename slug (single file only)")
    parser.add_argument("--certificate", action="store_true", help="Skip background removal for flat certificates")
    parser.add_argument("--max-side", type=int, default=1200, help="Max width or height in px (default: 1200)")
    parser.add_argument("--quality", type=int, default=86, help="WebP quality 1-100 (default: 86)")
    args = parser.parse_args()

    rembg_remove = None
    if not args.certificate:
        try:
            from rembg import remove as rembg_remove
        except ImportError:
            raise SystemExit(
                "rembg is required for automatic background removal.\n"
                "Install once with:\n  python -m pip install \"rembg[cpu]\" Pillow\n"
                "(Or pass --certificate for flat paper scans.)"
            )

    src = Path(args.source).expanduser().resolve()
    if not src.exists():
        raise SystemExit(f"Error: source not found: {src}")

    if src.is_file():
        if src.suffix.lower() not in VALID_EXTS:
            raise SystemExit(f"Error: unsupported file extension '{src.suffix}'.")
        process_one(src, args.name, args.certificate, args.max_side, args.quality, rembg_remove)
    else:
        files = sorted(p for p in src.iterdir() if p.is_file() and p.suffix.lower() in VALID_EXTS)
        if not files:
            raise SystemExit(f"No supported images found in {src}")
        for f in files:
            process_one(f, None, args.certificate, args.max_side, args.quality, rembg_remove)


if __name__ == "__main__":
    main()