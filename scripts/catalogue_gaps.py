"""Reproduce the 2F coverage checks from the published catalogues, without network access."""
from collections import defaultdict
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[1]
LANGS = ('ja', 'ko', 'zh-tw', 'zh-cn')

def audit(index):
    positions = defaultdict(set)
    unseen = []
    for c in index['cards']:
        n = str(c['number'])
        if n.isdecimal() and not c['details'].get('unnumbered'):
            positions[c['setId']].add(int(n))
        if not c.get('image'):
            unseen.append(c['id'])
    pending, exceptions = {}, {}
    for s in index['sets']:
        sid, total = s['id'], s['printedTotal']
        if type(total) is not int or s['seriesId']=='CBB':
            continue
        missing = sorted(set(range(1, total+1)) - positions[sid])
        if sid=='zh-tw:SCC' and 131 in missing:
            exceptions[sid] = '131/172 niet uitgegeven (https://bulbapedia.bulbagarden.net/wiki/SCC)'
            missing.remove(131)
        if sid=='ja:neo4' and missing==[24] and 229 in positions[sid] and len(positions[sid])==113:
            exceptions[sid] = '113 kaarten. Nummer 024 is een zoekalias voor 229 (わるいヘルガー).'
            continue
        if missing:
            pending[sid]=missing
    return dict(missingNumbers=pending, specialNumbering=exceptions, withoutImage=len(unseen))

def export():
    root = ROOT/'docs/fase2fc'
    root.mkdir(exist_ok=True)
    records, images, special = [], [], []
    for lang in LANGS:
        folder=ROOT/'data'/lang/'catalogue'
        index=json.loads((folder/'index.json').read_bytes())
        index['cards']=[c for f in index['files'] for c in json.loads((folder/f).read_bytes())]
        report=audit(index)
        records.extend((k,' '.join(f'{n:03}' for n in v)) for k,v in report['missingNumbers'].items())
        special.extend(report['specialNumbering'].items())
        images.extend((c['id'],c['name']) for c in index['cards'] if not c.get('image'))
    for file,title,rows in [('nummers','nummers',records),('uitzonderingen','toelichting',special),('beelden','naam',images)]:
        with (root/(file+'.csv')).open('w',encoding='utf8',newline='') as f:
            writer=csv.writer(f,lineterminator='\n')
            writer.writerow(('ID',title))
            writer.writerows(sorted(rows))

if __name__=='__main__':
    export()
