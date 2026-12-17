"""Place unchanged PNG masters on retained local blank images using SVG/Inkscape.
Pillow is used only for file metadata/alpha bounds. No artwork repainting.
"""
from pathlib import Path
import json,hashlib,html,os,subprocess,itertools,re
from PIL import Image
P=Path(__file__).resolve().parent;A=P/'assets';D=P.parent.parent;B=D/'applications/CAR-WRONG-04/blanks'
C={'Ivory':'#fff4d9','Blue-Jean':'#677f91','Pepper':'#565551'};M={};counter=itertools.count()
for p in A.glob('L-*-v*.png'):
 if not re.fullmatch(r'L-(?:CAR|A1)-v\d+',p.stem):continue
 im=Image.open(p); alpha=im.getchannel('A');bb=alpha.point(lambda x:255 if x>=16 else 0).getbbox();h=alpha.histogram();M[p.stem]={'path':'assets/'+p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'pixels':list(im.size),'bounds':list(bb),'alpha_threshold':16,'zero_alpha_fraction':h[0]/sum(h)}
def text(s,x,y,size=20):return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{size}" fill="#242424">{html.escape(s)}</text>'
def img(p,x,y,w,h):return f'<image href="{html.escape(os.path.relpath(p,A))}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def art(k,x,y,w):
 m=M[k];a,b,c,d=m['bounds'];iw,ih=m['pixels'];s=w/(c-a);cid='c'+str(next(counter));h=(d-b)*s
 return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">'+img(P/m['path'],x-a*s,y-b*s,iw*s,ih*s)+'</g>'
def shirt(k,col,w,x,y):return f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="{C[col]}"/>'+img(B/(col+'.png'),0,0,602,602)+art(k,303-w*17.8/2,132.6,w*17.8)+'</g>'
def render(n,w,h,parts):
 p=A/(n+'.svg');p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="100%" height="100%" fill="#f6f3eb"/>'+''.join(parts)+'</svg>');subprocess.run(['inkscape',str(p),'--export-filename='+str(p.with_suffix('.png'))],capture_output=True,check=True)
for k in M:
 render(k+'-footprints',1250,710,sum([[text(k+' | Ivory | '+str(w)+' in',316+j*620,30),shirt(k,'Ivory',w,15+j*620,50)] for j,w in enumerate([8.5,9.5])],[])+[text('Unchanged art; nominal placement, physical fit/color unverified.',625,687,16)])
 render(k+'-colors',1250,710,sum([[text(k+' | '+col+' | 9.5 in',316+j*620,30),shirt(k,col,9.5,15+j*620,50)] for j,col in enumerate(['Ivory','Blue-Jean'])],[])+[text('Inherited local garment simulations; no current provider-color verification.',625,687,16)])
 render(k+'-detail',850,1000,[text(k+' | detail',425,30),'<rect x="20" y="50" width="810" height="930" fill="'+C['Ivory']+'"/>',art(k,425-min(750,900*(M[k]['bounds'][2]-M[k]['bounds'][0])/(M[k]['bounds'][3]-M[k]['bounds'][1]))/2,65,min(750,900*(M[k]['bounds'][2]-M[k]['bounds'][0])/(M[k]['bounds'][3]-M[k]['bounds'][1])))])
selected={c:max([k for k in M if k.startswith(c+'-v')]) for c in ['L-CAR','L-A1']}
parts=[]
for j,(c,k) in enumerate(selected.items()):
 w=9.5 if c=='L-CAR' else 8.5;parts += [text(c+' | Ivory | '+str(w)+' in',316+j*620,30),shirt(k,'Ivory',w,15+j*620,50)]
 m=M[k];a,b,d,e=m['bounds'];m['selected_layout']={'color':'Ivory','visible_width_in':w,'visible_height_in':round(w*(e-b)/(d-a),4),'left_from_print_origin_in':(12-w)/2,'top_from_print_origin_in':2,'native_effective_ppi':round((d-a)/w,2),'flat_width_proportions_percent':{z:round(w/v*100,1) for z,v in {'S':18.25,'L':22,'2XL':26}.items()}}
parts += [text('Review studies; existing approved designs unchanged. Not production proofs.',625,687,16)];render('Two-studies',1250,710,parts)
for c,k in selected.items():
 w=M[k]['selected_layout']['visible_width_in'];render(c+'-review',640,710,[text(c+' | Ivory | '+str(w)+' in',320,30),shirt(k,'Ivory',w,19,50),text('Study simulation; physical fit/color unverified.',320,687,16)])
out={'status':'Review only; not production-ready','renderer':'SVG/Inkscape placement of unchanged PNG artwork','geometry':{'nominal_print_canvas_in':[12,16],'pixels_per_nominal_inch':17.8,'print_origin_y_px':97,'top_offset_in':2,'highest_ink_y_px':132.6,'photographed_garment_size':'unknown','physical_calibration':'unverified'},'selected':selected,'artwork':M,'blank_sha256':{c:hashlib.sha256((B/(c+'.png')).read_bytes()).hexdigest() for c in ['Ivory','Blue-Jean']}}
(P/'Layouts.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
