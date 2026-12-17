"""Retrieve current captures without pretending keyword matches are quality scores."""
from pathlib import Path
import argparse,json
p=argparse.ArgumentParser();p.add_argument('--query',default='');p.add_argument('--direction');p.add_argument('--limit',type=int,default=12);a=p.parse_args()
r=Path(__file__).resolve().parent;rows=json.loads((r/'Catalog.json').read_text())['records'];ids=None
if a.direction:
 ds=[d for d in json.loads((r/'Directions.json').read_text())['directions'] if d['id']==a.direction]
 if not ds:p.error('Unknown direction')
 d=ds[0];print(d['name']+'\n'+d['job']+'\nReject: '+d['reject']);ids=set(d['anchors']+d['contrasts'])
words=a.query.casefold().split();found=[]
for x in rows:
 if ids is not None and x['id'] not in ids:continue
 hay=' '.join(str(x.get(k,'')) for k in ['composition','treatment','voice','quality','fit','direction']).casefold()
 if all(w in hay for w in words):found.append(x)
for x in found[:a.limit]:print('\n'+x['id']+' — '+x['source']['title']+'\n'+x['source_page']+'\nVoice: '+x['voice']+'\nQuality: '+x['quality']+'\nFit: '+x['fit'])
print(f'\n{len(found)} matches; showing at most {a.limit}. Text retrieval only, not aesthetic ranking.')
