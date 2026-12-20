"""Build review boards; artwork and provider-export image bytes remain unchanged."""
from pathlib import Path
import importlib.util, json, os
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('merch_reviews',ROOT.parent/'MERCH-175-01/build_reviews.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
dest=ROOT/'review';dest.mkdir(exist_ok=True)
source=ROOT.parent/'COPY-IMAGE-01/artwork/T1-v2.png'
production=ROOT/'production/TE-short-9p5in-front-12x16-v1.png'
parts=[]
for i,(label,p) in enumerate([('Approved source',source),('Prepared derivative',production)]):
    x=15+620*i
    parts.extend([m.text(label,x+301,30),m.shirt(p,'Pepper',9.5,x,50,dest)])
parts.append(m.text('Same 9.5 in width and anchor; local simulation. Compare art fidelity, not garment color.',625,688,15))
m.render(dest,'TE-source-production',1250,710,parts)
parts=[]
for i,w in enumerate([8.5,9.5]):
    x=15+620*i
    p=ROOT/'production'/f'TE-short-{str(w).replace(".","p")}in-front-12x16-v1.png'
    parts.extend([m.text(f'{w} in visible width',x+301,30),m.shirt(p,'Pepper',w,x,50,dest)])
parts.append(m.text('9.5 in selected. Same source, color and anchor; local geometry is approximate.',625,688,15))
m.render(dest,'TE-footprints',1250,710,parts)
parts=[]
for i,color in enumerate(['blue-spruce','berry','true-navy']):
    x=15+400*i
    label=color.replace('-',' ').title()+(' — default' if i==0 else '')
    parts.extend([m.text(label,x+185,30),m.image(ROOT/'merchandise'/f'TE-short-{color}-front-v1.jpg',x,50,370,370,dest)])
parts.append(m.text('Actual Printful mockup exports; physical color and print assessment pending.',600,456,15))
m.render(dest,'TE-provider-colors',1200,480,parts)
