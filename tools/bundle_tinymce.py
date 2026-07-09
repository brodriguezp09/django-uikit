#!/usr/bin/env python3
"""
Copy only the TinyMCE files needed at runtime into uikit's static folder.
Run with: python tools/bundle_tinymce.py
"""
import shutil
from pathlib import Path

ROOT    = Path(__file__).parent.parent
SRC     = ROOT / "tailwind/node_modules/tinymce"
DST     = ROOT / "src/uikit/static/uikit/js/vendor/tinymce"

PLUGINS = ["lists", "link", "autolink", "wordcount"]

def cp(src: Path, dst: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
    else:
        shutil.copy2(src, dst)
    print(f"  {dst.relative_to(ROOT)}")

print("Bundling TinyMCE...")

# Main entry
cp(SRC / "tinymce.min.js", DST / "tinymce.min.js")

# Icons (needed for toolbar buttons)
cp(SRC / "icons" / "default", DST / "icons" / "default")

# DOM model (required in TinyMCE 7+)
cp(SRC / "models" / "dom", DST / "models" / "dom")

# Theme (Silver is the only supported theme)
cp(SRC / "themes" / "silver", DST / "themes" / "silver")

# Skins
for skin in ["oxide", "oxide-dark"]:
    cp(SRC / "skins" / "ui" / skin, DST / "skins" / "ui" / skin)
for content_skin in ["default", "dark"]:
    src_skin = SRC / "skins" / "content" / content_skin
    if src_skin.exists():
        cp(src_skin, DST / "skins" / "content" / content_skin)

# Plugins
for plugin in PLUGINS:
    cp(SRC / "plugins" / plugin, DST / "plugins" / plugin)

print(f"\nDone. Files in {DST.relative_to(ROOT)}")
