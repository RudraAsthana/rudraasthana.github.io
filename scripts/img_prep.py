#!/usr/bin/env python3
r"""Convert and compress images into lightweight .webp files inside assets/img/.

Examples:
  python scripts/img_prep.py C:\Users\01cri\Desktop\figma-shot.png
  python scripts/img_prep.py .\raw_exports --max-width 1400 --quality 82
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    raise SystemExit(
        "Pillow is not installed. Install it once with:\n  python -m pip install Pillow"
    )

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "img"
VALID_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}


def slugify(text: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-zA-Z0-9]+", "-", norm.lower()).strip("-") or "image"


def convert_one(src: Path, out_dir: Path, max_width: int, quality: int, name_override: str | None) -> None:
    stem = slugify(name_override) if name_override else slugify(src.stem)
    dest = out_dir / f"{stem}.webp"
    out_dir.mkdir(parents=True, exist_ok=True)

    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGBA" if "transparency" in im.info else "RGB")
        if im.width > max_width:
            ratio = max_width / im.width
            new_size = (max_width, max(1, round(im.height * ratio)))
            im = im.resize(new_size, Image.Resampling.LANCZOS)
        im.save(dest, format="WEBP", quality=quality, method=6)

    old_kb = src.stat().st_size / 1024
    new_kb = dest.stat().st_size / 1024
    rel_url = f"/assets/img/{dest.name}"
    print(f"[WEBP] {src.name} ({old_kb:.1f} KB) -> {dest.relative_to(ROOT)} ({new_kb:.1f} KB)")
    print(f"       YAML: thumb: \"{rel_url}\"")


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare compressed .webp assets for rudraasthana.github.io")
    parser.add_argument("source", help="Path to an image file or folder of images")
    parser.add_argument("--name", help="Optional output slug (single file only)")
    parser.add_argument("--max-width", type=int, default=1600, help="Maximum width in pixels (default: 1600)")
    parser.add_argument("--quality", type=int, default=84, help="WebP quality 1-100 (default: 84)")
    args = parser.parse_args()

    src = Path(args.source).expanduser().resolve()
    if not src.exists():
        raise SystemExit(f"Error: source not found: {src}")

    if src.is_file():
        if src.suffix.lower() not in VALID_EXTS:
            raise SystemExit(f"Error: unsupported image type '{src.suffix}'.")
        convert_one(src, OUT_DIR, args.max_width, args.quality, args.name)
    else:
        files = sorted(p for p in src.iterdir() if p.is_file() and p.suffix.lower() in VALID_EXTS)
        if not files:
            raise SystemExit(f"No supported images found in {src}")
        for f in files:
            convert_one(f, OUT_DIR, args.max_width, args.quality, None)


if __name__ == "__main__":
    main()
