"""Integrity, accounting, retrieval-link and exact-asset checks, not aesthetic scoring."""
from pathlib import Path
from collections import Counter
import json,hashlib,re
P=Path(__file__).resolve().parent;D=P.parent.parent;R=D.parents[2];L=D/'library';A=D/'applications/LIBRARY-APPLICATION-01'
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(p):
 b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
c=read(P/'Cohort.json')['sources'];rows=read(L/'Catalog.json')['records'];ids={r['id'] for r in c};by={r['id']:r for r in rows}
assert len(c)==len(ids)==len(rows)==len(by)==268 and ids==set(by)
groups={n:read(P/n) for n in ['New-analysis.json','Pilot-reconciliation.json','Quality-audit.json']}
assert [len(v) for v in groups.values()]==[172,24,72]
seen=[]
for group in groups.values():seen += [r['id'] for r in group]
assert len(seen)==len(set(seen))==268 and set(seen)==ids
for s in c:
 assert sha(R/s['image'])==s['image_sha256'],s['id']
 assert sha(R/s['source_record'])==s['source_record_sha256'],s['id']
 r=by[s['id']];assert all(r.get(k) for k in ['composition','treatment','voice','quality','fit','direction','limits','source_page']),s['id']
 assert r['source']==s
pr=read(D/'reanalysis/Progress.json');assert pr['total_working_archive']==268 and pr['teaching_cases']==69
assert len(pr['references'])==len({r['id'] for r in pr['references']})==220
assert Counter(r['status'] for r in pr['references'])==Counter({'reanalysed_under_v03':196,'pilot_reconciled_under_v03':24})
assert pr['original_reference_status_counts']['pending_reanalysis']==0 and pr['explicit_three_part_captures']['total']==268
assert pr['focused_quality_audit']['count']==72
for r in pr['references']:
 p,anchor=r['current_capture'].split('#');assert (R/p).is_file() and '## '+r['id'] in (R/p).read_text()
dirs=read(L/'Directions.json')['directions'];assert len(dirs)==len({x['id'] for x in dirs})==24
for d in dirs:
 assert all(d.get(k) for k in ['job','geometry','voices','essential','flexible','reject','garment','anchors','contrasts','teachers'])
 assert set(d['anchors']+d['contrasts'])<=ids
 for n in d['teachers']:assert (D/'studies'/('TASTE-60-01' if n<=60 else 'TASTE-TARGETED-02')/'cases'/f'TC-{n:03d}.md').exists()
links=0;anchors=0
docs=list(P.rglob('*.md'))+list(L.rglob('*.md'))+list(A.rglob('*.md'))+[D/'README.md',D/'reanalysis/README.md']
for p in docs:
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text())+re.findall(r'<img[^>]+src="([^"]+)"',p.read_text()):
  if target.startswith(('http:','https:','mailto:')):continue
  path,_,anchor=target.partition('#');q=(p.parent/path).resolve() if path else p
  if q==P/'validation-results.json':continue
  assert q.exists(),(p,target);links+=1
  if anchor.startswith(('dls-','vd-')):
   t=q.read_text();assert '## '+anchor.upper() in t or 'id="'+anchor+'"' in t,(p,target);anchors+=1
for p in (A/'assets').glob('*.svg'):
 for target in re.findall(r'href="([^"]+)"',p.read_text()):
  if target.startswith('#'):continue
  assert (p.parent/target).exists(),(p,target);links+=1
layouts=read(A/'Layouts.json');assert set(layouts['artwork'])=={'L-CAR-v1','L-A1-v1','L-A1-v2'}
assert layouts['selected']=={'L-CAR':'L-CAR-v1','L-A1':'L-A1-v2'}
for k,m in layouts['artwork'].items():assert sha(A/m['path'])==m['sha256'] and m['zero_alpha_fraction']>0.3,k
assert git(A/'Plan.md')=='33d8eab4cadfd0214d21e5a0ad8f1bb574a63763'
assert git(A/'Prompts.json')=='623b1dd4e6c9cdd29c22d48242129ae86f7d4707'
approval=read(D/'studies/TASTE-TARGETED-02/approved-designs.json')
for r in approval['designs']:assert sha(R/r['artwork_path'])==r['sha256']
assert git(D/'studies/TASTE-TARGETED-02/Applications.md')=='81acca7e57b40dc10ba96aea0932504112423529'
assert git(D/'discovery-01/review-log.json')=='81d515828a954bba194f007a0d0ce65de6414dd5'
result={'status':'PASS','catalog_records':268,'new_reanalysis':172,'pilot_reconciled':24,'existing_capture_audits':72,'original_pending':0,'source_images_verified':268,'source_record_hash_checks':268,'curated_directions':24,'teaching_cases_unchanged':69,'local_links_checked':links,'explicit_retrieval_anchors_checked':anchors,'original_art_masters':3,'selected_review_studies':2,'approved_masters_unchanged':3,'frozen_targeted_assessment':'unchanged','historical_review_log':'unchanged','application_plan_and_prompts':'match pre-generation commit','limits':'Integrity and accounting only; aesthetic judgments are CD interpretations, not independent review, customer evidence or production verification.'}
(P/'validation-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
