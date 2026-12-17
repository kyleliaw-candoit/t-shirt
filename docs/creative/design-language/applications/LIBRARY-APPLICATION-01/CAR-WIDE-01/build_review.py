"""Reproducible SVG placement of unchanged masters; Pillow reads metadata only."""
from pathlib import Path
import json,hashlib,html,os,subprocess,itertools
from PIL import Image
P=Path(__file__).resolve().parent;A=P/'assets';D=P.parents[2]
B=D/'applications/CAR-WRONG-04/blanks'
FILES={'Earlier tall':D/'studies/TASTE-60-01/applications/CAR-study-v1.png',
       'Latest tall':P.parent/'assets/L-CAR-v1.png',
       'W1':A/'W1-v1.png','W2':A/'W2-v1.png'}
if (A/'W2-v2.png').exists():FILES['W2']=A/'W2-v2.png'
M={};counter=itertools.count()
for k,p in FILES.items():
 im=Image.open(p);a=im.getchannel('A');bb=a.point(lambda x:255 if x>=16 else 0).getbbox()
 M[k]={'path':os.path.relpath(p,P),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'pixels':list(im.size),'bounds':list(bb),'alpha_threshold':16}
def text(s,x,y,size=20):
 return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{size}" fill="#242424">{html.escape(s)}</text>'
def img(p,x,y,w,h):
 return f'<image href="{html.escape(os.path.relpath(p,A))}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def art(k,x,y,w):
 m=M[k];a,b,c,d=m['bounds'];iw,ih=m['pixels'];s=w/(c-a);cid='c'+str(next(counter));h=(d-b)*s
 return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">'+img(FILES[k],x-a*s,y-b*s,iw*s,ih*s)+'</g>'
def shirt(k,w,x,y):
 return f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="#fff4d9"/>'+img(B/'Ivory.png',0,0,602,602)+art(k,303-w*17.8/2,132.6,w*17.8)+'</g>'
def render(name,w,h,parts):
 p=A/(name+'.svg');p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="100%" height="100%" fill="#f6f3eb"/>'+''.join(parts)+'</svg>')
 subprocess.run(['inkscape',str(p),'--export-filename='+str(p.with_suffix('.png'))],capture_output=True,check=True)
parts=[]
for j,k in enumerate(['W1','W2']):
 parts +=[text(k+(' | Compact heritage' if k=='W1' else ' | Loose hand-drawn'),316+j*620,30),shirt(k,9.5,15+j*620,50)]
parts +=[text('Same Ivory blank and 9.5-inch nominal width; review simulations.',625,687,16)]
render('Two-wide-designs',1250,710,parts)
parts=[]
for j,k in enumerate(FILES):
 x=(j%2)*620;y=(j//2)*650
 parts +=[text(k+' | 9.5 in',316+x,30+y),shirt(k,9.5,15+x,50+y)]
parts +=[text('Same width / top anchor. Existing masters preserved. Physical fit and color unverified.',625,1337,16)]
render('Four-design-comparison',1250,1360,parts)
for k in ['W1','W2']:
 parts=[]
 for j,w in enumerate([8.5,9.5]):parts +=[text(k+' | '+str(w)+' in',316+j*620,30),shirt(k,w,15+j*620,50)]
 render(k+'-footprints',1250,710,parts+[text('Nominal widths; the artwork is unchanged between placements.',625,687,16)])
 m=M[k];bb=m['bounds'];w=940;h=w*(bb[3]-bb[1])/(bb[2]-bb[0])
 render(k+'-detail',1000,round(h+100),[text(k+' | artwork detail',500,30),'<rect x="20" y="50" width="960" height="'+str(h+30)+'" fill="#fff4d9"/>',art(k,30,65,w)])
for k,m in M.items():
 bb=m['bounds'];m['nominal_9_5_in']={'visible_width_in':9.5,'visible_height_in':round(9.5*(bb[3]-bb[1])/(bb[2]-bb[0]),4),'native_effective_ppi':round((bb[2]-bb[0])/9.5,2)}
out={'status':'Review simulation; not production ready','geometry':{'pixels_per_nominal_inch':17.8,'print_origin_y_px':97,'top_offset_in':2,'highest_ink_y_px':132.6,'photographed_garment_size':'unknown','physical_calibration':'unverified'},'blank_sha256':hashlib.sha256((B/'Ivory.png').read_bytes()).hexdigest(),'artwork':M}
(P/'Layouts.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
