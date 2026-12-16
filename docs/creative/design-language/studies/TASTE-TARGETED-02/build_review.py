"""Document placement of unchanged raster artwork. No image editing or repainting.
Run this file from a checkout containing the referenced canonical masters and blanks.
Requires Pillow (metadata only) and Inkscape (SVG document rendering).
"""
from pathlib import Path
import json,hashlib,html,os,subprocess,itertools
from PIL import Image
ROOT=Path(__file__).resolve().parent; A=ROOT/'applications';DL=ROOT.parent.parent
BL=DL/'applications/CAR-WRONG-04/blanks'
COLORS={'Ivory':'#fff4d9','Pepper':'#565551','Blue-Jean':'#677f91','Moss':'#72796a'}
ART={}
for c in ['H','TE','B2']:
 for v in [1,2]:
  if (A/f'{c}-v{v}.png').exists():ART[f'{c}-v{v}']=A/f'{c}-v{v}.png'
ART.update({'H-old':DL/'applications/R012-V03-02/assets/H-spacing-v2.png','TE-old':DL/'applications/NEXT-03-2026-10-21/cue-revisions-04/assets/TE-ornate-v4.png','TE-A':DL/'applications/NEXT-03-2026-10-21/assets/TE-playful-v1.png','B2-old':DL/'applications/MVV-PRINTFUL-01/assets/B2-v1.png'})
M={}; counter=itertools.count()
for k,p in ART.items():
 im=Image.open(p);alpha=im.getchannel('A');bb=alpha.point(lambda n:255 if n>=16 else 0).getbbox();hist=alpha.histogram();M[k]={'path':os.path.relpath(p,ROOT),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'native_pixels':list(im.size),'visible_bounds':list(bb),'alpha_threshold':16,'zero_alpha_fraction':hist[0]/sum(hist),'fully_opaque_fraction':hist[255]/sum(hist)}
def txt(s,x,y,sz=20):return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{sz}" fill="#242424">{html.escape(s)}</text>'
def img(p,x,y,w,h):return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="{html.escape(os.path.relpath(p,A))}"/>'
def art(k,x,y,w):
 b=M[k]['visible_bounds'];iw,ih=M[k]['native_pixels'];scale=w/(b[2]-b[0]);h=(b[3]-b[1])*scale;cid='c'+str(next(counter))
 return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">'+img(ART[k],x-b[0]*scale,y-b[1]*scale,iw*scale,ih*scale)+'</g>'
def shirt(k,col,w,x,y):
 px=w*17.8
 return f'<g transform="translate({x},{y})"><rect width="602" height="602" fill="{COLORS[col]}"/>'+img(BL/(col+'.png'),0,0,602,602)+art(k,303-px/2,132.6,px)+'</g>'
def render(name,w,h,parts):
 p=A/(name+'.svg');p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#f7f5ee"/>'+''.join(parts)+'</svg>');subprocess.run(['inkscape',str(p),'--export-filename='+str(p.with_suffix('.png'))],capture_output=True,check=True)
