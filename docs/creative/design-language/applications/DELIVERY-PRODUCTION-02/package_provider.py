"""Preserve Printful export bytes and map each color/view to the exact print file.

Usage: python package_provider.py /path/to/TE-short-provider-mockups-v1.zip
The source archive was downloaded through Printful's template UI; no images
are recolored, cropped, generated or retouched by this script.
"""
from pathlib import Path
from PIL import Image
import hashlib, io, json, sys, zipfile

ROOT = Path(__file__).resolve().parent
SOURCE_PREFIX = 'unisex-garment-dyed-heavyweight-t-shirt-'
# Mapping established by visually inspecting all twelve exported images.
VIEWS = {
    'Blue Spruce': {'flat':'6b2749e11998f','women':'6b2749e119db9','front':'6b2749e11a247','detail':'6b2749e11a697'},
    'Berry': {'flat':'6b2749e119849','women':'6b2749e119d6b','front':'6b2749e11a1a9','detail':'6b2749e11a642'},
    'True Navy': {'flat':'6b2749e1199cb','women':'6b2749e119def','front':'6b2749e11a283','detail':'6b2749e11a6c5'},
}
HEX = {'Blue Spruce':'#4c6151','Berry':'#8e5a7b','True Navy':'#1e2c4a'}
PRINT = 'production/TE-short-9p5in-front-12x16-v1.png'
PRINT_SHA = 'fc851a15efe094264dc86d9886486d71ca1564099eacb24a9520a43f77e7fb00'
ORDER = [('Blue Spruce','front'),('Blue Spruce','women'),('Blue Spruce','detail'),('Berry','front'),('True Navy','front'),('Blue Spruce','flat'),('Berry','women'),('True Navy','women'),('Berry','detail'),('True Navy','detail'),('Berry','flat'),('True Navy','flat')]
assert hashlib.sha256((ROOT/PRINT).read_bytes()).hexdigest() == PRINT_SHA
archive = Path(sys.argv[1])
out = ROOT/'merchandise'; out.mkdir(exist_ok=True)
items=[]
with zipfile.ZipFile(archive) as z:
    assert len(z.namelist()) == 12
    for position,(color,view) in enumerate(ORDER,1):
        slug=color.lower().replace(' ','-')
        source=f'{SOURCE_PREFIX}{slug}-front-{VIEWS[color][view]}.jpg'
        raw=z.read(source)
        file=f'merchandise/TE-short-{slug}-{view}-v1.jpg'
        (ROOT/file).write_bytes(raw)
        im=Image.open(io.BytesIO(raw));im.load()
        desc={'front':'Front product view','women':'Provider female-model front view','flat':'Flat front view','detail':'Print detail'}[view]
        items.append({'file':file,'source_filename':source,'sha256':hashlib.sha256(raw).hexdigest(),'pixels':list(im.size),'color':color,'view':view,'suggested_gallery_position':position,'is_default':position==1,'source':'Unchanged Printful template mockup export','print_file':PRINT,'print_sha256':PRINT_SHA,'template_id':112357994,'alt_text':f'{desc} of a {color} Comfort Colors 1717 shirt with cream Do you deliver? lettering, a salmon antique sofa and PAID tag.'})
manifest={'date':'2026-12-19','timezone':'America/Chicago','concept_id':'DELIVERY-AFTER-PAYING','assortment_design_id':'R012-TASTE02-TE','execution':'COPY-IMAGE-01 T1-v2 / TE-short-production-v1','status':'Digital image package prepared; no Shopify product published','default_color':'Blue Spruce','offered_colors':[{'name':c,'observed_provider_swatch_hex':HEX[c]} for c in VIEWS],'garment':'Comfort Colors 1717','technique':'DTG','placement':'front','provider_template_id':112357994,'provider_template_url':'https://www.printful.com/dashboard/product-templates/112357994','provider_file_id':1151137596,'print_file':PRINT,'print_sha256':PRINT_SHA,'source_archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'shopify_product_id':None,'shopify_variant_ids':[],'images':items,'limits':['Provider mockups are simulations, not sample photographs.','Color, ink hand, wash result and actual size-specific drape are not physically verified.','Blue Spruce is the intended storefront hero even if Printful displays another variant first.','Stock and fulfillment must be rechecked at commerce handoff.']}
(ROOT/'Merchandise-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'images':len(items),'default':manifest['default_color'],'archive_sha256':manifest['source_archive_sha256']},indent=2))
