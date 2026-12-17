"""Consolidate retained image analyses. No source art or historical judgment editing."""
from pathlib import Path
import json,os,re,hashlib,collections
L=Path(__file__).resolve().parent; D=L.parent; R=D.parents[2]
O=D/'reanalysis/ARCHIVE-COMPLETE-02'; L=D/'library'; (L/'sources').mkdir(parents=True,exist_ok=True)
def read(p):return json.loads(p.read_text())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def mapped(name):return {r['id']:r for r in read(O/name)}
sources=read(O/'Cohort.json')['sources']; new=mapped('New-analysis.json'); pilot=mapped('Pilot-reconciliation.json'); audit=mapped('Quality-audit.json')
early={r['id']:r['new_analysis'] for r in read(D/'pilot-02-voice/analysis.json')}
first={r['id']:r for r in read(D/'reanalysis/ARCHIVE-24-01/Analysis.json')['records']}
cs={r['id']:r for r in read(D/'sourcing/case-shop-24/captures.json')}; b02={r['id']:r for r in read(D/'sourcing/bestsellers-24-02/captures.json')}
assert len(new)==172 and len(pilot)==24 and len(audit)==72
assert set(new).isdisjoint(pilot) and set(new).isdisjoint(audit) and set(pilot).isdisjoint(audit)
assert set(new)|set(pilot)|set(audit)=={s['id'] for s in sources}
rows=[]
for s in sources:
 k=s['id']; r={'id':k,'source':s,'inspection':'Retained source image re-inspected; original asset hash verified. No live sales recheck.'}
 if k in new:r.update(new[k]);r['work']='new_v03_reanalysis';r['capture_origin']='reanalysis/ARCHIVE-COMPLETE-02/New-analysis.json'
 elif k in pilot:
  p=early[k];a=pilot[k];r.update({f:p[f] for f in ['composition','treatment','voice','direction']});r['semantic']=p['semantic'];r['limits']=p['limit'];r.update(a)
  r['work']='pilot_reconciled';r['capture_origin']='pilot-02-voice/analysis.json'
 elif k in first:
  r.update({f:v for f,v in first[k].items() if f not in ['source','id']});r.update(audit[k]);r['work']='existing_v03_audited';r['capture_origin']='reanalysis/ARCHIVE-24-01/Analysis.json'
 elif k in cs:
  p=cs[k];r.update(p);r['direction']=p['relationship']+' '+p['controls'];r['fit']=audit[k]['fit'];r['neighbor']=p['comparison'];r.update(audit[k]);r['work']='existing_v03_audited';r['capture_origin']='sourcing/case-shop-24/captures.json'
 else:
  p=b02[k];r.update(p);r['direction']=p['essential']+' Flexible: '+p['flexible']+' Failure: '+p['boundary'];r['fit']=p['application_fit_hypothesis']+' Mismatch: '+p['mismatch_condition'];r['neighbor']=p['comparison'];r.update(audit[k]);r['work']='existing_v03_audited';r['capture_origin']='sourcing/bestsellers-24-02/captures.json'
 for f in ['composition','treatment','voice','direction']:
  if f+'_update' in r:r[f]=r[f+'_update']
 r['route']=k.split('-')[1];r['source_page']='sources/'+r['route']+'.md#'+k.lower()
 r.setdefault('limits','Interpretation from the retained source view. Exact font, inks, physical dimensions, creator intent and causal sales effect unverified. Fine details cannot exceed source resolution.')
 r['selection_status']='Conditional; consult quality and fit judgments. Archive admission does not endorse whole-shirt quality.'
 rows.append(r)
assert all(r.get(f) for r in rows for f in ['composition','treatment','voice','quality','fit','direction'])
write(O/'New-analysis.json',list(new.values()));write(O/'Pilot-reconciliation.json',list(pilot.values()));write(O/'Quality-audit.json',list(audit.values()))
write(L/'Catalog.json',{'version':'2026-12-16','methodology':'Creative Director v0.8; visual capture working v0.3','base_commit':'63cd0646e54b4c449d412ee67d3e669d8927643d','scope':'268 existing references; no new source admissions; 69 teaching cases separate','records':rows})
def rel(target,doc):return os.path.relpath(target,doc.parent)
def linked(text,doc):
 def sub(m):
  id=m.group();route=id.split('-')[1]
  return '['+id+']('+rel(L/'sources'/(route+'.md'),doc)+'#'+id.lower()+')'
 return re.sub(r'DLS-(?:BEE|ETSY|HISTOREE|LIG|RB|SLOTH|SNORG|ZZ|CS|B02)-\d{3}',sub,str(text))
