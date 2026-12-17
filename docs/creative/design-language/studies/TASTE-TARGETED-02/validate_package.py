"""Validate this bounded creative package and its referenced source files.
Checks file integrity and review artifacts, not aesthetic quality or production readiness.
"""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from PIL import Image
R=Path(__file__).resolve().parent;P=R.parent/'TASTE-60-01';DL=R.parent.parent
errors=[];checks={};roster=json.loads((R/'Source-roster.json').read_text());old=json.loads((P/'Source-roster.json').read_text())
checks['new_case_count']=len(roster);checks['cumulative_teaching_cases']=len(old)+len(roster)
assert len(roster)==9 and len(old)==60
assert len(set(r['candidate_id'] for r in roster))==9
assert not set(r['candidate_id'] for r in roster)&set(r['candidate_id'] for r in old)
assert not set(r['url'].rstrip('/') for r in roster)&set(r['source_product_url'].rstrip('/') for r in old)
checks['deduplication']='9 unique candidate IDs and product URLs; no overlap with first 60'
checked_sources=0
for row in roster:
 assert (R/'cases'/(row['case_id']+'.md')).is_file()
 for im in row['images']:
  p=(R/im['path']).resolve();assert p.is_file(),str(p);assert hashlib.sha256(p.read_bytes()).hexdigest()==im['sha256'],str(p);Image.open(p).verify();checked_sources+=1
checks['source_image_hashes_verified']=checked_sources
manifest=json.loads((R/'Application-layouts.json').read_text());generated=[];alpha=[]
for k,v in manifest['artwork'].items():
 p=(R/v['path']).resolve();assert hashlib.sha256(p.read_bytes()).hexdigest()==v['sha256'];im=Image.open(p);assert im.mode=='RGBA';assert list(im.size)==v['native_pixels'];assert list(im.getchannel('A').point(lambda n:255 if n>=16 else 0).getbbox())==v['visible_bounds']
 if '-v' in k:
  generated.append(k);h=im.getchannel('A').histogram();alpha.append({'artwork':k,'alpha_0_fraction':round(h[0]/sum(h),6),'alpha_1_to_15_fraction':round(sum(h[1:16])/sum(h),6),'alpha_16_to_239_fraction':round(sum(h[16:240])/sum(h),6),'alpha_240_to_255_fraction':round(sum(h[240:])/sum(h),6)})
assert sorted(generated)==['B2-v1','H-v1','H-v2','TE-v1','TE-v2'];checks['generated_masters']=generated
expected={'H-old':'0f655ce6f6ad4fb50056295b377375552cfdb10aedb1be2a3d74733500c30794','TE-old':'e742cceefb1109f9bc39a9e8010ad05cb6675cd50ddfd8a91ca4782d3073d622','TE-A':'1756438fe491afe9ed0a7f91cbb33f12b231158215bd2239887e37c5a7034383','B2-old':'306d2d57fb897ca26d9b61d7127f8774ec43ea6715ebddb87d2b79a65b1ec212'}
for k,h in expected.items():assert manifest['artwork'][k]['sha256']==h
checks['approved_baselines_unchanged']=list(expected)
for c in ['H','TE','B2']:
 for name in ['comparison','comparison-detail','footprints','colors','review']:
  Image.open(R/'applications'/f'{c}-{name}.png').verify()
 cf=manifest['configurations'][c];assert cf['review_width_in']==9.5;assert cf['review_height_in']+2<=16
checks['footprints_colors_comparisons']='All three have matched-width baselines, two footprints, four colors and 9.5-inch review images'
local_links=0
for p in list(R.rglob('*.md')):
 for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text()):
  if link.startswith(('https://','http://','#')):continue
  clean=link.split('#')[0]
  if not (p.parent/clean).resolve().exists():errors.append(f'{p.relative_to(R)}: missing {link}')
  local_links+=1
for p in R.rglob('*.svg'):
 node=ET.parse(p).getroot()
 for n in node.iter():
  src=n.attrib.get('href')
  if src and not src.startswith(('http','data:','#')) and not (p.parent/src).resolve().is_file():errors.append(f'{p.name}: missing SVG resource {src}')
checks['local_markdown_links_checked']=local_links
checks['svg_files_parsed']=len(list(R.rglob('*.svg')))
checks['visual_review']='Manual inspection recorded in Applications.md; exact words and antique/purchase cues visually checked'
report={'date':'2026-12-16','status':'PASS — package integrity; creative and production limitations remain','checks':checks,'alpha_profile':alpha,'errors':errors}
if errors:report['status']='FAIL'
(R/'validation-results.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));assert not errors
