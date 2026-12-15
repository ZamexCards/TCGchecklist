import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from build_search_index import build


class SearchIndex(unittest.TestCase):
    def test_snapshot(self):
        data = build(ROOT)
        sets = {s['id']: s for s in data['sets']}
        self.assertIn('PFD', sets['sv04.5']['codes'])
        self.assertEqual(sets['sv04.5']['official'], 'PAF')
        self.assertIn('BRS', sets['swsh9']['codes'])
        self.assertEqual(sets['swsh9']['game'], 'pokemon-tcg')
        self.assertEqual(sets['A1']['game'], 'pokemon-tcg-pocket')
        self.assertTrue(all(s['codes'] for s in sets.values()))
        self.assertTrue(all(c['variants'] and c['number'] for c in data['cards']))