for route in sorted({r['route'] for r in rows}):
 doc=L/'sources'/(route+'.md');group=[r for r in rows if r['route']==route]
 lines=[f'# {route} — current image-backed captures',f'{len(group)} retained references. [Library](../README.md) · [All records](../Index.md). These are current interpretations; original captures remain frozen.\n']
 for r in group:
  s=r['source'];lines += ['## '+r['id'],'',s['title'],'',f'![{r["id"]} retained source]({rel(R/s["image"],doc)})','',f'[Historical source record]({rel(R/s["source_record"],doc)}) · [Original listing]({s["url"]}) · [Prior capture]({rel(D/r["capture_origin"],doc)})','',f'Image SHA-256: `{s["image_sha256"]}`. Work: `{r["work"]}`.','']
  for f,label in [('composition','Composition'),('treatment','Treatment / garment'),('voice','Visual voice'),('semantic','Semantic contribution'),('quality','Quality judgment'),('fit','Concept and recipe fit'),('direction','Essential / adaptation / failure'),('flexible','Flexible'),('failure','Failure boundary'),('neighbor','Decision-changing comparison'),('retrieval','Retrieval'),('reconciliation','Pilot reconciliation'),('audit','Quality audit'),('limits','Limits')]:
   if r.get(f):lines += [f'**{label}.** '+linked(r[f],doc),'']
  if r.get('neighbors'):lines += ['**Neighbors.** '+linked(' '.join(n['id']+': '+n['lesson'] for n in r['neighbors']),doc),'']
 doc.write_text('\n'.join(lines))
idx=['# All 268 references','', 'Every row links to the retained image and current interpretation. Use [Directions](Directions.md) for a shortlist, then read the source quality, fit and failure boundary. No row is automatically an approved design or a quality benchmark.','', '| ID | Title | Current voice | Work |','|---|---|---|---|']
for r in rows:idx.append(f'| [{r["id"]}]({r["source_page"]}) | {r["source"]["title"].replace("|","/")} | {r["voice"].split(".")[0].replace("|","/")} | {r["work"]} |')
(L/'Index.md').write_text('\n'.join(idx)+'\n')
progress=read(D/'reanalysis/Progress.json');progress['original_reference_status_counts']={'reanalysed_under_v03':196,'pilot_reconciled_under_v03':24,'pending_reanalysis':0};progress['explicit_three_part_captures']={'total':268,'current_original_archive':220,'later_expansions_under_v03':48,'pilot_reconciled_in_original':24};progress['focused_quality_audit']={'count':72,'status':'complete','scope':'first upgraded 24 plus later expansions 48'};progress['phase']='All 268 current captures consolidated; library application review pending; no new broad sourcing.'
progress['batches']=[b for b in progress['batches'] if b['id']!='ARCHIVE-COMPLETE-02']+[{'id':'ARCHIVE-COMPLETE-02','new_reanalysis':172,'pilot_reconciliation':24,'existing_capture_audit':72,'status':'complete','plan_commit':'b5e611d3b809808a95a298c6dfd9847d8c9c0c2f','path':'docs/creative/design-language/reanalysis/ARCHIVE-COMPLETE-02/README.md'}]
for r in progress['references']:
 k=r['id'];r['status']='pilot_reconciled_under_v03' if k in pilot else 'reanalysed_under_v03';r['current_capture']='docs/creative/design-language/library/sources/'+k.split('-')[1]+'.md#'+k.lower()
write(D/'reanalysis/Progress.json',progress)
print(json.dumps({'catalog':len(rows),'new':len(new),'pilot':len(pilot),'audit':len(audit),'routes':dict(collections.Counter(r['route'] for r in rows))}))
