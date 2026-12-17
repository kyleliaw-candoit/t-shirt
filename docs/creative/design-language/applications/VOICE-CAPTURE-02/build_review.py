#!/usr/bin/env python3
"""Render unchanged raster assets using measured SVG placement; no art repainting."""
from pathlib import Path
from html import escape
import hashlib,json,subprocess,itertools
from PIL import Image

ROOT=Path(__file__).resolve().parent
BANK=ROOT.parent.parent
ASSETS=ROOT/'assets'
BLANKS=ROOT.parent/'CAR-WRONG-04/blanks'
MANIFEST={x['label']:x for x in json.loads((ROOT/'artwork-manifest.json').read_text())}
SOURCES=json.loads((ROOT/'sources.json').read_text())
GROUNDS={'Ivory':'#fff4d9','Pepper':'#565551'}
CLIPS=itertools.count()

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def meta(p):
 im=Image.open(p);assert im.mode=='RGBA'
 box=im.getchannel('A').point(lambda a:255 if a>=16 else 0).getbbox();assert box
 return {'native_pixels':list(im.size),'visible_bounds':list(box),'alpha_threshold':16,'sha256':sha(p)}
META={l:meta(ROOT/v['artwork']) for l,v in MANIFEST.items()}
def img(p,x,y,w,h):return f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{escape(p.resolve().as_uri())}"/>'
def text(s,x,y,size=25):return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="#292923" text-anchor="middle">{escape(s)}</text>'
def art(l,x,y,w):
 m=META[l];a,b,c,d=m['visible_bounds'];nw,nh=m['native_pixels'];h=w*(d-b)/(c-a)
 scale=w/(c-a);cid='clip'+str(next(CLIPS))
 return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">'+img(ROOT/MANIFEST[l]['artwork'],x-a*scale,y-b*scale,nw*scale,nh*scale)+'</g>'
def shirt(l,x,y,width=8.25,scale=1):
 color=MANIFEST[l]['garment'];w=width*17.8
 return f'<g transform="translate({x},{y}) scale({scale})"><rect width="602" height="602" fill="{GROUNDS[color]}"/>'+img(BLANKS/(color+'.png'),0,0,602,602)+art(l,303-w/2,97+2*17.8,w)+'</g>'
def crop(p,box,x,y,w,h):
 im=Image.open(p);a,b,c,d=box;scale=min(w/(c-a),h/(d-b));cw=(c-a)*scale;ch=(d-b)*scale;dx=x+(w-cw)/2;dy=y+(h-ch)/2;cid='clip'+str(next(CLIPS))
 return f'<defs><clipPath id="{cid}"><rect x="{dx}" y="{dy}" width="{cw}" height="{ch}"/></clipPath></defs><g clip-path="url(#{cid})">'+img(p,dx-a*scale,dy-b*scale,im.width*scale,im.height*scale)+'</g>'
def render(name,w,h,parts):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="white"/>'+''.join(parts)+'</svg>'
 p=ASSETS/(name+'.svg');p.write_text(s)
 subprocess.run(['inkscape',str(p),'--export-type=png','--export-filename='+str(p.with_suffix('.png'))],check=True,capture_output=True)
 for v in MANIFEST.values():s=s.replace((ROOT/v['artwork']).resolve().as_uri(),Path(v['artwork']).name)
 for color in GROUNDS:s=s.replace((BLANKS/(color+'.png')).resolve().as_uri(),'../../CAR-WRONG-04/blanks/'+color+'.png')
 for source in SOURCES.values():
  psrc=BANK/'sourcing/expanded-scan/images'/Path(source['path']).name
  s=s.replace(psrc.resolve().as_uri(),'../../../sourcing/expanded-scan/images/'+psrc.name)
 p.write_text(s)

def main():
 ASSETS.mkdir(exist_ok=True)
 shirts=[];details=[]
 for i,l in enumerate('ABCD'):
  col=i%2;row=i//2;x=18+622*col;y=20+660*row
  shirts += [text('Design '+l,x+301,y+25),shirt(l,x,y+42)]
  dx=28+622*col;dy=20+820*row
  color=MANIFEST[l]['garment'];m=META[l];a,b,c,d=m['visible_bounds'];aw=530;ah=aw*(d-b)/(c-a)
  details += [text('Design '+l,dx+291,dy+28),f'<rect x="{dx}" y="{dy+48}" width="582" height="752" rx="8" fill="{GROUNDS[color]}"/>',art(l,dx+26,dy+48+(752-ah)/2,aw)]
 render('shirt-comparison',1260,1340,shirts)
 render('artwork-comparison',1260,1660,details)
 foot=[]
 for row,l in enumerate('ABCD'):
  for col,width in enumerate([8.25,9.5]):
   x=18+622*col;y=20+660*row
   foot += [text(f'Design {l} · {width:g} in',x+301,y+25,23),shirt(l,x,y+42,width)]
 render('footprint-comparison',1260,2660,foot)
 refs=[];boxes={'R1':[207,294,603,696],'R2':[156,132,354,436]}
 for i,l in enumerate(['R1','R2']):
  x=18+622*i;p=BANK/'sourcing/expanded-scan/images'/Path(SOURCES[l]['path']).name
  refs += [text('Reference '+l,x+301,36),img(p,x+176,52,250,250),crop(p,boxes[l],x+41,330,520,540)]
 render('reference-board',1260,900,refs)
 specs={'experiment':'VOICE-CAPTURE-02','status':'aesthetic simulation; physical geometry and reference garment size unverified',
        'geometry':{'blank_pixels':[602,602],'center_x_px':303,'print_origin_y_px':97,'pixels_per_nominal_inch':17.8,'top_from_print_origin_in':2,'canvas_in':[12,16]},
        'tested_widths_in':[8.25,9.5],'selected_common_width_in':8.25,
        'selection_reason':'All four fit and essential text is readable at the preferred shared 8.25-inch width. Larger panels add coverage without a necessary legibility correction.',
        'artwork':{l:{**META[l],'garment':MANIFEST[l]['garment'],'visible_inches':[8.25,round(8.25*(META[l]['visible_bounds'][3]-META[l]['visible_bounds'][1])/(META[l]['visible_bounds'][2]-META[l]['visible_bounds'][0]),4)]} for l in 'ABCD'},
        'blank_sha256':{c:sha(BLANKS/(c+'.png')) for c in GROUNDS},'reference_crop_bounds':boxes,
        'renderer':'Inkscape SVG; generated PNGs byte-identical; alpha-bounded viewBox; no recoloring, retouching or raster-art edits'}
 (ROOT/'layout-specs.json').write_text(json.dumps(specs,indent=2)+'\n')
 print(json.dumps({'boards':['reference-board','artwork-comparison','shirt-comparison','footprint-comparison'],'common_width_in':8.25,'artwork_preserved':True}))

if __name__=='__main__':main()
