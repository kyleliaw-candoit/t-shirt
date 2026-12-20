"""Retrieve captures without pretending keyword matches are quality scores."""
from pathlib import Path
import argparse
import json

p = argparse.ArgumentParser()
p.add_argument('--query', default='')
p.add_argument('--direction')
p.add_argument('--limit', type=int, default=12)
p.add_argument('--include-supplements', action='store_true',
               help='Include separately labeled, provisional teaching studies.')
a = p.parse_args()
r = Path(__file__).resolve().parent
rows = json.loads((r / 'Catalog.json').read_text())['records']
supplements = []
if a.direction or a.include_supplements:
    for study in json.loads((r / 'Supplemental-studies.json').read_text())['studies']:
        supplements.extend(json.loads((r / study['path']).read_text())['records'])

ids = None
if a.direction:
    ds = [d for d in json.loads((r / 'Directions.json').read_text())['directions']
          if d['id'] == a.direction]
    if not ds:
        p.error('Unknown direction')
    d = ds[0]
    print(d['name'] + '\n' + d['job'] + '\nReject: ' + d['reject'])
    ids = set(d['anchors'] + d['contrasts'])
    related = [x for x in supplements if a.direction in x['directions']]
    for x in related:
        print('\nRelated provisional study: ' + x['id'] + ' — ' + x['source']['title']
              + '\n' + x['source_page'] + '\n' + x['status'])
    if a.include_supplements:
        ids.update(x['id'] for x in related)

tagged_rows = [('archive', x) for x in rows]
if a.include_supplements:
    tagged_rows += [('supplement', x) for x in supplements]
words = a.query.casefold().split()
found = []
for pool, x in tagged_rows:
    if ids is not None and x['id'] not in ids:
        continue
    hay = ' '.join(str(x.get(k, '')) for k in
                   ['composition', 'treatment', 'voice', 'quality', 'fit', 'direction']).casefold()
    if all(w in hay for w in words):
        found.append((pool, x))
for pool, x in found[:a.limit]:
    print('\n' + x['id'] + (' [provisional supplement]' if pool == 'supplement' else '')
          + ' — ' + x['source']['title'] + '\n' + x['source_page']
          + '\nVoice: ' + x['voice'] + '\nQuality: ' + x['quality'] + '\nFit: ' + x['fit'])
archive_count = sum(pool == 'archive' for pool, _ in found)
print(f'\n{archive_count} archive matches; {len(found) - archive_count} supplemental matches; '
      f'showing at most {a.limit}. Text retrieval only, not aesthetic ranking.')
