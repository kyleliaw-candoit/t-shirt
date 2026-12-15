#!/usr/bin/env python3
"""Place unchanged PNGs in reproducible SVG boards; never repaint artwork."""
from pathlib import Path
from html import escape
import hashlib,json,subprocess,itertools
from PIL import Image

ROOT=Path(__file__).resolve().parent
ASSETS=ROOT/'assets'
BLANKS=ROOT.parent/'CAR-WRONG-04/blanks'
BANK=ROOT.parent.parent
MANIFEST={x['label']:x for x in json.loads((ROOT/'artwork-manifest.json').read_text())}
GROUNDS={'Ivory':'#fff4d9','Pepper':'#565551'}
CLIPS=itertools.count()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def meta(p):
 im=Image.open(p);assert im.mode=='RGBA'
 alpha=im.getchannel('A');box=alpha.point(lambda a:255 if a>=16 else 0).getbbox();assert box
 hist=alpha.histogram()
 return {'native_pixels':list(im.size),'visible_bounds':list(box),'alpha_threshold':16,'transparent_fraction':round(hist[0]/(im.width*im.height),4),'opaque_fraction':round(hist[255]/(im.width*im.height),4),'sha256':sha(p)}
META={l:meta(ROOT/v['artwork']) for l,v in MANIFEST.items()}
def img(p,x,y,w,h):return f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{escape(p.resolve().as_uri())}"/>'
def text(s,x,y,size=29):return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="#292923" text-anchor="middle">{escape(s)}</text>'
def art(l,x,y,w):
 a,b,c,d=META[l]['visible_bounds'];nw,nh=META[l]['native_pixels'];h=w*(d-b)/(c-a);scale=w/(c-a);cid='clip'+str(next(CLIPS))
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
 for name in ['DLS-ETSY-016.jpg','DLS-ZZ-029.jpg']:
  psrc=BANK/'sourcing/expanded-scan/images'/name
  s=s.replace(psrc.resolve().as_uri(),'../../../sourcing/expanded-scan/images/'+name)
 p.write_text(s)
def main():
 for group in ['L','O']:
  labels=[group+str(i) for i in range(1,4)]
  detail=[];shirts=[];foot=[]
  for col,l in enumerate(labels):
   x=20+620*col;color=MANIFEST[l]['garment']
   a,b,c,d=META[l]['visible_bounds'];w=540;h=w*(d-b)/(c-a)
   detail += [text(l,x+300,48),f'<rect x="{x}" y="72" width="600" height="790" rx="8" fill="{GROUNDS[color]}"/>',art(l,x+(600-w)/2,72+(790-h)/2,w)]
   shirts += [text(l,x+301,44),shirt(l,x,66)]
   for row,width in enumerate([8.25,9.5]):
    y=20+660*row
    foot += [text(f'{l} · {width:g} in',x+301,y+25,25),shirt(l,x,y+42,width)]
  render(group.lower()+'-artwork-comparison',1880,884,detail)
  render(group.lower()+'-shirt-comparison',1880,688,shirts)
  render(group.lower()+'-footprint-comparison',1880,1340,foot)
 refs=[]
 for i,(label,name,box) in enumerate([('LE BOOP','DLS-ETSY-016.jpg',[207,294,603,696]),('THE OVERTHINKER','DLS-ZZ-029.jpg',[156,132,354,436])]):
  x=18+622*i;p=BANK/'sourcing/expanded-scan/images'/name
  refs += [text(label,x+301,36,27),img(p,x+176,52,250,250),crop(p,box,x+41,330,520,540)]
 render('reference-board',1260,900,refs)
 specs={'experiment':'VOICE-CONTROL-03','status':'aesthetic simulation; physical garment geometry unverified','selected_common_width_in':8.25,'tested_widths_in':[8.25,9.5],'selection_reason':'8.25 inches is the preregistered preference; inspect both before finalizing.','geometry':{'blank_pixels':[602,602],'center_x_px':303,'print_origin_y_px':97,'pixels_per_nominal_inch':17.8,'top_from_print_origin_in':2,'canvas_in':[12,16]},'artwork':{l:{**META[l],'garment':MANIFEST[l]['garment'],'visible_inches':[8.25,round(8.25*(META[l]['visible_bounds'][3]-META[l]['visible_bounds'][1])/(META[l]['visible_bounds'][2]-META[l]['visible_bounds'][0]),4)],'effective_ppi':round((META[l]['visible_bounds'][2]-META[l]['visible_bounds'][0])/8.25,1)} for l in MANIFEST},'blank_sha256':{c:sha(BLANKS/(c+'.png')) for c in GROUNDS},'renderer':'Inkscape SVG; original PNGs unchanged; alpha bounds at 16; no recoloring, retouching or raster edits'}
 (ROOT/'layout-specs.json').write_text(json.dumps(specs,indent=2)+'\n')
 print(json.dumps({'boards':7,'widths':[8.25,9.5],'originals_preserved':all(sha(ROOT/x['artwork'])==x['sha256'] for x in MANIFEST.values()),'artwork':{l:{k:m[k] for k in ['visible_inches','effective_ppi','transparent_fraction']} for l,m in specs['artwork'].items()}}))
if __name__=='__main__':main()
