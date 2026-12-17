"""Place unchanged raster masters on the retained Ivory blank; no artwork repainting."""
from pathlib import Path
import json,hashlib,html,os,subprocess,itertools
from PIL import Image
P=Path(__file__).resolve().parent;A=P/'assets';D=P.parents[2];B=D/'applications/CAR-WRONG-04/blanks'
FILES={'Approved tall':D/'studies/TASTE-60-01/applications/CAR-study-v1.png','Before':P.parent/'assets/L-CAR-v1.png','R-v1':A/'R-v1.png'}
if (A/'R-v2.png').exists():FILES['R-v2']=A/'R-v2.png'
SELECTED='R-v2' if 'R-v2' in FILES else 'R-v1';M={};counter=itertools.count()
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
for k in [k for k in FILES if k.startswith('R-')]:
 m=M[k];bb=m['bounds'];w=800;h=w*(bb[3]-bb[1])/(bb[2]-bb[0])
 render(k+'-detail',860,round(h+100),[text(k+' | artwork detail',430,30),'<rect x="20" y="50" width="820" height="'+str(h+30)+'" fill="#fff4d9"/>',art(k,30,65,w)])
 render(k+'-shirt',640,710,[text(k+' | Ivory | 9.5 in',320,30),shirt(k,9.5,19,50),text('Review simulation; physical fit/color unverified.',320,687,16)])
for name,k,label in [('Before-after','Before','Previous measurement study'),('Benchmark-comparison','Approved tall','Approved tall benchmark')]:
 parts=[text(label,316,30),shirt(k,9.5,15,50),text('Recomposed measurement study',936,30),shirt(SELECTED,9.5,635,50),text('Same Ivory blank, nominal 9.5-inch width and top anchor.',625,687,16)]
 render(name,1250,710,parts)
parts=[]
for j,w in enumerate([8.5,9.5]):parts +=[text(SELECTED+' | '+str(w)+' in',316+j*620,30),shirt(SELECTED,w,15+j*620,50)]
render('Footprints',1250,710,parts+[text('Unchanged artwork; nominal placement only.',625,687,16)])
for k,m in M.items():
 bb=m['bounds'];m['nominal_9_5_in']={'visible_width_in':9.5,'visible_height_in':round(9.5*(bb[3]-bb[1])/(bb[2]-bb[0]),4),'native_effective_ppi':round((bb[2]-bb[0])/9.5,2)}
out={'status':'Review only; not a replacement approval or production proof','selected':SELECTED,'geometry':{'pixels_per_nominal_inch':17.8,'print_origin_y_px':97,'top_offset_in':2,'highest_ink_y_px':132.6,'photographed_garment_size':'unknown','physical_calibration':'unverified'},'blank_sha256':hashlib.sha256((B/'Ivory.png').read_bytes()).hexdigest(),'artwork':M}
(P/'Layouts.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
