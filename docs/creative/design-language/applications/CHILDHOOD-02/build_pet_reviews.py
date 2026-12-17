"""Review-only layout for the Founder-requested A screen edit.

The original masters and prior comparison boards stay unchanged.
"""
from pathlib import Path
import importlib.util, json, hashlib
from PIL import Image

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('layout',ROOT.parent/'MERCH-175-01/build_reviews.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
OUT=ROOT/'review'
old=ROOT/'assets/A-v1.png';new=ROOT/'assets/A-v2.png';b=ROOT/'assets/B-v2.png'

def board(name,items,note):
    parts=[]
    for i,(label,path,width) in enumerate(items):
        parts += [m.text(label,316+620*i,30),m.shirt(path,'Ivory',width,15+620*i,50,OUT)]
    m.render(OUT,name,10+620*len(items),710,parts+[m.text(note,5+310*len(items),688,15)])

board('A-pet-before-after',[('A-v1 | Before',old,9.5),('A-v2 | Pixel pet added',new,9.5)],
      'Same 9.5-inch footprint and Ivory host. Creative simulation; production paused.')
board('A-v2-shirt',[('A-v2 | Ivory | 9.5 in',new,9.5)],'Creative review; production remains paused.')
board('Current-pair',[('A-v2 | Playful color',new,9.5),('B-v2 | Restrained line',b,10.5)],
      'A: 9.5 in. B: 10.5 in. Local simulations; proposed approval pair.')

# Enlarged viewing aid uses the original image through an SVG clip; no master edits.
x0,y0,x1,y1=510,800,790,1100
scale=1.25;x,y=690,160
parts=[m.text('A-v2 | Ivory | 9.5 in',316,30),m.shirt(new,'Ivory',9.5,15,50,OUT),
       m.text('Pixel pet — enlarged detail',865,80,21),
       f'<rect x="650" y="110" width="430" height="470" fill="#fff4d9"/>',
       f'<defs><clipPath id="pet_detail"><rect x="{x}" y="{y}" width="{(x1-x0)*scale}" height="{(y1-y0)*scale}"/></clipPath></defs>',
       '<g clip-path="url(#pet_detail)">'+m.image(new,x-x0*scale,y-y0*scale,1254*scale,1254*scale,OUT)+'</g>',
       m.text('Small emotional detail; same overall composition.',865,620,15),
       m.text('Local garment simulation. Production remains paused.',550,688,15)]
m.render(OUT,'A-pet-review',1100,710,parts)

im=Image.open(new);bounds=im.getchannel('A').point(lambda v:255 if v>=16 else 0).getbbox()
height=9.5*(bounds[3]-bounds[1])/(bounds[2]-bounds[0])
record={'date':'2026-12-17','master':'assets/A-v2.png',
        'sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'pixels':list(im.size),
        'visible_bounds_alpha16':list(bounds),'review_color':'Ivory','visible_inches':[9.5,round(height,5)],
        'left_from_12x16_origin_inches':1.25,'top_from_origin_inches':2,
        'native_effective_ppi':round((bounds[2]-bounds[0])/9.5,2),
        'scope':'Founder-requested creative screen addition; no production preparation or provider verification.',
        'edit_limit':'Generative edit is not pixel-identical outside the screen; minor tone/texture differences were inspected and judged immaterial at shirt scale.',
        'source_sha256':hashlib.sha256(old.read_bytes()).hexdigest()}
(ROOT/'A-pet-revision.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
