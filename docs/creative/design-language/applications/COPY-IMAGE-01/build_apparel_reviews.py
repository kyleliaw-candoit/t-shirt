"""Measured review layouts of unchanged generated artwork and a concept blank.

SVG transforms set candidate artwork inches; the garment projection is explicitly
uncalibrated. This does not certify physical fit, provider color or print quality.
No source pixels, ink colors or garment pixels are edited by this script.
"""
from pathlib import Path
from PIL import Image
import hashlib, html, json, os, subprocess

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'review'
BLANK=OUT/'Blossom-concept-blank.png'
ART=ROOT/'artwork/T2-v7-lettering.png'
PRIOR=ROOT/'artwork/T2-v5-elegant.png'
# Visual estimate of torso projection, not a verified photographed size.
PX_PER_IN=27.5
CENTER=627
PRINT_ORIGIN_Y=290
TOP_IN=2
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def image(p,x,y,w,h):
    href=html.escape(os.path.relpath(p,OUT))
    return f'<image href="{href}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def info(p):
    im=Image.open(p)
    return im.size, im.getchannel('A').point(lambda a:255 if a>=16 else 0).getbbox()
def artwork(p,width):
    (iw,ih),(x0,y0,x1,y1)=info(p)
    s=width*PX_PER_IN/(x1-x0)
    left=CENTER-width*PX_PER_IN/2
    top=PRINT_ORIGIN_Y+TOP_IN*PX_PER_IN
    return image(p,left-x0*s,top-y0*s,iw*s,ih*s)
def shirt(p,width): return image(BLANK,0,0,1254,1254)+artwork(p,width)
def render(name,w,h,parts):
    p=OUT/(name+'.svg')
    p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="white"/>'+''.join(parts)+'</svg>')
    subprocess.run(['inkscape',str(p),'--export-filename='+str(p.with_suffix('.png'))],check=True,capture_output=True)
def label(text,x,y):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="18" fill="#333">{html.escape(text)}</text>'
for width in [9.5,10.5]: render('T2-v7-Blossom-'+str(width).replace('.','p'),1254,1254,[shirt(ART,width)])
parts=[]
for i,width in enumerate([9.5,10.5]):
    parts.extend([label(f'{width} in candidate — approximate garment projection',320+640*i,25),f'<g transform="translate({640*i},40) scale(0.51)">'+shirt(ART,width)+'</g>'])
parts.append(label('Same artwork, blank and anchor. Concept review; physical size/color unverified.',640,716))
render('T2-v7-footprints',1280,740,parts)
parts=[]
for i,(p,title) in enumerate([(PRIOR,'V5 — scene and caption'),(ART,'V7 — fitted lettering and lamp')]):
    parts.extend([label(title,320+640*i,25),f'<g transform="translate({640*i},40) scale(0.51)">'+shirt(p,10.5)+'</g>'])
parts.append(label('Both at 10.5 in candidate width on the same concept blank; approximate projection.',640,716))
render('T2-v5-v7-shirt-comparison',1280,740,parts)
data={'date':'2026-12-19','timezone':'America/Chicago','status':'Creative review only; no production or physical calibration','artwork':'artwork/T2-v7-lettering.png','artwork_sha256':sha(ART),'blank':'review/Blossom-concept-blank.png','blank_sha256':sha(BLANK),'blank_provenance':'Image-generated design-review blank informed by retained Blossom source photograph; not a Printful export','projection':{'pixels_per_artwork_inch':PX_PER_IN,'print_origin_y_px':PRINT_ORIGIN_Y,'top_from_origin_in':TOP_IN,'highest_ink_y_px':PRINT_ORIGIN_Y+TOP_IN*PX_PER_IN,'estimated_lower_front_collar_rib_y_px':258,'estimated_collar_gap_px':87,'reference_garment_size':'Unknown','physical_collar_gap':'Unverified; pixel estimate is not a measured inch distance'},'candidates':[],'sale_colorways':[],'provider_verified':False}
sz,b=info(ART)
for width in [9.5,10.5]:
    data['candidates'].append({'visible_width_in':width,'visible_height_in':round(width*(b[3]-b[1])/(b[2]-b[0]),6),'left_from_12in_canvas_in':(12-width)/2,'top_from_canvas_origin_in':2,'native_effective_ppi':round((b[2]-b[0])/width,2),'nominal_flat_width_ratios':{s:round(width/w,4) for s,w in {'S':18.25,'L':22,'2XL':26}.items()},'review_image':'review/T2-v7-Blossom-'+str(width).replace('.','p')+'.png'})
data['selected_width_in']=10.5
data['review_color_hypothesis']='Blossom'
data['selection_basis']='More useful tag and small-phrase reading while retaining surrounding cloth; internal Creative Director review only.'
(ROOT/'Apparel-layouts.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps(data['candidates'],indent=2))
