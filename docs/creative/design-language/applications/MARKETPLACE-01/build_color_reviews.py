"""Native SVG color comparisons; source artwork and cached shading stay unchanged."""
from pathlib import Path
import hashlib
import importlib.util
import json

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("layout", ROOT.parent / "MERCH-175-01/build_reviews.py")
layout = importlib.util.module_from_spec(spec)
spec.loader.exec_module(layout)
ART = ROOT / "assets/Marketplace-v2.png"
SHADING = ROOT.parent / "CAR-WRONG-04/blanks/Blue-Jean.png"
DEST = ROOT / "review"
COLORS = {"Berry": "#8e5a7b", "Wine": "#816977", "Violet": "#9a8ad2",
          "Blue Jean": "#707e8d", "Moss": "#6b7053", "Pepper": "#514f4c"}


def shirt(color, x, y):
    # Shared cached, translucent grayscale garment shading over observed provider swatches.
    # This is a controlled local approximation, not six color-specific provider photographs.
    width = 9.5 * 17.8
    return (f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="{COLORS[color]}"/>'
            + layout.image(SHADING, 0, 0, 602, 602, DEST)
            + layout.art(ART, 303 - width / 2, 132.6, width, DEST) + '</g>')


def board(name, colors, default=None):
    rows = (len(colors) + 1) // 2
    parts = []
    for i, color in enumerate(colors):
        x, y = 15 + 620 * (i % 2), 50 + 650 * (i // 2)
        title = color + (" — DEFAULT" if color == default else "")
        parts += [layout.text(title, x + 301, y - 18, 23), shirt(color, x, y)]
    parts += [layout.text("Same v2 artwork, 9.5 in width. Screen color simulations; physical color and fit unverified.",
                          625, 650 * rows + 38, 15)]
    layout.render(DEST, name, 1250, 650 * rows + 60, parts)


def main():
    before = {str(p.relative_to(ROOT.parent)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in (ART, SHADING)}
    board("Marketplace-v2-expanded-color-study", list(COLORS))
    selected = ROOT / "Colorway-selection.json"
    if selected.exists():
        decision = json.loads(selected.read_text())
        colors = decision["offered_colors"]
        default = decision["default_color"]
        assert 2 <= len(colors) <= 4 and default in colors and len(set(colors)) == len(colors)
        board("Marketplace-v2-selected-colors", colors, default)
        layout.render(DEST, "Marketplace-v2-default-color", 640, 710, [
            layout.text(f"Marketplace | {default} | DEFAULT", 320, 30, 22),
            shirt(default, 19, 50),
            layout.text("Color study; exact print and fabric color pending production.", 320, 688, 14)], scale=1.5)
    after = {str(p.relative_to(ROOT.parent)): hashlib.sha256(p.read_bytes()).hexdigest()
             for p in (ART, SHADING)}
    assert before == after, "Source pixels must remain unchanged"
    print(json.dumps({"source_hashes": after, "sources_unchanged": True, "rendered_candidates": list(COLORS)}, indent=2))


if __name__ == "__main__":
    main()
