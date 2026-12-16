"""Present existing references beside H/S. No generated or retouched artwork.

Pillow reads bounds and dimensions only. SVG places unchanged source files,
including a rectangular view onto the original First Cathedral shirt photo.
"""
from pathlib import Path
import hashlib, html, itertools, json, os, subprocess
from PIL import Image

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'assets'
REFERENCE_H = ROOT.parent / 'NEXT-03-2026-10-21/cue-revisions-04/assets/TE-ornate-v4.png'
REFERENCE_S = ROOT.parent.parent / 'sourcing/bestsellers-24-02/images/DLS-B02-022.jpg'
H = OUT / 'H-spacing-v2.png'
S = OUT / 'S-initial.png'
CLIPS = itertools.count()

def text(s,x,y,size=30):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="#202826">{html.escape(s)}</text>'

def placed(path,box,x,y,w,h):
    with Image.open(path) as im: iw,ih=im.size
    a,b,c,d=box
    scale=min(w/(c-a),h/(d-b))
    dw,dh=(c-a)*scale,(d-b)*scale
    xp,yp=x+(w-dw)/2,y+(h-dh)/2
    href=html.escape(os.path.relpath(path,OUT))
    clip='crop'+str(next(CLIPS))
    return f'<defs><clipPath id="{clip}"><rect x="{xp}" y="{yp}" width="{dw}" height="{dh}"/></clipPath></defs><g clip-path="url(#{clip})"><image x="{xp-a*scale}" y="{yp-b*scale}" width="{iw*scale}" height="{ih*scale}" href="{href}"/></g>'

def bounds(path):
    with Image.open(path) as im:
        return im.getchannel('A').point(lambda a:255 if a>=16 else 0).getbbox()

def render(name,labels,bgs,paths,boxes,notes):
    parts=[text(labels[0],390,49),text(labels[1],1170,49)]
    for i in range(2):
        x=22+i*780
        parts.append(f'<rect x="{x}" y="78" width="736" height="870" rx="12" fill="{bgs[i]}"/>')
        parts.append(placed(paths[i],boxes[i],x+32,104,672,814))
        parts.append(text(notes[i],x+368,984,21))
    parts.append(text('Enlarged for visual comparison; source artwork and colors unchanged.',780,1024,21))
    svg='<svg xmlns="http://www.w3.org/2000/svg" width="1560" height="1050" viewBox="0 0 1560 1050"><rect width="100%" height="100%" fill="#f7f6f1"/>'+''.join(parts)+'</svg>'
    p=OUT/(name+'.svg');p.write_text(svg)
    subprocess.run(['inkscape',str(p),'--export-filename='+str(p.with_suffix('.png'))],check=True,capture_output=True)

def main():
    records={}
    for name,path in [('reference-H',REFERENCE_H),('reference-S',REFERENCE_S),('H',H),('S',S)]:
        records[name]={'path':os.path.relpath(path,ROOT),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
    render('H-reference-comparison',['Reference for H: T-E B','Application: H'],['#565551','#fff4d9'],[REFERENCE_H,H],[bounds(REFERENCE_H),bounds(H)],['Approved source artwork on a dark backdrop','Current H draft on Ivory backdrop'])
    crop=(380,245,795,765)
    render('S-reference-comparison',['Reference for S: First Cathedral','Application: S'],['#eeeeeb','#72796a'],[REFERENCE_S,S],[crop,bounds(S)],['Detail from the original shirt photograph','Current S draft on Moss backdrop'])
    manifest={'date':'2026-12-16','purpose':'Side-by-side source/application review requested by Founder','inputs':records,'first_cathedral_photo_view_box':list(crop),'presentation':'Aspect ratios preserved; images enlarged to fit panels, not shown at equal physical print size. Reference photo retains cloth and photographic rendering. H reference and generated drafts use flat presentation backdrops. No artwork recoloring, retouching or generation. No evaluation judgments added.'}
    manifest['outputs']={name:{'path':'assets/'+name,'sha256':hashlib.sha256((OUT/name).read_bytes()).hexdigest()} for name in ['H-reference-comparison.png','S-reference-comparison.png']}
    (ROOT/'reference-comparison-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({'boards':['H-reference-comparison.png','S-reference-comparison.png'],'inputs_sha256':records}))

if __name__=='__main__':
    main()
