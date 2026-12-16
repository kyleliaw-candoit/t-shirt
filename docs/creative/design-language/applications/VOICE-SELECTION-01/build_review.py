"""Render measured SVG placements of unchanged PNGs; no raster edits."""
import hashlib, html, itertools, json, os, pathlib, subprocess
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
ASSETS = ROOT / 'assets'
BLANK = ROOT.parent / 'CAR-WRONG-04/blanks/Ivory.png'
M = {x['label']: x for x in json.loads((ROOT / 'artwork-manifest.json').read_text())}
COUNTER = itertools.count()
IVORY = '#fff4d9'

def meta(path):
    im = Image.open(path)
    alpha = im.getchannel('A')
    box = alpha.point(lambda v: 255 if v >= 16 else 0).getbbox()
    return {'native_pixels': list(im.size), 'visible_bounds': list(box),
            'alpha_threshold': 16, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}

META = {k: meta(ROOT / v['artwork']) for k, v in M.items()}

def text(s, x, y, size=25):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="#242c29">{html.escape(s)}</text>'

def img(path, x, y, w, h):
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{html.escape(path.resolve().as_uri())}"/>'

def art(k, x, y, w):
    a, b, c, d = META[k]['visible_bounds']
    nw, nh = META[k]['native_pixels']
    scale = w / (c - a)
    h = (d - b) * scale
    clip = 'c' + str(next(COUNTER))
    return f'<defs><clipPath id="{clip}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{clip})">' + img(ROOT / M[k]['artwork'], x-a*scale, y-b*scale, nw*scale, nh*scale) + '</g>'

def shirt(k, x, y, width):
    w = width * 17.8
    return f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="{IVORY}"/>' + img(BLANK, 0, 0, 602, 602) + art(k, 303-w/2, 97+2*17.8, w) + '</g>'

def render(name, w, h, parts):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#f8f7f3"/>' + ''.join(parts) + '</svg>'
    path = ASSETS / (name + '.svg')
    path.write_text(s)
    subprocess.run(['inkscape', str(path), '--export-filename='+str(path.with_suffix('.png'))], check=True, capture_output=True)
    for source in [BLANK] + [ROOT / v['artwork'] for v in M.values()]:
        s = s.replace(source.resolve().as_uri(), os.path.relpath(source, ASSETS))
    path.write_text(s)

def main():
    details, shirts, footprints = [], [], []
    for col, k in enumerate(['A', 'B']):
        x = 18 + 622*col
        a, b, c, d = META[k]['visible_bounds']
        w = 560
        h = w*(d-b)/(c-a)
        details += [text(k, x+301, 40, 30), f'<rect x="{x}" y="60" width="602" height="650" rx="8" fill="{IVORY}"/>', art(k, x+(602-w)/2, 60+(650-h)/2, w)]
        shirts += [text(k, x+301, 40, 30), shirt(k, x, 62, 9.5)]
        for row, width in enumerate([8.25, 9.5]):
            y = row*660 + 16
            footprints += [text(f'{k} · {width:.2f} inches', x+301, y+26), shirt(k, x, y+46, width)]
    render('artwork-comparison', 1260, 734, details)
    render('shirt-comparison', 1260, 686, shirts)
    render('footprint-comparison', 1260, 1340, footprints)
    specs = {'status': 'Aesthetic placement simulation; physical garment geometry unverified',
             'geometry': {'blank_pixels': [602, 602], 'pixels_per_nominal_inch': 17.8, 'center_x_px': 303, 'print_origin_y_px': 97, 'top_from_print_origin_in': 2, 'canvas_in': [12, 16]},
             'tested_widths_in': [8.25, 9.5], 'review_width_in': 9.5,
             'artwork': {k: {**v, 'garment': 'Ivory', 'at_9_50_inches': {'height_in': round(9.5*(v['visible_bounds'][3]-v['visible_bounds'][1])/(v['visible_bounds'][2]-v['visible_bounds'][0]), 3), 'effective_ppi': round((v['visible_bounds'][2]-v['visible_bounds'][0])/9.5, 1)}} for k, v in META.items()},
             'blank_sha256': hashlib.sha256(BLANK.read_bytes()).hexdigest(),
             'renderer': 'Inkscape; original PNG bytes preserved, alpha bounds >=16, no recoloring or retouching'}
    (ROOT / 'layout-specs.json').write_text(json.dumps(specs, indent=2)+'\n')
    print(json.dumps(specs))

if __name__ == '__main__':
    main()
