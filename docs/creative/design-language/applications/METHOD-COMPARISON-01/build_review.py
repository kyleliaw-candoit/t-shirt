#!/usr/bin/env python3
"""Lay out unchanged generated PNGs on the shared garment using measured SVG.

Requires Pillow for alpha measurements and Inkscape for SVG rasterization.
No raster-art repainting, color conversion, or generative modification occurs.
"""
from pathlib import Path
from html import escape
import hashlib
import json
import subprocess
from PIL import Image

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / 'assets'
BLANK = ROOT.parent / 'CAR-WRONG-04' / 'blanks' / 'Ivory.png'
INK_BG = '#fff4d9'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def measure(path):
    im = Image.open(path)
    assert im.mode == 'RGBA', f'{path.name} requires alpha'
    box = im.getchannel('A').point(lambda a: 255 if a >= 16 else 0).getbbox()
    assert box
    return {'native_pixels': list(im.size), 'visible_alpha_bounds': list(box),
            'alpha_threshold': 16, 'sha256': sha(path)}


META = {label: measure(ASSETS / f'design-{label}-art.png') for label in 'AB'}


def image(path, x, y, w, h):
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{escape(path.as_uri())}"/>'


def art(label, x, y, width):
    meta = META[label]
    left, top, right, bottom = meta['visible_alpha_bounds']
    w, h = right-left, bottom-top
    nw, nh = meta['native_pixels']
    height = width*h/w
    return (f'<svg x="{x}" y="{y}" width="{width}" height="{height}" '
            f'viewBox="{left} {top} {w} {h}" overflow="hidden">' +
            image(ASSETS/f'design-{label}-art.png', 0, 0, nw, nh) + '</svg>')


def text(value, x, y, size=25, fill='#282722'):
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" text-anchor="middle" fill="{fill}">{escape(value)}</text>'


def shirt(label, x, y, inches=10):
    width = inches*17.8
    return (f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="{INK_BG}"/>' +
            image(BLANK,0,0,602,602) + art(label,303-width/2,97+2*17.8,width)+'</g>')


def render(name, width, height, parts):
    content = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
               f'width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
               f'<rect width="{width}" height="{height}" fill="#ffffff"/>'+''.join(parts)+'</svg>')
    path = ASSETS/f'{name}.svg'
    path.write_text(content)
    subprocess.run(['inkscape',str(path),'--export-type=png','--export-filename='+str(path.with_suffix('.png'))],check=True,capture_output=True)
    # Keep committed SVGs portable: relative references, no local machine paths.
    content = content.replace(BLANK.as_uri(),'../../CAR-WRONG-04/blanks/Ivory.png')
    for label in 'AB':
        content = content.replace((ASSETS/f'design-{label}-art.png').as_uri(),f'design-{label}-art.png')
    path.write_text(content)


def main():
    ASSETS.mkdir(exist_ok=True)
    parts = []
    for i,label in enumerate('AB'):
        x = 18+i*622
        parts += [text(f'Design {label}',x+301,38),shirt(label,x,56)]
        parts += [f'<rect x="{x+20}" y="710" width="562" height="450" rx="8" fill="{INK_BG}"/>',
                  text(f'Design {label}',x+301,698,22),art(label,x+31,728,540)]
        individual = [text(f'Design {label}',319,38),shirt(label,18,56),
                      f'<rect x="38" y="710" width="562" height="450" rx="8" fill="{INK_BG}"/>',
                      text(f'Design {label}',319,698,22),art(label,49,728,540)]
        render(f'design-{label}',638,1180,individual)
    render('blind-comparison',1260,1180,parts)
    footprint = []
    for row,inches in enumerate([8.5,10]):
        y = 20+row*660
        for col,label in enumerate('AB'):
            x = 18+col*622
            footprint += [text(f'Design {label} · {inches:g} in',x+301,y+24,22),shirt(label,x,y+42,inches)]
    render('footprint-comparison',1260,1340,footprint)
    specs = {'status':'aesthetic simulation; not provider-verified production geometry',
             'blank':{'path':'../CAR-WRONG-04/blanks/Ivory.png','sha256':sha(BLANK),'model':'Comfort Colors 1717','color':'Ivory','underlay':INK_BG,'pixels':[602,602]},
             'geometry':{'center_x_px':303,'print_origin_y_px':97,'pixels_per_nominal_inch':17.8,'top_from_print_origin_in':2,'canvas_in':[12,16]},
             'tested_widths_in':[8.5,10],'selected_common_width_in':10,
             'selection_reason':'Both fit the shared canvas at 10 inches and retain readable headline and response in the enlarged review. Larger of the preregistered widths selected for both.',
             'rendering':'Inkscape; SVG placement of byte-identical generated PNGs; alpha-bound viewBox; aspect ratio retained',
             'artwork':META}
    (ROOT/'layout-specs.json').write_text(json.dumps(specs,indent=2)+'\n')
    print(json.dumps({'rendered':True,'labels':list(META),'common_width_in':10,'artwork_dimensions':{k:v['native_pixels'] for k,v in META.items()}}))


if __name__ == '__main__':
    main()