configs={'H':{'base':8.25,'col':'Ivory'},'TE':{'base':8.5,'col':'Pepper'},'B2':{'base':8.5,'col':'Ivory'}}
for c,cf in configs.items():
 latest=c+('-v2' if c+'-v2' in ART else '-v1');cf['latest']=latest
 for ver in [k for k in ART if k.startswith(c+'-v')]:
  render(ver+'-shirt',640,710,[txt(c+' study '+ver.split('-')[-1]+' | '+cf['col']+' | '+str(cf['base'])+' in',320,30),shirt(ver,cf['col'],cf['base'],19,50),txt('Local study simulation; physical fit and color unverified.',320,688,16)])
 for typ,keys in [('comparison',[c+'-old',latest]),('repair',['H-v1','H-v2'] if c=='H' and 'H-v2' in ART else ['TE-v1','TE-v2'] if c=='TE' and 'TE-v2' in ART else [])]:
  if not keys:continue
  parts=[];detail=[]
  for j,k in enumerate(keys):
   x=15+620*j;parts += [txt(k,x+301,32),shirt(k,cf['col'],cf['base'],x,50)]
   b=M[k]['visible_bounds'];w=min(530,730*(b[2]-b[0])/(b[3]-b[1]));h=w*(b[3]-b[1])/(b[2]-b[0]);detail +=[txt(k,x+301,32),f'<rect x="{x}" y="50" width="602" height="780" fill="{COLORS[cf["col"]]}"/>',art(k,x+(602-w)/2,50+(780-h)/2,w)]
  parts +=[txt('Same '+str(cf['base'])+' in visible width and anchor. Approximate shirt geometry.',625,688,16)]
  render(c+'-'+typ,1250,710,parts);render(c+'-'+typ+'-detail',1250,850,detail)
 parts=[]
 for j,w in enumerate([cf['base'],9.5]):
  x=15+j*620;parts += [txt(f'{c} new | {w} in',x+301,32),shirt(latest,cf['col'],w,x,50)]
 parts += [txt('Same art and anchor; exact canvas inches, approximate photographed shirt.',625,688,16)]
 render(c+'-footprints',1250,710,parts)
 parts=[]
 for j,col in enumerate(COLORS):
  x=15+(j%2)*620;y=50+(j//2)*650;parts += [txt(f'{c} new | {col}',x+301,y-18),shirt(latest,col,cf['base'],x,y)]
 parts += [txt('Inherited local color approximations. Artwork unchanged. No current provider verification.',625,1338,16)]
 render(c+'-colors',1250,1360,parts)
 for k in [k for k in M if k.startswith(c+'-')]:
  v=M[k];a,b,d,e=v['visible_bounds'];w=cf['base'];v.update({'comparison_width_in':w,'visible_height_in':round(w*(e-b)/(d-a),4),'native_effective_ppi':round((d-a)/w,2),'left_from_print_origin_in':(12-w)/2,'top_from_print_origin_in':2,'width_percent_of_inherited_flat_width':{z:round(100*w/f,1) for z,f in {'S':18.25,'L':22,'2XL':26}.items()}})
parts=[]
for j,(c,cf) in enumerate(configs.items()):
 cf['review_width_in']=9.5
 k=cf['latest'];bb=M[k]['visible_bounds'];cf['review_height_in']=round(9.5*(bb[3]-bb[1])/(bb[2]-bb[0]),4)
 cf['review_native_effective_ppi']=round((bb[2]-bb[0])/9.5,2)
 cf['review_size_proportions_percent']={z:round(100*9.5/f,1) for z,f in {'S':18.25,'L':22,'2XL':26}.items()}
 x=15+620*j;parts +=[txt(c+' | '+cf['col']+' | 9.5 in',x+301,32),shirt(k,cf['col'],9.5,x,50)]
 render(c+'-review',640,710,[txt(c+' study variant | '+cf['col']+' | 9.5 in',320,32),shirt(k,cf['col'],9.5,19,50),txt('Local study simulation; physical fit and color unverified.',320,688,16)])
parts +=[txt('Three study designs at 9.5 in. Comparisons retain the separate matched widths.',935,688,17)]
render('Three-designs',1870,710,parts)
# Additional T-E comparison retains both approved voices at the same width/color.
parts=[]
for j,k in enumerate(['TE-A','TE-old',configs['TE']['latest']]):
 x=15+j*620;parts +=[txt(k,x+301,32),shirt(k,'Pepper',8.5,x,50)]
parts +=[txt('All at 8.5 in for visual comparison; approved T-E A is normally 8 in.',935,688,16)]
render('TE-three-comparison',1870,710,parts)
meta={'status':'Study review only; not production-ready or verified provider previews','renderer':'SVG/Inkscape; unchanged PNG masters','geometry':{'pixels_per_nominal_inch':17.8,'canvas_in':[12,16],'print_origin_y_px':97,'top_offset_in':2,'highest_ink_y_px':132.6,'lowest_center_collar_edge_px_approx':81,'collar_gap_px_approx':51.6,'photographed_garment_size':'unknown','physical_calibration':'unverified'},'four_colors':COLORS,'configurations':configs,'artwork':M,'blank_sha256':{c:hashlib.sha256((BL/(c+'.png')).read_bytes()).hexdigest() for c in COLORS},'size_evidence':'Inherited flat widths S18.25/L22/2XL26; proportions only, not fit verification.'}
(ROOT/'Application-layouts.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps({k:{p:v[p] for p in ['native_pixels','visible_height_in','native_effective_ppi']} for k,v in M.items()}))
