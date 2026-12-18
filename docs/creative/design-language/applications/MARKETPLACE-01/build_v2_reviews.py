"""Compare unchanged Marketplace masters on garments and within the recent assortment."""
from pathlib import Path
import hashlib
import importlib.util
import json

ROOT = Path(__file__).resolve().parent
DL = ROOT.parent.parent
spec = importlib.util.spec_from_file_location("layout", ROOT.parent / "MERCH-175-01/build_reviews.py")
layout = importlib.util.module_from_spec(spec)
spec.loader.exec_module(layout)


def main():
    p = ROOT / "assets/Marketplace-v2.png"
    old = ROOT / "assets/Marketplace-v1.png"
    dest = ROOT / "review"
    before = hashlib.sha256(p.read_bytes()).hexdigest()
    width, color = 9.5, "Blue-Jean"
    layout.render(dest, "Marketplace-v2-shirt", 640, 710, [
        layout.text("Marketplace | Blue Jean | 9.5 in", 320, 30),
        layout.shirt(p, color, width, 19, 50, dest),
        layout.text("Creative review. Local garment simulation.", 320, 688, 15)], scale=1.5)
    parts = []
    for i, w in enumerate([8.5, 9.5]):
        x = 15 + 620 * i
        parts += [layout.text(f"Handwritten direction | {w} in", x + 301, 30),
                  layout.shirt(p, color, w, x, 50, dest)]
    layout.render(dest, "Marketplace-v2-footprints", 1250, 710, parts + [
        layout.text("Same new artwork and host; inherited geometry remains approximate.", 625, 688, 15)])
    parts = []
    for i, c in enumerate(layout.COLORS):
        x, y = 15 + 620 * (i % 2), 50 + 650 * (i // 2)
        parts += [layout.text(c + " | light-ink master", x + 301, y - 18),
                  layout.shirt(p, c, width, x, y, dest)]
    layout.render(dest, "Marketplace-v2-colors", 1250, 1360, parts + [
        layout.text("Tests this ink treatment only. v1 supplies a deliberately designed Ivory alternative.", 625, 1338, 15)])
    parts = []
    for i, (label, art, c) in enumerate([
        ("v1 | fitted serif | Ivory", old, "Ivory"),
        ("v2 | handwritten aside | Blue Jean", p, color)]):
        x = 15 + 620 * i
        parts += [layout.text(label, x + 301, 30), layout.shirt(art, c, width, x, 50, dest)]
    layout.render(dest, "Marketplace-direction-comparison", 1250, 710, parts + [
        layout.text("Same words, different complete art directions. Neither is Founder-approved.", 625, 688, 15)])
    layout.render(dest, "Marketplace-v2-detail", 1100, 830, [
        '<rect width="1100" height="830" fill="#707e8d"/>',
        layout.art(p, 40, 45, 1020, dest),
        layout.text("Unchanged RGBA master composited on a Blue Jean approximation", 550, 805, 17)])
    rows = [
        ("H — approved", DL / "studies/TASTE-TARGETED-02/applications/H-v2.png", "Ivory", 9.5),
        ("T-E — approved", DL / "studies/TASTE-TARGETED-02/applications/TE-v2.png", "Pepper", 9.5),
        ("B2 — approved", DL / "studies/TASTE-TARGETED-02/applications/B2-v1.png", "Ivory", 9.5),
        ("CHILDHOOD A — approved", ROOT.parent / "CHILDHOOD-02/assets/A-v2.png", "Ivory", 9.5),
        ("CHILDHOOD B — approved", ROOT.parent / "CHILDHOOD-02/assets/B-v2.png", "Ivory", 10.5),
        ("Marketplace — candidate", p, color, 9.5),
    ]
    for version in [1, 2]:
        parts = []
        for i, (label, art, c, w) in enumerate(rows):
            if i == 5 and version == 1:
                art, c = old, "Ivory"
            x, y = 15 + 420 * (i % 3), 55 + 470 * (i // 3)
            parts += [layout.text(label, x + 204, y - 15, 17),
                      f'<g transform="translate({x},{y}) scale(0.68)">' +
                      layout.shirt(art, c, w, 0, 0, dest) + '</g>']
        parts += [layout.text(f"Recent execution comparison with Marketplace v{version}; local simulations, not a live ad carousel.", 635, 1000, 16)]
        layout.render(dest, f"Assortment-with-Marketplace-v{version}", 1270, 1025, parts)
    size, b = layout.dims(p)
    record = {
        "status": "Creative Director recommends for review; pending Founder feedback and production preparation",
        "master": "assets/Marketplace-v2.png",
        "sha256": before,
        "native_pixels": list(size),
        "visible_bounds_alpha16": list(b),
        "selected_color": color,
        "visible_width_in": width,
        "visible_height_in": round(width * (b[3] - b[1]) / (b[2] - b[0]), 4),
        "native_effective_ppi": round((b[2] - b[0]) / width, 2),
        "left_from_12x16_origin_in": (12 - width) / 2,
        "top_from_origin_in": 2,
        "reference_garment_size": "Unknown; inherited 17.8 image px/in is not physically calibrated",
        "nominal_flat_width_proportions": {s: round(width / n, 4) for s, n in {"S": 18.25, "L": 22, "2XL": 26}.items()},
        "size_scope": "Arithmetic only, not size-specific worn fit or provider verification",
        "provider_status": "No v2 upload attempted; exact-file provider review pending",
        "artwork_edits_by_layout_script": 0,
        "source_unchanged": before == hashlib.sha256(p.read_bytes()).hexdigest(),
    }
    assert record["source_unchanged"]
    (ROOT / "Layouts-v2.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
