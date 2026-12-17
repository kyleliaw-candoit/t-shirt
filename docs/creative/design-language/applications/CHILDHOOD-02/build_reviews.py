"""Measured creative-review layouts; preserve generated master bytes.

Requires Pillow and Inkscape; reuses the existing garment simulation helper.
No production cleanup, provider upload or physical-calibration claim.
"""
from pathlib import Path
from PIL import Image
import importlib.util, hashlib, json

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('garment_layout', ROOT.parent/'MERCH-175-01/build_reviews.py')
layout = importlib.util.module_from_spec(spec)
spec.loader.exec_module(layout)
OUT = ROOT/'review'
CONFIG = {'A': 'A-v1.png', 'B': 'B-v2.png'}
SELECTED_WIDTH = {'A': 9.5, 'B': 10.5}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def shirt_board(name, items, note):
    parts=[]
    for i,(label,path,color,width) in enumerate(items):
        parts += [layout.text(label,316+620*i,30),layout.shirt(path,color,width,15+620*i,50,OUT)]
    layout.render(OUT,name,10+620*len(items),710,parts+[layout.text(note,5+310*len(items),688,15)])

records={}
for key,filename in CONFIG.items():
    path=ROOT/'assets'/filename
    shirt_board(key+'-footprints',[(f'{key} | Ivory | {w} in',path,'Ivory',w) for w in (9.5,10.5)],
                'Same artwork, color and origin. Local simulation; physical geometry unverified.')
    parts=[]
    for i,color in enumerate(layout.COLORS):
        x=15+620*(i%2);y=50+650*(i//2)
        parts += [layout.text(key+' | '+color,x+301,y-18),layout.shirt(path,color,SELECTED_WIDTH[key],x,y,OUT)]
    layout.render(OUT,key+'-colors',1250,1360,parts+[layout.text('Four-color shortlist; screen approximations, not physical fabric matching.',625,1338,15)])
    shirt_board(key+'-shirt',[(key+' | Ivory | '+str(SELECTED_WIDTH[key])+' in',path,'Ivory',SELECTED_WIDTH[key])],
                'Creative review only; production remains paused.')
    pixels,bounds=layout.dims(path);width=SELECTED_WIDTH[key];height=width*(bounds[3]-bounds[1])/(bounds[2]-bounds[0])
    records[key]={'master':'assets/'+filename,'sha256':sha(path),'pixels':pixels,'visible_bounds_alpha16':bounds,
                  'review_color':'Ivory','visible_inches':[width,round(height,5)],
                  'left_from_12x16_origin_inches':(12-width)/2,'top_from_origin_inches':2,
                  'native_effective_ppi':round((bounds[2]-bounds[0])/width,2),
                  'nominal_flat_shirt_width_fraction':{s:round(width/n,4) for s,n in {'S':18.25,'L':22,'2XL':26}.items()},
                  'size_limit':'Size-chart arithmetic only; provider scaling and actual drape are not verified for this artwork.'}
shirt_board('Two-directions',[(k+' | '+('Color-shaped still life' if k=='A' else 'Open line drawing'),ROOT/'assets'/v,'Ivory',SELECTED_WIDTH[k]) for k,v in CONFIG.items()],
            'A: 9.5 in. B: 10.5 in. Local garment simulations; no production approval.')
shirt_board('Equal-width-directions',[(k+' | Ivory | 9.5 in',ROOT/'assets'/v,'Ivory',9.5) for k,v in CONFIG.items()],
            'Matched 9.5-inch width and anchor. Local simulation, not physical fit evidence.')
shirt_board('B-repair-comparison',[(v,ROOT/'assets'/(v+'.png'),'Ivory',9.5) for v in ['B-v1','B-v2']],
            'Same width and anchor; compare whole-shirt quality separately from intended-voice fidelity.')
old=ROOT.parent/'LIBRARY-APPLICATION-02/assets/NB-v1.png'
shirt_board('Old-new-comparison',[('Previous copy and objects — held',old,'Ivory',9.5),('Revised direction B — creative review',ROOT/'assets/B-v2.png','Ivory',9.5)],
            'Copy, era and visual treatment changed together; this is not a controlled causal test.')
(ROOT/'Layouts.json').write_text(json.dumps({'date':'2026-12-17',
    'purpose':'Creative comparison only; production preparation remains paused.',
    'garment':'Comfort Colors 1717, cached local color/blank images',
    'reference_size':'Unknown; inherited photo geometry is not physically calibrated.',
    'local_transform':'17.8 image px/in, print-origin y=97; highest ink y=132.6 at top=2 in.',
    'estimated_collar_gap_image_px':51.6,
    'collar_limit':'Image-space estimate from lower center outer rib to highest visible ink, not physical inches.',
    'designs':records},indent=2)+'\n')
print(json.dumps(records,indent=2))
