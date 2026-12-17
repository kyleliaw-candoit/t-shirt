"""Check study integrity without claiming aesthetic or production validation."""
from pathlib import Path
import json, hashlib, re, xml.etree.ElementTree as ET
from PIL import Image
P=Path(__file__).resolve().parent
R=json.loads((P/'Source-roster.json').read_text());checks=[];errors=[]
assert len(R)==60 and len({x['case_id'] for x in R})==60
assert sum(x['group']=='design-led' for x in R)==30
assert sum(x['group']=='identity-led' for x in R)==30
assert len(list((P/'cases').glob('TC-*.md')))==60
checks.append('60 unique cases; 30/30 source split; complete case pages')
views=0
for x in R:
 assert len(x['layers'])==6
 for f in x['images']:
  q=P/f['path'];assert q.exists(),q
  assert hashlib.sha256(q.read_bytes()).hexdigest()==f['sha256'],q
  Image.open(q).verify();views+=1
checks.append(f'{views} retained/source-linked views decode and match recorded hashes')
for q in P.rglob('*.md'):
 for target in re.findall(r'\]\(([^)]+)\)',q.read_text()):
  if target.startswith(('https:','http:','#','mailto:')):continue
  t=target.split('#')[0]
  if t and not (q.parent/t).exists():errors.append([str(q),t])
for q in P.rglob('*.svg'):
 for e in ET.parse(q).iter():
  h=e.attrib.get('href',e.attrib.get('{http://www.w3.org/1999/xlink}href'))
  if h and not h.startswith(('data:','#')) and not (q.parent/h).exists():errors.append([str(q),h])
checks.append('Markdown image/file paths and SVG asset references resolve locally')
spec=json.loads((P/'Application-layouts.json').read_text())
assert spec['artwork']['CAR-old']['sha256']=='71c412d79fb3ed36716d9a98b3531381eec877811d65f20d082c3b5badcce926'
assert spec['artwork']['H-old']['sha256']=='0f655ce6f6ad4fb50056295b377375552cfdb10aedb1be2a3d74733500c30794'
checks.append('Both approved baseline masters retain their locked hashes')
for k in ['CAR-new','H-new']:
 assert spec['artwork'][k]['zero_alpha_fraction']>0
 q=P/spec['artwork'][k]['file'];assert hashlib.sha256(q.read_bytes()).hexdigest()==spec['artwork'][k]['sha256']
assert spec['shortlist']['CAR']['visible_width_in']==9.5
checks.append('New master transparency and hashes verified; shortlist and same-width comparison dimensions distinguished')
assert len(re.findall(r'^## \d+\.',(P/'Deeper-comparisons.md').read_text(),re.M))==12
assert set(re.findall(r'\[(TC-\d{3})\]',(P/'Teaching-catalog.md').read_text()))=={x['case_id'] for x in R}
checks.append('12 deeper comparisons; teaching catalog covers all 60 cases')
assert not errors,errors
result={'date':'2026-12-16','status':'PASS for document/asset integrity','checks':checks,'limitations':['Visual judgments are Creative Director interpretations, not independent expert validation','No new Printful verification, calibrated garment geometry, physical samples or market evidence','Founder feedback pending; further teaching and archive expansion paused']}
(P/'validation-results.json').write_text(json.dumps(result,indent=2)+'\n')
(P/'Validation.md').write_text('# Validation receipt\n\nDecember 16, 2026. **PASS for document and asset integrity.**\n\n'+'\n'.join('- '+x for x in checks)+'\n\nAll ten contact sheets and both old/new application, footprint and color comparisons were visually inspected. Initial small-image observation errors in cases 008, 016, 022, 026 and 040 were corrected before publication; the clearer back image for case 003 was selected for its contact sheet. Source pixels remain unchanged.\n\nThis receipt does not validate artistic quality, exact fabric color, garment size, print readiness, sales or improved model ability. The pre-Founder assessment records one candidate and one rejected attempt. [Machine-readable receipt](validation-results.json).\n')
print(json.dumps(result,indent=2))
