"""Audit the new printed numbers, including distinct scans sharing a number."""
import csv,hashlib,json,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def rows(name):
    with (ROOT/'docs/fase2v'/name).open(encoding='utf-8') as f:
        return list(csv.reader(f))[1:]
def read(path):
    return json.loads(path.read_bytes())
class Phase2V(unittest.TestCase):
    def test_inventory(self):
        manifest=rows('kaarten.csv')
        sources={(cid,key):(name,url,sha) for cid,key,name,en,source,url,sha in manifest}
        self.assertEqual(len(sources),len(manifest))
        self.assertEqual(len(sources),5165)
        byset=Counter()
        for lang,want in [('ja',2620),('zh-cn',2492)]:
            root=ROOT/'data'/lang/'catalogue'
            index=read(root/'index.json')
            cards=[c for f in index['files'] if f.startswith('phase2v-') for c in read(root/f)]
            self.assertEqual(len({c['id'] for c in cards}),want)
            for c in cards:
                byset[c['setId']]+=1
                self.assertEqual(c['id'],c['setId']+'-'+c['number'])
                self.assertEqual(not c['number'].isdigit(),bool(c['details'].get('unnumbered')))
                seen=set()
                for key,v in c['variants'].items():
                    name,url,sha=sources.pop((c['id'],key))
                    self.assertEqual((c['name'],v[2] if len(v)>2 else c['image']),(name,url))
                    self.assertNotIn(sha,seen)
                    self.assertRegex(sha,'^[a-f0-9]{64}$')
                    seen.add(sha)
        self.assertFalse(sources)
        self.assertEqual(dict(byset),{r[0]:int(r[4]) for r in rows('sets.csv')})
    def test_scopes(self):
        comparison=rows('vergelijking.csv')
        self.assertEqual(len(comparison),355)
        self.assertEqual(len({r[0] for r in comparison}),355)
        self.assertEqual(len(rows('sets.csv')),133)
        self.assertEqual(len(rows('jumbo.csv')),218)
        self.assertEqual(len(rows('jumbo-bron.csv')),434)
        self.assertEqual(sum(bool(r[4]) for r in rows('producten.csv')),2939)
