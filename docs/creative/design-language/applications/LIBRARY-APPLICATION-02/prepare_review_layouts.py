"""Create placement-review exports only; never claim added native detail."""
from pathlib import Path
from PIL import Image, ImageCms, __version__
import json, hashlib

ROOT = Path(__file__).resolve().parent
(ROOT / 'layouts').mkdir(exist_ok=True)
metadata = json.loads((ROOT / 'Layouts.json').read_text())
records = {}
for key, spec in metadata['designs'].items():
    art = Image.open(ROOT / spec['master']).convert('RGBA').crop(spec['visible_bounds_alpha16'])
    width = round(spec['visible_width_in'] * 300)
    height = round(art.height * width / art.width)
    canvas = Image.new('RGBA', (3600, 4800))
    canvas.alpha_composite(art.resize((width, height), Image.Resampling.LANCZOS),
                           (round(spec['left_from_12x16_origin_in'] * 300), 600))
    output = ROOT / 'layouts' / f'{key}-review-only-12x16.png'
    canvas.save(output, dpi=(300, 300), icc_profile=(ROOT/f'{key}-sRGB.icc').read_bytes())
    records[key] = {'path': str(output.relative_to(ROOT)),
                    'sha256': hashlib.sha256(output.read_bytes()).hexdigest(),
                    'native_effective_ppi': spec['native_effective_ppi'],
                    'master_sha256': spec['sha256'], 'export_pixels': [3600, 4800],
                    'rgba_pixel_sha256': hashlib.sha256(canvas.tobytes()).hexdigest()}
(ROOT / 'Review-preflight.json').write_text(json.dumps({
    'purpose': 'Placement review only; resampling does not add native detail. Not production-ready.',
    'pillow_version': __version__, 'designs': records}, indent=2) + '\n')
