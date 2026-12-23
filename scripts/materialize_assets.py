import base64
import os
import shutil
import sys
from pathlib import Path

out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
if out_dir.exists():
    shutil.rmtree(out_dir)
out_dir.mkdir(parents=True, exist_ok=True)

ROOT = Path(".")
COPY_FILES = ["index.html", ".nojekyll", "robots.txt", "sitemap.xml", "manifest.webmanifest", "README.md"]
for name in COPY_FILES:
    src = ROOT / name
    if src.exists():
        shutil.copy2(src, out_dir / name)

assets_out = out_dir / "assets"
assets_out.mkdir(parents=True, exist_ok=True)

# Copy SVG / plain assets
assets_dir = ROOT / "assets"
if assets_dir.exists():
    for p in assets_dir.iterdir():
        if p.is_file() and p.suffix.lower() in {".svg", ".png", ".webp", ".jpg"}:
            shutil.copy2(p, assets_out / p.name)

# Decode base64 binary assets from assets-b64/
b64_dir = ROOT / "assets-b64"
if b64_dir.exists():
    for p in b64_dir.glob("*.b64"):
        target_name = p.name[:-4]
        raw = base64.b64decode(p.read_text(encoding="utf-8"))
        (assets_out / target_name).write_bytes(raw)
        print(f"Materialized {target_name} ({len(raw)} bytes)")
