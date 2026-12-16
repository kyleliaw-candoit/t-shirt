"""Render measured SVG placements of unchanged source PNGs. No raster edits."""
import json,pathlib,hashlib,subprocess,html,itertools,os
from PIL import Image
ROOT=pathlib.Path(__file__).resolve().parent
ASSETS=ROOT/'assets';BLANKS=ROOT.parent/'CAR-WRONG-04/blanks'
BANK=ROOT.parent.parent
M={x['label']:x for x in json.loads((ROOT/'artwork-manifest.json').read_text())}
G={'Ivory':'#fff4d9','Pepper':'#565551'};C=itertools.count()
def meta(p):
 im=Image.open(p);a=im.getchannel('A');hist=a.histogram();box=a.point(lambda v:255 if v>=16 else 0).getbbox()
 return {'native_pixels':list(im.size),'visible_bounds':list(box),'alpha_threshold':16,'fully_transparent_fraction':round(hist[0]/(im.width*im.height),4),'alpha_at_least_240_fraction':round(sum(hist[240:])/(im.width*im.height),4),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
META={k:meta(ROOT/v['artwork']) for k,v in M.items()}
def text(s,x,y,size=25):return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="#242c29">{html.escape(s)}</text>'
def img(p,x,y,w,h):return f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{html.escape(p.resolve().as_uri())}"/>'
def art(k,x,y,w):
 a,b,c,d=META[k]['visible_bounds'];nw,nh=META[k]['native_pixels'];scale=w/(c-a);h=(d-b)*scale;clip='c'+str(next(C))
 return f'<defs><clipPath id="{clip}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{clip})">'+img(ROOT/M[k]['artwork'],x-a*scale,y-b*scale,nw*scale,nh*scale)+'</g>'
def shirt(k,x,y,width):
 w=width*17.8;col=M[k]['garment']
 return f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="{G[col]}"/>'+img(BLANKS/(col+'.png'),0,0,602,602)+art(k,303-w/2,97+2*17.8,w)+'</g>'
def crop(p,box,x,y,w,h):
 im=Image.open(p);a,b,c,d=box;scale=min(w/(c-a),h/(d-b));cw=(c-a)*scale;ch=(d-b)*scale;dx=x+(w-cw)/2;dy=y+(h-ch)/2;clip='c'+str(next(C))
 return f'<defs><clipPath id="{clip}"><rect x="{dx}" y="{dy}" width="{cw}" height="{ch}"/></clipPath></defs><g clip-path="url(#{clip})">'+img(p,dx-a*scale,dy-b*scale,im.width*scale,im.height*scale)+'</g>'
def render(name,w,h,parts):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#f8f7f3"/>'+''.join(parts)+'</svg>';p=ASSETS/(name+'.svg');p.write_text(s)
 subprocess.run(['inkscape',str(p),'--export-filename='+str(p.with_suffix('.png'))],check=True,capture_output=True)
 for f in list(ASSETS.glob('*.png'))+list(BLANKS.glob('*.png')):s=s.replace(f.resolve().as_uri(),os.path.relpath(f,ASSETS))
 for f in (BANK/'sourcing/case-shop-24/images').glob('*'):s=s.replace(f.resolve().as_uri(),os.path.relpath(f,ASSETS))
 p.write_text(s)
def main():
 detail=[];foot=[];shirts=[]
 for col,k in enumerate(['A','B']):
  x=18+622*col;title={'A':'A · Cut-paper play','B':'B · Directional glitch'}[k]
  a,b,c,d=META[k]['visible_bounds'];w=560;h=w*(d-b)/(c-a)
  detail += [text(title,x+301,38),f'<rect x="{x}" y="60" width="602" height="660" rx="10" fill="{G[M[k]["garment"]]}"/>',art(k,x+(602-w)/2,60+(660-h)/2,w)]
  shirts += [text(title,x+301,36),shirt(k,x,58,9.5)]
  for row,width in enumerate([8.25,9.5]):
   y=row*660+16;foot += [text(f'{k} · {width:.2f} inches',x+301,y+26),shirt(k,x,y+46,width)]
 render('initial-artwork-comparison',1260,744,detail);render('initial-shirt-comparison',1260,678,shirts);render('initial-footprint-comparison',1260,1340,foot)
 transfer=[]
 for row,(k,name,title,box) in enumerate([('A','DLS-CS-001.png','Scusi: Longoland / Sauce Town',[370,270,850,750]),('B','DLS-CS-016.jpg','System Failure / GarageWorn',[160,280,940,960])]):
  y=row*710;src=BANK/'sourcing/case-shop-24/images'/name;a,b,c,d=META[k]['visible_bounds'];w=610;h=w*(d-b)/(c-a)
  transfer += [text('REFERENCE · '+title,270,y+35,20),crop(src,box,30,y+80,470,470),text('Source detail, unchanged',265,y+580,18),text(k+' · ORIGINAL APPLICATION',890,y+35,23),f'<rect x="550" y="60" width="1" height="1" fill="none"/>',f'<rect x="550" y="{y+60}" width="680" height="640" rx="8" fill="{G[M[k]["garment"]]}"/>',art(k,550+(680-w)/2,y+60+(640-h)/2,w)]
 render('voice-transfer-board',1260,1425,transfer)
 specs={'status':'Aesthetic placement simulation; physical garment geometry unverified','geometry':{'blank_pixels':[602,602],'pixels_per_nominal_inch':17.8,'center_x_px':303,'print_origin_y_px':97,'top_from_print_origin_in':2,'canvas_in':[12,16]},'tested_widths_in':[8.25,9.5],'artwork':{k:{**v,'garment':M[k]['garment'],'at_9_50_inches':{'height_in':round(9.5*(v['visible_bounds'][3]-v['visible_bounds'][1])/(v['visible_bounds'][2]-v['visible_bounds'][0]),3),'effective_ppi':round((v['visible_bounds'][2]-v['visible_bounds'][0])/9.5,1)}}for k,v in META.items()},'blank_sha256':{c:hashlib.sha256((BLANKS/(c+'.png')).read_bytes()).hexdigest()for c in G},'renderer':'Inkscape: original PNG bytes preserved, alpha bounds >=16, no recoloring or retouching'}
 (ROOT/'layout-specs.json').write_text(json.dumps(specs,indent=2)+'\n');print(json.dumps(specs))
if __name__=='__main__':main()
