"""Check the evidence for the expansion independently of the web importer."""
import unittest,json,csv,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def rows(file):
    with (ROOT/'docs/fase2t'/file).open(encoding='utf8') as f:
        return list(csv.reader(f))[1:]
def read(file):
    return json.loads((ROOT/'data'/file).read_bytes())
class Phase2T(unittest.TestCase):
    def test_scans(self):
        manifest=rows('scans.csv')
        evidence={r[0]:r[1:] for r in manifest}
        self.assertEqual(len(evidence),len(manifest))
        sets=rows('korea.csv')
        self.assertEqual(len(sets),15)
        files=read('ko/catalogue/index.json')['files']
        for k,_,pages,unique,count,parallels,missing,bad,status in sets:
            if status!='ingevoerd':continue
            self.assertEqual((missing,bad),('',''))
            self.assertEqual(pages,unique)
            f=k.replace('+','plus')+'.json'
            self.assertIn(f,files)
            cards=read('ko/catalogue/'+f)
            self.assertEqual(len(cards),int(count))
            hashes=set()
            for card in cards:
                key=card['id']
                self.assertEqual(key,'ko:'+k+'-'+card['number'])
                for suffix,url,source in [('',card['image'],'source'),(' parallel',card['details'].get('parallelImage'),'parallelSource')]:
                    if not url:continue
                    src,path,sha=evidence.pop(key+suffix)
                    if src.startswith('https://dexli.st/'):self.assertEqual(src,'https://dexli.st/cards/ko/korea-s8b-'+card['number'])
                    else:self.assertRegex(src,r'^https://pokemoncard\.co\.kr/cards/detail/BS[0-9]{10}$')
                    self.assertEqual((src,path),(card['details'][source],url))
                    self.assertRegex(sha,'^[a-f0-9]{64}$')
                    hashes.add(sha)
            self.assertEqual(len(hashes),int(unique))
            self.assertEqual(sum('ko:parallel' in c['variants'] for c in cards),int(parallels))
        self.assertEqual(evidence,{})
    def test_release(self):
        e=read('shop-sync.json')
        self.assertEqual(hashlib.sha256(e['content'].encode()).hexdigest(),e['sha256'])
        p=json.loads(e['content'])
        self.assertLessEqual((ROOT/'data/shop-sync.json').stat().st_size,14000000)
        self.assertEqual(p['total'],sum(x['total'] for x in p['coverage']))
    def test_followup(self):
        from collections import Counter
        snapshot=json.loads(read('shop-sync.json')['content'])
        report=read('catalogue-followup.json')
        self.assertEqual(report['physical'],snapshot['total'])
        self.assertEqual(report['sets'],len(snapshot['coverage']))
        self.assertEqual(len(report['missingImages']),sum(r['missing'] for r in snapshot['coverage']))
        self.assertEqual(sum(report['referenceOnlyEN'].values()),sum(r['open'] for r in snapshot['coverage']))
        self.assertEqual(Counter(r[3] for r in rows('varianten.csv')),{'open':1582,'bevestigd':25})
