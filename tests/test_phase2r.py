import csv,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from korea_2r import BATCH,SCANS
from review_collections import verify
from shop_release import read

class Phase2R(unittest.TestCase):
    def test_import(self):
        directory=ROOT/'data/ko/catalogue'
        index=read(directory/'index.json')
        sets={s['id']:s for s in index['sets']}
        with (ROOT/'docs/fase2r/producten.csv').open() as f:
            products={r['code']:r for r in csv.DictReader(f)}
        self.assertEqual(len(products),61)
        urls=set()
        for code,(printed,last,pages) in BATCH.items():
            name=code.replace('+','plus')+'.json'
            self.assertEqual(index['files'].count(name),1)
            meta=sets['ko:'+code]
            self.assertEqual(meta['name'],products[code]['officiële naam'])
            self.assertEqual(meta['releaseDate'],products[code]['datum'])
            self.assertEqual(meta['printedTotal'],printed)
            cards=read(directory/name)
            self.assertEqual({c['number'] for c in cards if c['number'].isdecimal()},{f'{i:03}' for i in range(1,last+1)})
            self.assertEqual(sum(len(c['variants']) for c in cards),pages+int(code=='S11')-6*int(code=='SM5+'))
            for c in cards:
                self.assertEqual(c['id'],'ko:'+code+'-'+c['number'])
                self.assertTrue(c['name'].strip())
                self.assertTrue(c['details']['source'].startswith('https://pokemoncard.co.kr/'))
                for url in [c['image']]+[u for k,u in c['details'].items() if k.endswith('Image')]:
                    self.assertTrue(url.startswith('https://pokemoncard.co.kr/public-assets/'))
                    self.assertNotIn(url,urls)
                    urls.add(url)
    def test_subsets(self):
        groups=verify()
        self.assertEqual([len(g) for g in groups['radiant'].values()],[25,32])
        self.assertEqual(len(groups['wp']),7)
        self.assertTrue(len(groups['jumbo'])>=218)
