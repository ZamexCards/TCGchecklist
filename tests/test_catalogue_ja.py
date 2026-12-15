import json
from pathlib import Path
import unittest

class CatalogueJA(unittest.TestCase):
    def test_links(self):
        root = Path(__file__).resolve().parents[1]/'data/ja/catalogue'
        index = json.loads((root/'index.json').read_bytes())
        sets = {s['id'] for s in index['sets']}
        seen = set()
        for filename in index['files']:
            for card in json.loads((root/filename).read_bytes()):
                self.assertIn(card['setId'], sets)
                self.assertTrue(card['id'].startswith('ja:'))
                self.assertEqual(card['id'],card['setId']+'-'+card['number'])
                self.assertNotIn(card['id'],seen)
                self.assertTrue(card['details'] and card['variants'])
                seen.add(card['id'])
        self.assertEqual(len(seen),index['total'])
        self.assertIn('ja:SV2a-025',seen)
