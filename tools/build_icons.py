#!/usr/bin/env python3
"""
tools/build_icons.py
Reads Lucide SVGs from tailwind/node_modules/lucide-static/icons/,
strips width/height/class, injects {{ attrs }}, and writes
django-cotton components to src/uikit/templates/cotton/icon/.

Filenames use underscores (django-cotton maps hyphens→underscores):
  <c-icon.trash-2 />  →  cotton/icon/trash_2.html

Run from project root:
    python tools/build_icons.py

To add a new icon: add its name to ICONS and re-run.
"""
import re
import sys
from pathlib import Path

ROOT        = Path(__file__).resolve().parent.parent
ICONS_SRC   = ROOT / "tailwind/node_modules/lucide-static/icons"
ICONS_OUT   = ROOT / "src/uikit/templates/cotton/icon"
LICENSE_SRC = ROOT / "tailwind/node_modules/lucide-static/LICENSE"
LICENSE_OUT = ROOT / "src/uikit/LICENSES/lucide-ISC.txt"

# Attributes to strip from the <svg> tag (controlled via Tailwind classes instead)
STRIP_ATTRS = {"class", "width", "height"}

# ─────────────────────────────────────────────────────────────────────────────
# Curated icon set — only icons the component library actually uses.
# Add more here as new components are built, then re-run the script.
# ─────────────────────────────────────────────────────────────────────────────
ICONS = [
    # Directional
    "chevron-down",
    "chevron-up",
    "chevron-left",
    "chevron-right",
    # Confirmation / state
    "check",
    "check-circle",
    "x",
    "x-circle",
    # Feedback / alerts
    "alert-circle",
    "info",
    # File
    "file",
    "file-text",
    "upload",
    # Visibility — password inputs
    "eye",
    "eye-off",
    # Loading spinner
    "loader-2",
    # Common actions
    "search",
    "plus",
    "minus",
    "trash-2",
    "pencil",
    "copy",
    "external-link",
    # Layout / navigation
    "menu",
    "more-horizontal",
    "more-vertical",
    # User / auth
    "user",
    "log-out",
    "settings",
]


def transform_svg(name: str, raw: str) -> str:
    """Convert a raw Lucide SVG to a django-cotton icon component."""
    # Drop the license comment line
    raw = re.sub(r"<!--.*?-->\n?", "", raw, flags=re.DOTALL).strip()

    # Split opening tag from inner content
    m = re.match(r"(<svg\b[^>]*>)(.*?)</svg>", raw, re.DOTALL)
    if not m:
        raise ValueError(f"Cannot parse SVG for icon '{name}'")
    svg_open, inner = m.group(1), m.group(2)

    # Strip unwanted attributes
    for attr in STRIP_ATTRS:
        svg_open = re.sub(rf'\s+{attr}="[^"]*"', "", svg_open)

    # Inject {{ attrs }} as last attribute before >
    svg_open = re.sub(r"\s*>$", "\n  {{ attrs }}\n>", svg_open.strip())

    # Normalize inner content to 2-space indent
    inner_lines = [
        "  " + line.strip()
        for line in inner.splitlines()
        if line.strip()
    ]
    inner_block = ("\n" + "\n".join(inner_lines) + "\n") if inner_lines else ""

    return f"{svg_open}{inner_block}</svg>\n"


def main() -> None:
    if not ICONS_SRC.exists():
        print(
            "ERROR: lucide-static not installed.\n"
            "Run:  cd tailwind && npm install",
            file=sys.stderr,
        )
        sys.exit(1)

    ICONS_OUT.mkdir(parents=True, exist_ok=True)
    LICENSE_OUT.parent.mkdir(parents=True, exist_ok=True)

    if LICENSE_SRC.exists():
        LICENSE_OUT.write_text(LICENSE_SRC.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"  licence  -> {LICENSE_OUT.relative_to(ROOT)}")

    ok: list[str] = []
    missing: list[str] = []

    for name in ICONS:
        src = ICONS_SRC / f"{name}.svg"
        if not src.exists():
            missing.append(name)
            continue

        try:
            component = transform_svg(name, src.read_text(encoding="utf-8"))
        except ValueError as exc:
            print(f"  WARN: {exc}", file=sys.stderr)
            missing.append(name)
            continue

        # django-cotton maps hyphens to underscores when resolving filenames:
        # <c-icon.trash-2 /> looks for cotton/icon/trash_2.html
        filename = name.replace("-", "_") + ".html"
        out = ICONS_OUT / filename
        out.write_text(component, encoding="utf-8")
        ok.append(name)

    print(f"\n  {len(ok)} icon(s) -> {ICONS_OUT.relative_to(ROOT)}/")
    for name in ok:
        print(f"    <c-icon.{name} />")

    if missing:
        print(f"\n  {len(missing)} icon(s) not found:")
        for name in missing:
            print(f"    {name}")
        sys.exit(1)


if __name__ == "__main__":
    main()
