"""Place the unchanged generated artwork on cached garment references using SVG."""
from pathlib import Path
import hashlib
import importlib.util
import json
from PIL import Image

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("layout", ROOT.parent / "MERCH-175-01/build_reviews.py")
layout = importlib.util.module_from_spec(spec)
spec.loader.exec_module(layout)


def main():
    source = ROOT / "assets/Marketplace-v1.png"
    before = hashlib.sha256(source.read_bytes()).hexdigest()
    dest = ROOT / "review"
    width = 9.5
    preferred = "Ivory"
    parts = []
    for i, w in enumerate([8.5, 9.5]):
        x = 15 + 620 * i
        parts += [layout.text(f"Marketplace | {w} in", x + 301, 30),
                  layout.shirt(source, preferred, w, x, 50, dest)]
    parts += [layout.text("Identical artwork and anchor. Local simulation; garment geometry approximate.", 625, 688, 15)]
    layout.render(dest, "Marketplace-footprints", 1250, 710, parts)
    parts = []
    for i, color in enumerate(layout.COLORS):
        x, y = 15 + 620 * (i % 2), 50 + 650 * (i // 2)
        parts += [layout.text(f"Marketplace | {color}", x + 301, y - 18),
                  layout.shirt(source, color, width, x, y, dest)]
    parts += [layout.text("Four cached 1717 color references; screen appearance is not physical color verification.", 625, 1338, 15)]
    layout.render(dest, "Marketplace-colors", 1250, 1360, parts)
    layout.render(dest, "Marketplace-shirt", 640, 710, [
        layout.text("Marketplace | Ivory | 9.5 in", 320, 30),
        layout.shirt(source, preferred, width, 19, 50, dest),
        layout.text("Creative review. Local garment simulation.", 320, 688, 15)], scale=1.5)
    size, bounds = layout.dims(source)
    iw, ih = bounds[2] - bounds[0], bounds[3] - bounds[1]
    layout.render(dest, "Marketplace-detail", 1100, 650, [
        '<rect x="0" y="0" width="1100" height="650" fill="#fff4d9"/>',
        layout.art(source, 40, 60, 1020, dest),
        layout.text("Unchanged generated artwork on an Ivory approximation", 550, 625, 17)])
    alpha = Image.open(source).getchannel("A")
    hist = alpha.histogram()
    record = {
        "status": "creative review only; not approved or production-ready",
        "master": "assets/Marketplace-v1.png",
        "sha256": before,
        "native_pixels": list(size),
        "visible_bounds_alpha16": list(bounds),
        "alpha_zero_fraction": hist[0] / (size[0] * size[1]),
        "alpha_partial_fraction": sum(hist[1:255]) / (size[0] * size[1]),
        "review_color": preferred,
        "visible_width_in": width,
        "visible_height_in": round(width * ih / iw, 4),
        "native_effective_ppi": round(iw / width, 2),
        "left_from_12x16_origin_in": (12 - width) / 2,
        "top_from_origin_in": 2,
        "geometry": "Inherited 17.8 image px/in; origin y97; highest ink y132.6. Collar gap approximately 51.6 image pixels, not physical inches.",
        "reference_garment_size": "Unknown; source photo is not a physically calibrated size chart.",
        "nominal_width_proportions": {s: round(width / n, 4) for s, n in {"S": 18.25, "L": 22, "2XL": 26}.items()},
        "size_assessment_scope": "Arithmetic using existing nominal flat widths, not S/L/2XL worn photographs or fit verification.",
        "footprints_tested_in": [8.5, 9.5],
        "colors_tested": list(layout.COLORS),
        "provider_status": "Catalog and selection UI checked; exact-artwork upload rejected by automatic approval review. Applied preview pending.",
        "source_unchanged": before == hashlib.sha256(source.read_bytes()).hexdigest(),
    }
    assert record["source_unchanged"]
    (ROOT / "Layouts.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
