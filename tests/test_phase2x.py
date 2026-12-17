"""Audit 2X menu images and the two different CSVL2C printings."""
import csv, hashlib, json, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def rows(path):
    with (ROOT / 'docs' / path).open(encoding='utf-8') as f:
        return list(csv.reader(f))[1:]

class Phase2X(unittest.TestCase):
    def test_art(self):
        menu = json.loads((ROOT / 'data/shop-art.json').read_bytes())
        images = rows('fase2x/logos.csv')
        self.assertEqual(len({r[0] for r in images}), 17)
        for sid, source, sha, path, kind in images:
            self.assertTrue(source.startswith('https://'))
            self.assertEqual(hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), sha)
            self.assertTrue(menu[sid]['logo'].endswith('/' + path))
            self.assertEqual(menu[sid]['artKind'], kind)

    def test_energy(self):
        cards = {c['number']: c for c in json.loads((ROOT / 'data/zh-cn/catalogue/26.json').read_bytes())
                 if c['setId'] == 'zh-cn:CSVL2C'}
        for n, key in enumerate('GRA FIR WAT LIG PSY FIG DAR MET'.split(), 132):
            plain, numbered = cards[key], cards[str(n)]
            self.assertTrue(plain['details']['unnumbered'])
            self.assertEqual(plain['name'], numbered['name'])
            self.assertTrue(numbered['image'])
            self.assertNotEqual(plain['image'], numbered['image'])
            self.assertIn(f'{n}/052', plain['details']['imageNote'])

    def test_review(self):
        old = rows('fase2w/open.csv')
        new = rows('fase2x/controle.csv')
        self.assertCountEqual([r[:2] for r in old], [r[:2] for r in new])
        self.assertEqual({r[1] for r in new if r[0]=='Jumbo' and 'uitgesloten voor EN' in r[2]},
                         {'xy1-79', 'xy1-97'})
