"""Measured SVG layouts of unchanged source/derivative images, rendered by Inkscape."""
from pathlib import Path
from PIL import Image
import json,html,os,subprocess,hashlib,itertools
ROOT=Path(__file__).resolve().parent;DL=ROOT.parent.parent;BL=DL/'applications/CAR-WRONG-04/blanks'
COLORS={'Ivory':'#fff4d9','Pepper':'#565551','Blue-Jean':'#677f91','Moss':'#72796a'}
SEQ=itertools.count()
def text(s,x,y,size=20):return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{size}" fill="#242424">{html.escape(s)}</text>'
def image(p,x,y,w,h,dest):return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="{html.escape(os.path.relpath(p,dest))}"/>'
def dims(p):
 im=Image.open(p);b=im.getchannel('A').point(lambda a:255 if a>=16 else 0).getbbox();return im.size,b
def art(p,x,y,width,dest):
 (iw,ih),b=dims(p);s=width/(b[2]-b[0]);height=(b[3]-b[1])*s;cid='c'+str(next(SEQ))
 return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{width}" height="{height}"/></clipPath></defs><g clip-path="url(#{cid})">'+image(p,x-b[0]*s,y-b[1]*s,iw*s,ih*s,dest)+'</g>'
def shirt(p,color,width,x,y,dest):
 px=width*17.8
 return f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="{COLORS[color]}"/>'+image(BL/(color+'.png'),0,0,602,602,dest)+art(p,303-px/2,132.6,px,dest)+'</g>'
def render(dest,name,w,h,parts,scale=1):
 dest.mkdir(parents=True,exist_ok=True);svg=dest/(name+'.svg');svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#f7f5ee"/>'+''.join(parts)+'</svg>')
 subprocess.run(['inkscape',str(svg),'--export-width='+str(round(w*scale)),'--export-filename='+str(svg.with_suffix('.png'))],capture_output=True,check=True)
def production():
 dest=ROOT/'review';configs={'H':('H-v2.png','Ivory'),'TE':('TE-v2.png','Pepper'),'B2':('B2-v1.png','Ivory')};combined=[]
 for j,(k,(name,col)) in enumerate(configs.items()):
  old=DL/'studies/TASTE-TARGETED-02/applications'/name;new=ROOT/'assets'/(k+'-vector-native-v1.png');parts=[];detail=[]
  for i,(label,p) in enumerate([('Approved master',old),('Production candidate',new)]):
   x=15+620*i;parts +=[text(k+' — '+label,x+301,30),shirt(p,col,9.5,x,50,dest)]
   sz,b=dims(p);w=min(540,700*(b[2]-b[0])/(b[3]-b[1]));h=w*(b[3]-b[1])/(b[2]-b[0]);detail +=[text(k+' — '+label,x+301,30),f'<rect x="{x}" y="50" width="602" height="750" fill="{COLORS[col]}"/>',art(p,x+(602-w)/2,50+(750-h)/2,w,dest)]
  parts +=[text('Same 9.5 in width and anchor. Local simulation; physical/provider review separate.',625,688,15)]
  render(dest,k+'-comparison',1250,710,parts);render(dest,k+'-detail',1250,820,detail)
  render(dest,k+'-shirt',640,710,[text(k+' production candidate | '+col,320,30),shirt(new,col,9.5,19,50,dest),text('9.5 in. Local simulation; not provider-verified.',320,688,16)])
  combined +=[text(k+' | '+col,316+620*j,30),shirt(new,col,9.5,15+620*j,50,dest)]
 render(dest,'Three-production-candidates',1870,710,combined+[text('Prepared candidates. Approved masters preserved; physical print assessment pending.',935,688,17)])
def applications():
 root=ROOT.parent/'LIBRARY-APPLICATION-02';dest=root/'review';results={}
 configs={'C01':('Pepper',8.5),'NB':('Ivory',9.5)}
 for k,(preferred,width) in configs.items():
  versions=sorted((root/'assets').glob(k+'-v*.png'))
  for p in versions:
   render(dest,p.stem+'-shirt',640,710,[text(p.stem+' | '+preferred+' | '+str(width)+' in',320,30),shirt(p,preferred,width,19,50,dest),text('Local simulation; physical fit and color unverified.',320,688,16)])
  p=versions[-1];parts=[]
  for i,w in enumerate([8.5,9.5]):
   x=15+620*i;parts +=[text(k+' | '+str(w)+' in',x+301,30),shirt(p,preferred,w,x,50,dest)]
  render(dest,k+'-footprints',1250,710,parts+[text('Same art/color/anchor. Garment geometry approximate.',625,688,16)])
  parts=[]
  for i,col in enumerate(COLORS):
   x=15+620*(i%2);y=50+650*(i//2);parts +=[text(k+' | '+col,x+301,y-18),shirt(p,col,width,x,y,dest)]
  render(dest,k+'-colors',1250,1360,parts+[text('Approved trial palette, local screen approximations; artwork unchanged.',625,1338,16)])
  sz,b=dims(p);results[k]={'master':str(p.relative_to(root)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'pixels':sz,'visible_bounds_alpha16':b,'review_color':preferred,'visible_width_in':width,'visible_height_in':round(width*(b[3]-b[1])/(b[2]-b[0]),5),'native_effective_ppi':round((b[2]-b[0])/width,2),'left_from_12x16_origin_in':(12-width)/2,'top_from_origin_in':2,'nominal_flat_width_proportions':{s:round(width/n,4) for s,n in {'S':18.25,'L':22,'2XL':26}.items()},'reference_size':'Unknown; local geometry not physically calibrated'}
 parts=[]
 for j,(k,v) in enumerate(results.items()):
  parts +=[text(k+' | '+v['review_color'],316+620*j,30),shirt(root/v['master'],v['review_color'],v['visible_width_in'],15+620*j,50,dest)]
 render(dest,'Two-designs',1250,710,parts+[text('New application candidates. Review only; no replacement or production approval.',625,688,15)])
 (root/'Layouts.json').write_text(json.dumps({'geometry':'Inherited 17.8 px/in, origin y97, top 2 in; collar gap approx 51.6px, not physical inches.','designs':results},indent=2)+'\n')
if __name__=='__main__':
 import sys
 if '--applications-only' not in sys.argv:production()
 applications()
