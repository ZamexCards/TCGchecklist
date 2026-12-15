import json
from pathlib import Path
import unittest

class KoreanCatalogue(unittest.TestCase):
    def test_korean_prints(self):
        root = Path(__file__).resolve().parents[1]/'data/ko/catalogue'
        index = json.loads((root/'index.json').read_bytes())
        cards = [c for f in index['files'] for c in json.loads((root/f).read_bytes())]
        by_id = {c['id']:c for c in cards}
        self.assertEqual(len(cards),len(by_id))
        self.assertEqual(index['total'],len(cards))
        for code,count in [('SV4M',95),('SV4K',95),('SV5K',100)]:
            for n in range(1,count+1):
                c=by_id[f'ko:{code}-{n:03}']
                self.assertEqual(c['setId'],'ko:'+code)
                self.assertTrue(c['image'].endswith(f'/{code}/{code}_{n:03}.webp?w=400'))
                self.assertTrue(c['details'] and c['variants'])
        self.assertEqual(by_id['ko:SV4M-091']['name'],'리파')
        self.assertEqual(by_id['ko:SV5K-090']['details']['illustrator'],'GOSSAN')
