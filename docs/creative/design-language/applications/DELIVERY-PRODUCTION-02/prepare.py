"""Versioned T-E production preparation; approved source bytes remain unchanged.

Requires numpy, Pillow, VTracer 1.0.0 and Inkscape. Tracing reconstructs sampled
edges; export density is not evidence of recovered source detail.
"""
from pathlib import Path
import hashlib, json, re, subprocess
import numpy as np
from PIL import Image
import vtracer

ROOT = Path(__file__).resolve().parent
DL = ROOT.parent.parent
SOURCE = ROOT.parent/'COPY-IMAGE-01/artwork/T1-v2.png'
EXPECTED = 'a158448c6e25a907fc886d9b2124031f91a7ab7539936ea01a79d82b93a5ecfb'
ICC = (ROOT.parent/'MERCH-175-01/sRGB.icc').read_bytes()
OUT = ROOT/'production'
WORK = ROOT/'working'
OUT.mkdir(exist_ok=True); WORK.mkdir(exist_ok=True)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert sha(SOURCE) == EXPECTED, 'Approved source changed'
im = Image.open(SOURCE).convert('RGBA')
ar = np.array(im)
alpha = ar[:, :, 3].astype(np.float32)
ar[:, :, 3] = np.clip((alpha-32)*255/(224-32), 0, 255).round().astype(np.uint8)
ar[ar[:, :, 3] == 0, :3] = 0
clean = WORK/'TE-short-alpha-clean-v1.png'
Image.fromarray(ar).save(clean, icc_profile=ICC)
svg = OUT/'TE-short-vector-v1.svg'
cfg = vtracer.Config(mode='spline', hierarchical='stacked', filter_speckle=2,
    color_precision=7, layer_difference=8, corner_threshold=60,
    length_threshold=1.5, max_iterations=10, splice_threshold=45,
    path_precision=3, max_colors=8, optimize=1)
cfg.convert_file(str(clean), str(svg))
native = WORK/'TE-short-vector-native-v1.png'
subprocess.run(['inkscape', str(svg), '--export-filename='+str(native)],
               check=True, capture_output=True)
rendered = Image.open(native).convert('RGBA')
b = rendered.getchannel('A').point(lambda a:255 if a>=16 else 0).getbbox()
x0,y0,x1,y1 = b
inner = re.search(r'<svg\b[^>]*>(.*)</svg>', svg.read_text(), re.S).group(1)
layouts = {}
for width in [8.5, 9.5]:
    scale = width/(x1-x0)
    height = (y1-y0)*scale
    left,top = (12-width)/2,2.0
    stem = 'TE-short-'+str(width).replace('.','p')+'in-front-12x16-v1'
    layout = OUT/(stem+'.svg')
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="12in" height="16in" viewBox="0 0 12 16">'
        +f'<g transform="translate({left-x0*scale:.10f},{top-y0*scale:.10f}) scale({scale:.12f})">'
        +inner+'</g></svg>')
    png = OUT/(stem+'.png')
    subprocess.run(['inkscape', str(layout), '--export-dpi=300', '--export-filename='+str(png)],
                   check=True, capture_output=True)
    output = Image.open(png)
    output.save(png, dpi=(300,300), icc_profile=ICC)
    bounds = output.getchannel('A').point(lambda a:255 if a>=16 else 0).getbbox()
    layouts[str(width)] = {'svg':str(layout.relative_to(ROOT)), 'png':str(png.relative_to(ROOT)),
        'sha256':sha(png), 'svg_sha256':sha(layout), 'canvas_inches':[12,16],
        'pixels':list(output.size), 'visible_inches':[width,round(height,6)],
        'left_from_print_origin_inches':left, 'top_from_print_origin_inches':top,
        'visible_bounds_alpha16_px':list(bounds),
        'nominal_flat_width_ratios':{s:round(width/g,4) for s,g in {'S':18.25,'L':22,'2XL':26}.items()}}
orig = np.array(im)
vec = np.array(rendered)
old = orig[:,:,3]>=128; new=vec[:,:,3]>=128
assert orig.shape == vec.shape
manifest = {'date':'2026-12-19','timezone':'America/Chicago',
    'status':'Build record; provider and physical judgments are recorded separately',
    'source':'../COPY-IMAGE-01/artwork/T1-v2.png','source_sha256':EXPECTED,
    'source_pixels':list(im.size),'vector_visible_bounds':list(b),
    'cleanup':'Remove alpha <=32, restore opacity at >=224, interpolate edges; trace into an eight-color SVG',
    'vtracer_version':vtracer.__version__, 'vector_sha256':sha(svg),
    'native_ink_silhouette_iou':round(float((old&new).sum()/(old|new).sum()),6),
    'source_effective_ppi_at_9p5in':round((x1-x0)/9.5,2),
    'layouts':layouts,
    'limits':['No recovery of unknown source detail.','No physical print, neckline or size-specific drape verification.',
              'Nominal width ratios are size-chart calculations, not photos of those sizes.']}
(ROOT/'Production-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'iou':manifest['native_ink_silhouette_iou'],'layouts':layouts},indent=2))
