"""Measured document layouts of unchanged PNG masters; no artwork repainting.
Run from this directory's repository checkout with Pillow and Inkscape installed.
"""
from pathlib import Path
import json, hashlib, html, os, subprocess, itertools
from PIL import Image
ROOT=Path(__file__).resolve().parent; A=ROOT/'applications'; A.mkdir(exist_ok=True)
DL=ROOT.parent.parent
BL=DL/'applications/CAR-WRONG-04/blanks'
COLORS={'Ivory':'#fff4d9','Pepper':'#565551','Blue-Jean':'#677f91','Moss':'#72796a'}
ART={'CAR-new':A/'CAR-study-v1.png','H-new':A/'H-study-v1.png','CAR-old':DL/'applications/CAR-WRONG-05/assets/A-heritage-spacing-v2.png','H-old':DL/'applications/R012-V03-02/assets/H-spacing-v2.png'}
COUNTER=itertools.count();M={}
for k,p in ART.items():
 i=Image.open(p);a=i.getchannel('A');b=a.point(lambda n:255 if n>=16 else 0).getbbox();hist=a.histogram()
 M[k]={'file':os.path.relpath(p,ROOT),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'native_pixels':list(i.size),'visible_bounds':list(b),'alpha_threshold':16,'zero_alpha_fraction':hist[0]/sum(hist),'full_alpha_fraction':hist[255]/sum(hist)}
def txt(t,x,y,s=22):return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{s}" fill="#292929">{html.escape(t)}</text>'
def img(p,x,y,w,h):return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="{html.escape(os.path.relpath(p,A))}"/>'
def art(k,x,y,w):
 a,b,c,d=M[k]['visible_bounds'];iw,ih=M[k]['native_pixels'];s=w/(c-a);h=(d-b)*s;cid='c'+str(next(COUNTER))
 return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">'+img(ART[k],x-a*s,y-b*s,iw*s,ih*s)+'</g>'
def shirt(k,col,w,x,y):
 px=w*17.8
 return f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="{COLORS[col]}"/>'+img(BL/(col+'.png'),0,0,602,602)+art(k,303-px/2,132.6,px)+'</g>'
def render(name,w,h,parts):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#f7f5ee"/>'+''.join(parts)+'</svg>';p=A/(name+'.svg');p.write_text(s);subprocess.run(['inkscape',str(p),'--export-filename='+str(p.with_suffix('.png'))],check=True,capture_output=True)
for concept,basewidth in [('CAR',8.5),('H',8.25)]:
 parts=[]
 for j,v in enumerate(['old','new']):
  x=15+j*620;parts+=[txt(concept+' — '+('approved baseline' if v=='old' else 'study attempt'),x+301,32),shirt(concept+'-'+v,'Ivory',basewidth,x,50)]
 parts+=[txt(f'Same visible width: {basewidth} in. Local approximation; physical color and garment geometry unverified.',625,689,16)]
 render(concept+'-comparison',1250,710,parts)
 details=[]
 for j,v in enumerate(['old','new']):
  k=concept+'-'+v;a,b,c,d=M[k]['visible_bounds'];w=min(530,760*(c-a)/(d-b));h=w*(d-b)/(c-a);x=j*620+15
  details+=[txt(concept+' — '+v,x+301,35),f'<rect x="{x}" y="55" width="602" height="800" fill="{COLORS["Ivory"]}"/>',art(k,x+(602-w)/2,55+(800-h)/2,w)]
 render(concept+'-detail',1250,880,details)
 parts=[]
 for j,w in enumerate([basewidth,9.5]):
  x=15+j*620;parts+=[txt(f'{concept} new — {w} in visible width',x+301,32),shirt(concept+'-new','Ivory',w,x,50)]
 parts+=[txt('Same art and anchor. Exact canvas inches; approximate relationship to photographed shirt.',625,689,16)]
 render(concept+'-footprints',1250,710,parts)
 parts=[]
 for j,col in enumerate(COLORS):
  x=15+(j%2)*620;y=50+(j//2)*650;parts+=[txt(concept+' new — '+col,x+301,y-18),shirt(concept+'-new',col,9.5 if concept=='CAR' else basewidth,x,y)]
 parts+=[txt('Four inherited local color approximations; unchanged artwork; no current provider verification.',625,1340,16)]
 render(concept+'-colors',1250,1360,parts)
render('CAR-shortlist',640,710,[txt('CAR study candidate — Ivory — 9.5 in',320,32),shirt('CAR-new','Ivory',9.5,19,50),txt('Study simulation; physical color and placement unverified.',320,689,16)])
for k,v in M.items():
 w=8.5 if k.startswith('CAR') else 8.25;a,b,c,d=v['visible_bounds'];v['comparison_width_in']=w;v['visible_height_in']=round(w*(d-b)/(c-a),4);v['native_effective_ppi']=round((c-a)/w,2);v['left_from_print_origin_in']=(12-w)/2;v['top_from_print_origin_in']=2
 v['width_percent_of_inherited_flat_width']={z:round(100*w/f,1) for z,f in {'S':18.25,'L':22,'2XL':26}.items()}
spec={'status':'Study review only; not production files or verified provider previews','renderer':'SVG/Inkscape, unchanged raster masters','geometry':{'pixels_per_nominal_inch':17.8,'canvas_in':[12,16],'print_origin_y_px':97,'top_offset_in':2,'highest_ink_y_px':132.6,'lowest_center_collar_edge_px_approx':81,'collar_gap_px_approx':51.6,'photographed_garment_size':'unknown','physical_calibration':'unverified'},'shortlist':{'CAR':{'file':'CAR-study-v1.png','visible_width_in':9.5,'visible_height_in':round(9.5*1192/1224,4),'native_effective_ppi':round(1224/9.5,2),'color':'Ivory','status':'Founder review pending'},'H':{'status':'Reject new attempt; retain existing approved baseline'}},'four_colors':COLORS,'artwork':M,'blank_hashes':{c:hashlib.sha256((BL/(c+'.png')).read_bytes()).hexdigest() for c in COLORS},'size_evidence':'Inherited nominal flat widths from CAR-WRONG-05. Calculations only, no new provider size-specific fit evidence.'}
(ROOT/'Application-layouts.json').write_text(json.dumps(spec,indent=2)+'\n')
print(json.dumps({k:{f:v[f] for f in ['visible_height_in','native_effective_ppi']} for k,v in M.items()}))
