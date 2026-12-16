import sys,json,unittest,hashlib,gzip
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from shop_release import inventory,DATA,read,digest
class Shop(unittest.TestCase):
 def test_catalogue(self):
    sets,cards=inventory(DATA)
    base=json.loads(gzip.decompress((DATA/'shop-base-2q1.gz').read_bytes()))
    self.assertTrue(base['sets'].keys()<=sets.keys())
    self.assertTrue(base['cards'].keys()<=cards.keys())
    self.assertEqual(len(base['cards']),68287)
    for code,n in [('S9',127),('SV8',138),('SV8a',237),('SV10',132),('SV11B',174),('SV11W',174)]:
        for i in range(1,n+1):
            c=cards[f'ko:{code}-{i:03}']
            self.assertTrue(c['image'].endswith(f'/{code}/{code}_{i:03}.webp?w=400'))
 def test_envelope(self):
    e=read(DATA/'shop-sync.json')
    self.assertEqual(hashlib.sha256(e['content'].encode()).hexdigest(),e['sha256'])
    x=json.loads(e['content'])
    self.assertEqual(sum(r['total']for r in x['coverage']),x['total'])
    self.assertEqual(len(set(c['id']for c in x['cards'])),len(x['cards']))
