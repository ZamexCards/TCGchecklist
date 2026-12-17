"""Cross-check sourced card images, codes, oversized printings and set artwork."""
from pathlib import Path
import csv,hashlib,json,unittest
ROOT=Path(__file__).resolve().parents[1]
def rows(name):
    with (ROOT/'docs/fase2w'/name).open(encoding='utf-8') as f:
        return list(csv.reader(f))[1:]
def read(name):return json.loads((ROOT/name).read_bytes())
class Phase2W(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        packet=json.loads(read('data/shop-sync.json')['content'])
        cls.cards={c['id']:c for c in packet['cards']}
        cls.sets={s['id']:s for s in packet['sets']}
    def test_scans(self):
        manifest=rows('kaarten.csv')
        self.assertEqual(len({r[0]for r in manifest if r[0].startswith('ja:')}),3507)
        self.assertEqual(sum(r[0].startswith('ja:ADV-S') for r in manifest),26)
        self.assertEqual(sum(r[0].startswith('zh-tw:') for r in manifest),10)
        for cid,key,name,en,source,img,digest in manifest:
            c=self.cards[cid]
            self.assertEqual(c['name'],name)
            self.assertEqual((c['variants'][key]+[None])[2] or c['image'],img)
            self.assertRegex(digest,'^[0-9a-f]{64}$')
        self.assertEqual(len(rows('sets.csv')),100)
        for alias,sid,_,n,hits,_ in rows('overlap.csv'):
            self.assertIn(alias,self.sets[sid]['codes'])
            self.assertEqual(n,hits)
    def test_promos(self):
        promo=rows('promos.csv')
        self.assertEqual(len({r[0]for r in promo}),80)
        for cid,name,en,title,source,img,digest in promo:
            c=self.cards[cid]
            self.assertEqual((name,en,img),(c['name'],c['details']['englishName'],c['image']))
            self.assertEqual(bool(c['details'].get('unnumbered')),not c['number'].isdigit())
        self.assertTrue(all('zh-cn:30th-P-'+str(i).zfill(3) in self.cards for i in range(1,37)))
    def test_jumbo(self):
        imports=read('data/imports/jumbo-2w.json')
        self.assertEqual(len(imports),145)
        for cid,(key,label,url) in imports.items():
            self.assertEqual(self.cards[cid]['variants'][key],[label,'catalogue_image',url])
        for cid in ('miscp-001','smp-SM170','g1-63'):
            self.assertFalse(self.cards[cid]['details'].get('illustrator'))
    def test_logos(self):
        logos=rows('logos.csv')
        self.assertEqual(len({r[0]for r in logos}),265)
        for sid,src,sha,path in logos:
            self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),sha)
            self.assertTrue(self.sets[sid]['logo'].endswith('/'+path))
