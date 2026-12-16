"""Build pilot comparisons from unchanged PNGs using SVG/Inkscape.
Pillow is used for metadata and numerical validation only, never painting.
"""
from pathlib import Path
import hashlib, html, json, subprocess
from PIL import Image
ROOT=Path(__file__).resolve().parent
A=ROOT/'assets'
APPS=ROOT.parent
SOURCE=APPS/'R012-V03-02/assets/S-initial.png'
CAR=APPS/'CAR-WRONG-05/assets/A-heritage-spacing-v2.png'
BLANKS=APPS/'CAR-WRONG-04/blanks'
NS='xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'

def meta(p):
    im=Image.open(p); alpha=im.getchannel('A')
    return dict(size=list(im.size),bounds=list(alpha.point(lambda x:255 if x>=16 else 0).getbbox()),sha256=hashlib.sha256(p.read_bytes()).hexdigest())

def image(p,x,y,w,h):
    import os
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{html.escape(os.path.relpath(p,A))}"/>'

def label(s,x,y,size=24):
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" text-anchor="middle" fill="#27352f">{html.escape(s)}</text>'

def save(name,w,h,parts,bg=None):
    p=A/(name+'.svg')
    back=f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ''
    p.write_text(f'<svg {NS} width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+back+''.join(parts)+'</svg>')
    subprocess.run(['inkscape',str(p),'--export-filename='+str(p.with_suffix('.png'))],check=True,capture_output=True)
    return p.with_suffix('.png')

def fit(p,box):
    m=meta(p); a,b,c,d=m['bounds']; x,y,w,h=box
    scale=min(w/(c-a),h/(d-b))
    px=x+(w-(c-a)*scale)/2
    py=y+h-(d-b)*scale
    return image(p,px-a*scale,py-b*scale,m['size'][0]*scale,m['size'][1]*scale),[px,py,(c-a)*scale,(d-b)*scale]

placements={}
for key,filename in [('S1','nesting-bowls-illustration.png'),('S2','sewing-machine-illustration.png')]:
    art,bounds=fit(A/filename,(95,121,1032,719))
    caption='<defs><clipPath id="caption"><rect x="0" y="880" width="1217" height="413"/></clipPath></defs><g clip-path="url(#caption)">'+image(SOURCE,0,0,1217,1293)+'</g>'
    save(key+'-artwork',1217,1293,[art,caption])
    placements[key]=bounds

sources={'S0':SOURCE,'S1':A/'S1-artwork.png','S2':A/'S2-artwork.png'}
names={'S0':'Original single bowl','S1':'Nesting bowl set','S2':'Vintage sewing machine'}

def s_art(key,x,y,w):
    # All versions use the ORIGINAL source-coordinate frame, not independent bounding-box normalization.
    scale=w/1098
    return image(sources[key],x-63*scale,y-121*scale,1217*scale,1293*scale)

def s_shirt(key,x,y):
    width=9.5*17.8
    return '<g transform="translate('+str(x)+','+str(y)+')"><rect width="602" height="602" fill="#6b7053"/>'+image(BLANKS/'Moss.png',0,0,602,602)+s_art(key,303-width/2,97+2*17.8,width)+'</g>'

artparts=[];shirtparts=[]
for i,key in enumerate(sources):
    x=20+i*622
    artparts+=[label(key+' · '+names[key],x+301,42),f'<rect x="{x}" y="65" width="602" height="664" rx="10" fill="#72796a"/>',s_art(key,x+36,108,530)]
    shirtparts+=[label(key+' · '+names[key],x+301,42),s_shirt(key,x,65)]
artparts+=[label('Identical caption, rule and scale · warm ivory on a flat Moss backdrop',943,765,20)]
shirtparts+=[label('Comfort Colors 1717 · Moss · same caption scale and placement · local shirt previews',943,709,19)]
save('S-artwork-comparison',1886,790,artparts,'#f7f6f1')
save('S-shirt-comparison',1886,738,shirtparts,'#f7f6f1')

cm=meta(CAR)
def c_art(x,y,w):
    a,b,c,d=cm['bounds'];scale=w/(c-a)
    return image(CAR,x-a*scale,y-b*scale,cm['size'][0]*scale,cm['size'][1]*scale)
cwidth=8.5*17.8
parts=[label('CAR: WRONG · approved design retained',630,42),
'<rect x="20" y="65" width="602" height="602" fill="#fff4d9"/>',
c_art(55,135,532),
'<g transform="translate(642,65)"><rect width="602" height="602" fill="#fff4d9"/>',
image(BLANKS/'Ivory.png',0,0,602,602),c_art(303-cwidth/2,97+1.5*17.8,cwidth),'</g>',
label('Heritage round05 v2 · Comfort Colors 1717 / Ivory · original 8.5-inch design',630,709,19)]
save('CAR-approved-review',1264,738,parts,'#f7f6f1')

manifest={'date':'2026-12-16','status':'provisional creative pilot, not production files',
 'source_S':meta(SOURCE),'approved_CAR':cm,'illustrations':{p.name:meta(p) for p in [A/'nesting-bowls-illustration.png',A/'sewing-machine-illustration.png']},
 'source_coordinate_object_placements':placements,
 'controls':{'caption_clip_y':880,'caption_pixels':'unchanged source pixels, same position and scale','S_frame':[63,121,1161,1162],'S_nominal_width_in':9.5,'S_nominal_frame_height_in':1041/1098*9.5,'S_top_from_print_origin_in':2,'object_field':[95,121,1032,719],'object_alignment':'fit without distortion, centered horizontally, bottom aligned at source y=840','CAR_width_in':8.5,'CAR_top_from_print_origin_in':1.5},
 'limits':['Actual garment photograph size and physical calibration unknown.','Generated object shape, optical weight and ink color may differ; source lettering is held fixed.','Fixed illustration field and caption positions; visible top of each object varies with its natural proportions.','No new Printful upload, physical proof or customer test.']}
(A.parent/'asset-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'placements':placements,'S0_sha256':manifest['source_S']['sha256'],'CAR_sha256':cm['sha256'],'outputs':[p.name for p in A.glob('*.png')]}))

