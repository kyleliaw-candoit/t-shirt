"""Validate retained evidence identity, archive accounting and new document links.
Run from any directory in a repository checkout; no network calls required.
"""
from pathlib import Path
from collections import Counter
import json, hashlib, re

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
def read(path):return json.loads(path.read_text())
def sha256(path):return hashlib.sha256(path.read_bytes()).hexdigest()
cohort=read(HERE/'Cohort.json')
analysis=read(HERE/'Analysis.json')['records']
# Historical batch accounting is frozen; the cumulative ledger advances separately.
progress=read(HERE/'Progress-at-completion.json')
original=read(ROOT/'docs/creative/design-language/discovery-01/review-log.json')
pilot=read(ROOT/'docs/creative/design-language/pilot-02-voice/cohort.json')['sources']
ids=[r['id'] for r in cohort['sources']]
assert len(ids)==len(set(ids))==24
assert set(ids)=={r['id'] for r in analysis}
assert set(ids)<={r['id'] for r in original}
assert not set(ids)&{r['id'] for r in pilot}
assert Counter(i.split('-')[1] for i in ids)==Counter({k:3 for k in ['BEE','ETSY','HISTOREE','LIG','RB','SLOTH','SNORG','ZZ']})
assert len({r['image_sha256'] for r in cohort['sources']})==24
original_by_id={x['id']:x for x in original}
for r in cohort['sources']:
    assert sha256(ROOT/r['image'])==r['image_sha256']==original_by_id[r['id']]['sha256'],r['id']
    assert sha256(ROOT/r['source_record'])==r['source_record_sha256'],r['id']
    assert original_by_id[r['id']]['image']==r['image']
    assert original_by_id[r['id']]['core_families']==r['historical_core']
    assert original_by_id[r['id']]['boundary_families']==r['historical_boundary']
required=['composition','treatment','voice','quality_disposition','quality','fit','direction','flexible','failure','neighbors','retrieval','tags','limits']
assert len(list((HERE/'records').glob('*.md')))==24
for r in analysis:
    assert all(r.get(k) for k in required),r['id']
    card=(HERE/'records'/f"{r['id']}.md").read_text()
    for k in ['composition','treatment','voice','quality','direction','failure','retrieval']:assert r[k] in card,(r['id'],k)
    for n in r['neighbors']:assert n['id'] in ids and n['id']!=r['id']
assert len(progress['references'])==len({r['id'] for r in progress['references']})==220
assert {r['id'] for r in progress['references']}==set(original_by_id)
assert Counter(r['status'] for r in progress['references'])==Counter(progress['original_reference_status_counts'])
assert progress['original_reference_status_counts']=={'reanalysed_under_v03':24,'earlier_pilot_needs_v03_reconciliation':24,'pending_reanalysis':172}
assert progress['total_working_archive']==progress['original_archive']+progress['later_expansions']==268
captures=progress['explicit_three_part_captures']
assert captures['total']==captures['earlier_pilot']+captures['later_expansions_under_v03']+captures['current_upgrade_under_v03']==96
assert progress['teaching_cases']==69
for r in progress['references']:
    if r['current_capture']:assert (ROOT/r['current_capture']).is_file(),r['id']
links=0
for p in list(HERE.rglob('*.md'))+[HERE.parent/'README.md']:
    content=p.read_text()
    targets=re.findall(r'\]\(([^)]+)\)',content)+re.findall(r'<img[^>]+src="([^"]+)"',content)
    for target in targets:
        if target.startswith(('http:','https:','#','mailto:')):continue
        target=target.split('#',1)[0]
        resolved=(p.parent/target).resolve()
        if resolved != HERE/'validation-results.json':
            assert resolved.exists(),(str(p),target)
        links+=1
approval=read(ROOT/'docs/creative/design-language/studies/TASTE-TARGETED-02/approved-designs.json')
for r in approval['designs']:assert sha256(ROOT/r['artwork_path'])==r['sha256'],r['id']
frozen=ROOT/'docs/creative/design-language/studies/TASTE-TARGETED-02/Applications.md'
data=frozen.read_bytes()
assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()=='81acca7e57b40dc10ba96aea0932504112423529'
result={'status':'PASS','source_ids':24,'routes':8,'retained_image_hashes_verified':24,'retained_source_record_hashes_verified':24,'unique_image_hashes':24,'pilot_overlap':0,'complete_captures':24,'original_ledger_references':220,'pending_original_reanalysis':172,'early_pilot_reconciliation_pending':24,'working_archive':268,'explicit_captures_including_early_pilot':96,'teaching_cases':69,'local_links_checked':links,'approved_masters_unchanged':3,'frozen_targeted_assessment':'unchanged','scope_limits':'Integrity/accounting/link validation; not independent aesthetic review, print validation or customer evidence.'}
(HERE/'validation-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
