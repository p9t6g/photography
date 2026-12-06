"""Shrink full-size photos for the website without causing colour banding.

Usage: python scripts/resize_for_web.py "D:\\Website Photo\\_DSC4481.jpg" photos/_DSC4481.jpg [long_edge] [quality]

Why: dark skies and auroras have very smooth gradients. A plain resize + normal JPEG
(quality ~85, 4:2:0 colour) wipes out the fine grain that hides the steps between
colour levels, so the sky turns into visible bands and blocks. This script resizes in
floating point, adds a tiny dither (+-1 level, invisible), and saves at quality 95 with
full-resolution colour (4:4:4). It keeps the colour profile and EXIF but removes GPS.
"""
import sys, numpy as np
from PIL import Image, ImageOps
def export(src, dst, long_edge=2560, quality=95):
    im = Image.open(src)
    icc = im.info.get("icc_profile")
    exif = im.getexif()
    if 0x8825 in exif: del exif[0x8825]          # drop GPS
    exif[0x0112] = 1
    im = ImageOps.exif_transpose(im).convert("RGB")
    w, h = im.size; s = long_edge / max(w, h)
    size = (round(w*s), round(h*s)) if s < 1 else (w, h)
    chans = [np.asarray(c.convert("F").resize(size, Image.LANCZOS)) for c in im.split()]  # float, no 8-bit rounding mid-way
    arr = np.stack(chans, -1)
    rng = np.random.default_rng(0)
    arr += rng.random(arr.shape) - rng.random(arr.shape)   # triangular dither, +-1 level
    out = Image.fromarray(np.clip(np.rint(arr), 0, 255).astype(np.uint8))
    out.save(dst, "JPEG", quality=quality, subsampling=0, optimize=True, progressive=True,
             icc_profile=icc, exif=exif.tobytes())
if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    export(sys.argv[1], sys.argv[2], *(int(a) for a in sys.argv[3:]))
