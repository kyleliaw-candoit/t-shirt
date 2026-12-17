"""Founder-authorized deterministic production derivatives; originals stay unchanged.
Requires Pillow, numpy, vtracer==1.0.0 and Inkscape.
Tracing reconstructs sampled contours; it does not recover unknown original detail.
"""
from pathlib import Path
import json, hashlib, subprocess, re
import numpy as np
from PIL import Image, ImageCms
import vtracer

ROOT=Path(__file__).resolve().parent
DL=ROOT.parent.parent
SOURCE=DL/'studies/TASTE-TARGETED-02/applications'
ASSET=ROOT/'assets'; ASSET.mkdir(exist_ok=True)
OUT=ROOT/'production'; OUT.mkdir(exist_ok=True)
ICC=(ROOT/'sRGB.icc').read_bytes()
EXPECTED={'H':'15c1d896cbce509cc4c4611a74bf3a33ab4d98af528b76a2673e34c047f1eeee','TE':'620dc25da458c7fc04c018bd9e26ac81a2317a1c54fdea6a10a975fcb2ce364f','B2':'0a91081973b2e223b08212a1736ec1d490f09f26033ad92d008fcbbafd6f6975'}
CONFIG={'H':('H-v2.png',12),'TE':('TE-v2.png',8),'B2':('B2-v1.png',16)}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def facts(p):
 im=Image.open(p).convert('RGBA');a=im.getchannel('A');h=a.histogram();bb=a.point(lambda v:255 if v>=16 else 0).getbbox()
 return {'pixels':list(im.size),'visible_bounds_alpha16':list(bb),'zero_alpha_pixels':h[0],'alpha_1_15_pixels':sum(h[1:16]),'alpha_16_239_pixels':sum(h[16:240]),'opaque_pixels':h[255],'sha256':sha(p)}
report={'status':'Build-time technical record; current digital/provider and physical status is recorded separately in Verification.md','source_commit':'e366d66e2aa6b8856838e14c17013d5eb4155923','method':'Return to exact approved masters; remove alpha <=32, restore opaque ink at alpha >=224 with linear edge transition; trace sampled contours into SVG; export at explicit dimensions. No generative redraw used in selected production candidates.','vtracer_version':vtracer.__version__,'designs':{}}
for key,(name,colors) in CONFIG.items():
 src=SOURCE/name
 assert sha(src)==EXPECTED[key],(key,'source changed')
 im=Image.open(src).convert('RGBA');ar=np.array(im);a=ar[:,:,3].astype(np.float32)
 ar[:,:,3]=np.clip((a-32)*255/(224-32),0,255).round().astype(np.uint8)
 ar[ar[:,:,3]==0,:3]=0
 clean=ASSET/(key+'-alpha-clean-v1.png');Image.fromarray(ar).save(clean,icc_profile=ICC)
 svg=OUT/(key+'-vector-v1.svg')
 cfg=vtracer.Config(mode='spline',hierarchical='stacked',filter_speckle=1,color_precision=7,layer_difference=8,corner_threshold=60,length_threshold=1.5,max_iterations=10,splice_threshold=45,path_precision=3,max_colors=colors,optimize=1)
 cfg.convert_file(str(clean),str(svg))
 native=ASSET/(key+'-vector-native-v1.png')
 subprocess.run(['inkscape',str(svg),'--export-filename='+str(native)],check=True,capture_output=True)
 f=facts(native);x0,y0,x1,y1=f['visible_bounds_alpha16'];w=x1-x0;h=y1-y0;scale=9.5/w
 content=svg.read_text();inner=re.search(r'<svg\b[^>]*>(.*)</svg>',content,re.S).group(1)
 # SVG in inches: full front template, highest visible ink 2 in below print origin.
 print_svg=OUT/(key+'-front-12x16-v1.svg')
 print_svg.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="12in" height="16in" viewBox="0 0 12 16">'+f'<g transform="translate({1.25-x0*scale:.8f},{2-y0*scale:.8f}) scale({scale:.10f})">'+inner+'</g></svg>')
 png=OUT/(key+'-front-12x16-300ppi-v1.png')
 subprocess.run(['inkscape',str(print_svg),'--export-dpi=300','--export-filename='+str(png)],check=True,capture_output=True)
 export=Image.open(png);export.save(png,dpi=(300,300),icc_profile=ICC)
 # Match pre/post views at source geometry. These metrics diagnose changes, not aesthetic approval.
 orig=np.array(im).astype(np.float32)/255;vec=np.array(Image.open(native).convert('RGBA')).astype(np.float32)/255
 mask=(orig[:,:,3]>.5)|(vec[:,:,3]>.5)
 oldmask=orig[:,:,3]>.5;newmask=vec[:,:,3]>.5
 iou=float((oldmask&newmask).sum()/(oldmask|newmask).sum())
 mae=float(np.abs(orig[:,:,:3]*orig[:,:,3:]+(1-orig[:,:,3:])*.9-(vec[:,:,:3]*vec[:,:,3:]+(1-vec[:,:,3:])*.9))[mask].mean())
 report['designs'][key]={'source':str(src.relative_to(DL.parent.parent.parent)),'source_facts':facts(src),'clean_facts':facts(clean),'vector_native_facts':f,'export_facts':facts(png),'trace_palette_limit':colors,'native_source_ppi_at_selected_width':round((facts(src)['visible_bounds_alpha16'][2]-facts(src)['visible_bounds_alpha16'][0])/9.5,2),'selected_visible_inches':[9.5,round(h*scale,5)],'front_canvas_inches':[12,16],'left_inches':1.25,'top_inches':2,'ink_silhouette_iou_at_source_grid':round(iou,5),'composited_rgb_mae_on_ink_union':round(mae,5),'vector_sha256':sha(svg),'layout_svg_sha256':sha(print_svg),'interpretation':'Scalable reconstruction improves edge representation and eliminates background haze. Original sampling limits and fine-detail interpretation remain; 300 PPI is export density, not proof of new detail.'}
 print(key,report['designs'][key]['selected_visible_inches'],'IoU',iou,'PNG',png.stat().st_size,flush=True)
(ROOT/'production-manifest.json').write_text(json.dumps(report,indent=2)+'\n')
