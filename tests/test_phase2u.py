"""Audit the new printed numbers, including distinct scans sharing a number."""
import csv,hashlib,json,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def rows(name):
    with (ROOT/'docs/fase2u'/name).open(encoding='utf-8') as f:
        return list(csv.reader(f))[1:]
def read(path):
    return json.loads(path.read_bytes())
class Phase2U(unittest.TestCase):
    def test_inventory(self):
        manifest=rows('kaarten.csv')
        sources={(cid,key):(name,url,sha) for cid,key,name,source,url,sha in manifest}
        self.assertEqual(len(sources),len(manifest))
        self.assertEqual(len(sources),2550)
        byset=Counter()
        for lang,want in [('ja',595),('zh-cn',1911)]:
            root=ROOT/'data'/lang/'catalogue'
            index=read(root/'index.json')
            cards=[c for f in index['files'] if f.startswith('phase2u-') for c in read(root/f)]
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
        self.assertEqual(dict(byset),{r[0]:int(r[3]) for r in rows('sets.csv')})
    def test_sources(self):
        self.assertEqual(len(rows('vergelijking.csv')),428)
        self.assertEqual(len(set((r[0],r[1]) for r in rows('promos.csv'))),104)
        self.assertEqual(sum(r[-1].startswith('toegevoegd') for r in rows('vergelijking.csv')),72)
        for sid,_,digest in rows('logos.csv'):
            file=ROOT/'assets/sets-2u'/(sid[3:]+'.webp')
            self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(),digest)
    def test_release(self):
        p=json.loads(read(ROOT/'data/shop-sync.json')['content'])
        coverage={r['id']:r for r in p['coverage']}
        for sid,_,_,n,*_ in rows('sets.csv'):
            self.assertGreaterEqual(coverage[sid]['total'],int(n))
            if sid.startswith('ja:'):
                self.assertTrue(coverage[sid]['seriesLogo'] and coverage[sid]['logo'])
