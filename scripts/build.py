"""Scan the photos/ folder, make small preview images, and write photos.json.

Usage: python scripts/build.py
Sub-folders inside photos/ become albums (e.g. photos/Landscape/xxx.jpg -> album "Landscape").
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
CAMERA_NAME = re.compile(r"^(\d{8}-)?_?(DSC|IMG|P)?_?\d+(-(\d+|pano|hdr|edit))*$", re.I)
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
    """Use the file name as the title (Star-Trails.jpg -> "Star Trails"),
    but hide camera numbers like DSC_0096, _DSC6361, 20231015-P1076034-2."""
    if CAMERA_NAME.match(stem):
        return ""
    return re.sub(r"[_-]+", " ", stem).strip()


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
                    icc = im.info.get("icc_profile")  # keep the colour profile (e.g. Display P3)
                    t = im.convert("RGB")
                    # panoramas get a wider preview so they stay sharp across the page
                    size = 2400 if max(w, h) / min(w, h) > 2 else THUMB_SIZE
                    t.thumbnail((size, size))
                    # 4:4:4 colour and a profile, so previews match the full-size photo
                    t.save(thumb, "JPEG", quality=88, subsampling=0, optimize=True,
                           progressive=True, icc_profile=icc)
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
