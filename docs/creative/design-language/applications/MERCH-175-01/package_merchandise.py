"""Package observed Printful exports; preserve garment fit/artwork and source bytes.

Input: H-mockups.zip, TE-mockups.zip, B2-mockups.zip downloaded from the
recorded product templates. Pass their directory as argv[1].
Only detail images are cropped; no upscaling, retouching or fabricated texture.
"""
from pathlib import Path
from zipfile import ZipFile
from PIL import Image, ImageDraw, ImageFont
import hashlib, json, sys

ROOT = Path(__file__).resolve().parent
INPUT = Path(sys.argv[1])
OUT = ROOT / 'merchandise'
OUT.mkdir(exist_ok=True)
CONFIG = {
    'H': {'template':112224128, 'file_id':1148394334, 'color':'Ivory',
          'order':['front','flat','worn-men','worn-women'], 'title':"I didn't need it"},
    'TE': {'template':112224268, 'file_id':1148394332, 'color':'Pepper',
           'order':['worn-men','flat','worn-women','front'], 'title':'Do you deliver?'},
    'B2': {'template':112224418, 'file_id':1148394324, 'color':'Ivory',
           'order':['front','worn-men','flat','worn-women'], 'title':'No, really. Five minutes.'}}
POSITIONS = {'front':1,'detail':2,'flat':3,'worn-men':4,'worn-women':5}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest = {'date':'2026-12-17', 'status':'Prepared for Shopify; not uploaded or published; physical sample assessment pending',
            'product':'Comfort Colors 1717', 'technique':'DTG front', 'designs':{}}
production = json.loads((ROOT/'production-manifest.json').read_text())
for key,cfg in CONFIG.items():
    images=[]
    with ZipFile(INPUT/f'{key}-mockups.zip') as archive:
        names=[n for n in archive.namelist() if n.endswith('.jpg')]
        assert len(names)==4
        for name,view in zip(names,cfg['order']):
            p=OUT/f'{key}-{POSITIONS[view]:02d}-{view}.jpg'
            p.write_bytes(archive.read(name))
            assert Image.open(p).size == (2000,2000)
            images.append({'path':str(p.relative_to(ROOT)), 'view':view,
                           'source_filename':name, 'sha256':sha(p), 'pixels':[2000,2000],
                           'alt':f"{cfg['title']} graphic on a {cfg['color']} Comfort Colors 1717 T-shirt, {view.replace('-', ' ')} provider mockup."})
    front=OUT/f'{key}-01-front.jpg';detail=OUT/f'{key}-02-detail.jpg'
    box=(600,350,1400,1150)
    Image.open(front).crop(box).save(detail,quality=95)
    images.append({'path':str(detail.relative_to(ROOT)), 'view':'detail',
                   'source_file':str(front.relative_to(ROOT)), 'crop_box':box,
                   'sha256':sha(detail), 'pixels':[800,800],
                   'alt':f"Close view of the {cfg['title']} design on {cfg['color']}; digital provider mockup, not a physical sample."})
    images.sort(key=lambda v:POSITIONS[v['view']])
    manifest['designs'][key]={'template_url':f"https://www.printful.com/dashboard/product-templates/{cfg['template']}",
        'provider_file_id':cfg['file_id'], 'color':cfg['color'],
        'source_archive_sha256':sha(INPUT/f'{key}-mockups.zip'),
        'production_file':f'production/{key}-front-12x16-300ppi-v1.png',
        'production_sha256':production['designs'][key]['export_facts']['sha256'],
        'images':images, 'observed_sizes':['S','M','L','XL','2XL','3XL','4XL'],
        'availability_scope':'Template accepted these variants in US context; recheck inventory before launch.',
        'physical_status':'Not sampled; digital approval is separate.'}
(ROOT/'Merchandise-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
# Thumbnail contact sheets are review aids, not product-image replacements.
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
board=Image.new('RGB',(1800,670),'#f7f5ee');d=ImageDraw.Draw(board)
for i,key in enumerate(CONFIG):
    im=Image.open(OUT/f'{key}-01-front.jpg');im.thumbnail((600,600))
    board.paste(im,(i*600,45));d.text((i*600+20,12),f"{key} | {CONFIG[key]['color']} | Printful preview",fill='#222222',font=font)
d.text((20,645),'Production derivatives; physical sample assessment pending.',fill='#333333',font=font)
board.save(ROOT/'review/Provider-three-designs.jpg',quality=92)
