"""Place unchanged generated PNGs on retained blanks with SVG/Inkscape.

Pillow reads metadata only; no painting, recoloring or raster editing.
"""
import hashlib, html, itertools, json, os, pathlib, subprocess
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
ASSETS = ROOT / 'assets'
BLANKS = ROOT.parent / 'CAR-WRONG-04/blanks'
COLORS = {'Ivory': '#fff4d9', 'Pepper': '#565551', 'Blue-Jean': '#677f91', 'Moss': '#72796a'}
ART = {'H': 'H-spacing-v2.png', 'S': 'S-initial.png'}
SELECTED = {'H': {'width': 8.25, 'color': 'Ivory'}, 'S': {'width': 9.5, 'color': 'Moss'}}
COUNTER = itertools.count()

def metadata(path):
    im = Image.open(path)
    alpha = im.getchannel('A')
    box = alpha.point(lambda v: 255 if v >= 16 else 0).getbbox()
    hist = alpha.histogram()
    return {'native_pixels': list(im.size), 'visible_bounds': list(box), 'alpha_threshold': 16,
            'zero_alpha_fraction': hist[0]/sum(hist), 'full_alpha_fraction': hist[255]/sum(hist),
            'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}

META = {k: metadata(ASSETS / f) for k,f in ART.items()}

def text(s, x, y, size=24, fill='#252c2c'):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="{fill}">{html.escape(s)}</text>'

def image(path, x, y, w, h):
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{html.escape(os.path.relpath(path, ASSETS))}"/>'

def art(k, x, y, w):
    a,b,c,d = META[k]['visible_bounds']
    nw,nh = META[k]['native_pixels']
    scale = w/(c-a)
    h = (d-b)*scale
    clip = 'clip'+str(next(COUNTER))
    return f'<defs><clipPath id="{clip}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{clip})">'+image(ASSETS/ART[k],x-a*scale,y-b*scale,nw*scale,nh*scale)+'</g>'

def shirt(k, color, width, x, y):
    w=width*17.8
    return f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="{COLORS[color]}"/>'+image(BLANKS/(color+'.png'),0,0,602,602)+art(k,303-w/2,97+2*17.8,w)+'</g>'

def render(name,w,h,parts):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#f7f6f1"/>'+''.join(parts)+'</svg>'
    path=ASSETS/(name+'.svg');path.write_text(svg)
    subprocess.run(['inkscape',str(path),'--export-filename='+str(path.with_suffix('.png'))],check=True,capture_output=True)

def main():
    for k in ART:
        panels=[]
        for i,(color,bg) in enumerate(COLORS.items()):
            x=18+(i%2)*622;y=55+(i//2)*650
            panels += [text(k+' / '+color,x+301,y-14),shirt(k,color,SELECTED[k]['width'],x,y)]
        panels += [text('Local color comparison; unchanged artwork; generic garment geometry is approximate',640,1350,18)]
        render(k+'-colors',1260,1374,panels)
    panels=[]
    for i,k in enumerate(ART):
        for j,width in enumerate([8.25,9.5]):
            x=18+i*622;y=55+j*650
            panels += [text(f'{k} / {width:.2f}-inch visible width',x+301,y-14),shirt(k,SELECTED[k]['color'],width,x,y)]
    panels += [text('Width excludes transparent padding; 2 inches below print-area origin, not collar',640,1350,18)]
    render('footprints',1260,1374,panels)
    details=[];shirts=[]
    for i,k in enumerate(ART):
        x=18+i*622;bg=COLORS[SELECTED[k]['color']]
        a,b,c,d=META[k]['visible_bounds'];w=min(540,770*(c-a)/(d-b));h=w*(d-b)/(c-a)
        details += [text('H / Missed find' if k=='H' else 'S / Years attached',x+301,38),f'<rect x="{x}" y="58" width="602" height="800" rx="8" fill="{bg}"/>',art(k,x+(602-w)/2,58+(800-h)/2,w)]
        shirts += [text(f'{k} / {SELECTED[k]["color"]} / {SELECTED[k]["width"]:.2f} inches',x+301,38),shirt(k,SELECTED[k]['color'],SELECTED[k]['width'],x,58)]
    details += [text('Enlarged artwork on flat review colors; PNG masters remain transparent',630,893,18)]
    shirts += [text('Comfort Colors 1717 aesthetic simulations; actual garment size and physical placement unverified',630,697,16)]
    render('artwork-review',1260,914,details)
    render('shirt-review',1260,718,shirts)
    specs={'geometry_status':'Aesthetic simulation; photographed garment size and physical calibration unknown',
           'geometry':{'blank_pixels':[602,602],'pixels_per_nominal_inch':17.8,'center_x_px':303,'print_origin_y_px':97,'top_from_print_origin_in':2,'canvas_in':[12,16]},
           'tested_widths_in':[8.25,9.5], 'selected':SELECTED,
           'artwork':META,'size_chart_source':'../CAR-WRONG-05/README.md; inherited nominal flat widths, not a new provider measurement',
           'sizes':{'S':18.25,'L':22,'2XL':26},
           'renderer':'Inkscape SVG placing unchanged PNGs. No raster editing, recoloring or retouching.'}
    for k,v in META.items():
        a,b,c,d=v['visible_bounds'];width=SELECTED[k]['width']
        v['selected_visible_inches']=[width,round(width*(d-b)/(c-a),4)]
        v['native_effective_ppi']=round((c-a)/width,2)
        v['left_in']=(12-width)/2;v['top_in']=2
        v['width_percent_of_nominal_flat_garment']={size:round(width/inches*100,1) for size,inches in specs['sizes'].items()}
    specs['blank_sha256']={c:hashlib.sha256((BLANKS/(c+'.png')).read_bytes()).hexdigest() for c in COLORS}
    (ROOT/'layout-specs.json').write_text(json.dumps(specs,indent=2)+'\n')
    print(json.dumps({'selected':SELECTED,'artwork':META}))

if __name__=='__main__':
    main()
