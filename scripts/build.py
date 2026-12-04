"""Scan the photos/ folder, make small preview images, and write photos.json.

Usage: python scripts/build.py
Sub-folders inside photos/ become albums (e.g. photos/风光/xxx.jpg -> album "风光").
"""
import json
import re
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PHOTOS = ROOT / "photos"
THUMBS = ROOT / "thumbs"
OUT = ROOT / "photos.json"
EXTS = {".jpg", ".jpeg", ".png", ".webp"}
THUMB_SIZE = 900  # longest edge of the preview, in pixels


def shot_date(path):
    """Capture date from the photo's EXIF; falls back to the file's own date."""
    try:
        with Image.open(path) as im:
            ex = im.getexif()
            d = ex.get_ifd(0x8769).get(36867) or ex.get(306)
            if d:
                return str(d)
    except Exception:
        pass
    from datetime import datetime
    return datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y:%m:%d %H:%M:%S")


def title_of(stem):
    """Show a title only when the file has a real name (e.g. 星轨.jpg), not a camera number like DSC_0096."""
    if re.search(r"[^\x00-\x7f]", stem):
        return stem.replace("_", " ")
    return ""


def main():
    items = []
    THUMBS.mkdir(exist_ok=True)
    files = sorted(
        (p for p in PHOTOS.rglob("*") if p.suffix.lower() in EXTS),
        key=shot_date,
        reverse=True,  # newest first
    )
    for src in files:
        rel = src.relative_to(PHOTOS)
        thumb = (THUMBS / rel).with_suffix(".jpg")
        try:
            with Image.open(src) as im:
                im = ImageOps.exif_transpose(im)
                w, h = im.size
                if not thumb.exists() or thumb.stat().st_mtime < src.stat().st_mtime:
                    thumb.parent.mkdir(parents=True, exist_ok=True)
                    t = im.convert("RGB")
                    t.thumbnail((THUMB_SIZE, THUMB_SIZE))
                    t.save(thumb, "JPEG", quality=82, optimize=True, progressive=True)
        except Exception as e:  # skip broken files instead of failing the site
            print(f"skip {rel}: {e}")
            continue
        items.append({
            "src": f"photos/{rel.as_posix()}",
            "thumb": f"thumbs/{thumb.relative_to(THUMBS).as_posix()}",
            "w": w,
            "h": h,
            "title": title_of(src.stem),
            "album": rel.parts[0] if len(rel.parts) > 1 else "",
        })
    OUT.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(items)} photos -> {OUT.name}")


if __name__ == "__main__":
    main()
