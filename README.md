# Photography gallery

A simple photo gallery: photos are laid out in neat rows at their original shape, shown in a random order on every visit. Click a photo to view it large; use the arrow keys, or swipe on a phone, to move between photos.

Live site: https://p9t6g.github.io/photography

## Adding photos
1. Open the [`photos` folder](https://github.com/p9t6g/photography/tree/main/photos) on GitHub.
2. Click **Add file → Upload files**, drag your photos in (JPG, PNG or WebP), then click **Commit changes**.
3. Wait about a minute. GitHub builds the previews and updates the site automatically.

Tips:
- Shrink photos to about 2560 px on the long edge before uploading (keep each under ~5 MB). The site loads faster and GitHub's 100 MB per-file limit is never an issue.
- **Avoid colour banding** (dark skies, auroras, sunsets): export at **JPEG quality 95 or higher** with full colour resolution (Lightroom: Quality 95–100, sRGB; Photoshop "Save for Web": Quality ≥ 95, uncheck *Convert to sRGB* only if you know why). Low quality or 4:2:0 colour turns smooth skies into visible steps. Or run `python scripts/resize_for_web.py <full-size.jpg> photos/<name>.jpg`, which does this for you and removes GPS.
- Removing GPS location from the photo before uploading is a good idea, since the full-size file is downloadable.
- **Titles** come from the file name: `Star-Trails.jpg` shows "Star Trails". Camera numbers like `DSC_0096.jpg` show no title.
- **Albums** (optional): put photos in sub-folders such as `photos/Landscape/`, and album buttons appear at the top.
- **Removing a photo:** open it in the `photos` folder on GitHub, click the **…** menu → **Delete file**, then commit.

## Changing the site text
Edit `config.js` (title, subtitle, footer).

## Local preview (optional)
Needs Python and Pillow (`pip install pillow`). Run `python preview.py`, then open http://localhost:8000.
