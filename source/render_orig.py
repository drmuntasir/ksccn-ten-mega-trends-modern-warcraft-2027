#!/usr/bin/env python3
import os, subprocess, zipfile
from PIL import Image, ImageChops

SRC_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "interactive")
RENDER_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated", "rendered_orig")
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated")
os.makedirs(RENDER_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

# 1. Zip the interactive HTML files into interactive_graphics.zip
zip_path = os.path.join(OUT_DIR, "interactive_graphics.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for i in range(1, 6):
        fn = f"0{i}.html"
        zf.write(os.path.join(SRC_DIR, fn), arcname=f"graphics/{fn}")
print("Wrote", zip_path, os.path.getsize(zip_path), "bytes")

# 2. Render each HTML via headless Chrome at 2x DPR (760px CSS width -> 1520px physical width)
for i in range(1, 6):
    html_path = os.path.join(SRC_DIR, f"0{i}.html")
    raw_png = os.path.join(RENDER_DIR, f"0{i}_raw.png")
    out_png = os.path.join(RENDER_DIR, f"0{i}_hires.png")
    cmd = [
        "google-chrome",
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--disable-dev-shm-usage",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        "--window-size=760,2400",
        "--virtual-time-budget=8000",
        f"--screenshot={raw_png}",
        f"file://{html_path}",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if r.returncode != 0 or not os.path.exists(raw_png):
        print(f"0{i}.html render FAILED (rc={r.returncode}): {r.stderr[:200]}")
        continue
    im = Image.open(raw_png).convert("RGB")
    # Trim trailing bottom/side white space cleanly with a small padding
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    if bbox:
        pad = 24
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(im.width, bbox[2] + pad)
        y1 = min(im.height, bbox[3] + pad)
        im = im.crop((x0, y0, x1, y1))
    im.save(out_png, "PNG", optimize=True)
    print(f"0{i}_hires.png: {im.size}, {os.path.getsize(out_png)} bytes")
