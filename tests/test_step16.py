import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from reviewed_base_images import link


class BaseImages(unittest.TestCase):
    def setUp(self):
        self.rules = json.loads((ROOT/'data/imports/step16.json').read_text())
        self.cards = {c['id']:c for sid in ('mep','sp') for c in
                      json.loads((ROOT/'data/sets'/(sid+'.json')).read_text())['cards']}

    def test_links_and_repeat(self):
        self.assertEqual(len(self.rules),17)
        self.assertEqual(len({r['sha256'] for r in self.rules}),17)
        for rule in self.rules:
            card = self.cards[rule['cardId']]
            link(ROOT,card,rule)
            saved = copy.deepcopy(card)
            link(ROOT,card,rule)
            self.assertEqual(saved,card)
            self.assertEqual(card['images']['small'],rule['path'])
            self.assertEqual(next(p for p in card['printings'] if p['key']==rule['variantKey'])['images']['small'],rule['path'])

    def test_reject_mismatch(self):
        rule = self.rules[0]
        card = self.cards[rule['cardId']]
        for field in ('language','number','name','variantKey','sha256','path'):
            with self.assertRaises(ValueError):
                link(ROOT,card,{**rule,field:'invalid'})
        card['images']['small']='./assets/keep.webp'
        with self.assertRaises(ValueError):
            link(ROOT,card,rule)
