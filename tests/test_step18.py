import hashlib
import json
from pathlib import Path
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


class SpecialFoils(unittest.TestCase):
    def test_reviewed_sources(self):
        rows = json.loads((ROOT / 'data/imports/reviewed-variant-images.json').read_text())['images']
        rules = [r for r in rows if r.get('reviewStep') == 18]
        self.assertEqual(len(rules), 177)
        self.assertEqual(len({(r['cardId'], r['variantKey']) for r in rules}), 177)
        self.assertEqual(len({r['sourceSha256'] for r in rules}), 177)
        self.assertEqual(sum(r['setId'] == 'me06' for r in rules), 33)
        for rule in rules:
            with self.subTest(card=rule['cardId']):
                self.assertEqual(rule['language'], 'en')
                self.assertIn(rule['expected']['type'], ('holo', 'reverse'))
                self.assertNotIn('stamp', rule['expected'])
                path = ROOT / rule['sourcePath']
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), rule['sourceSha256'])
                with Image.open(path) as im:
                    im.load()
                    self.assertGreaterEqual(im.width, 200)
                    self.assertGreaterEqual(im.height, 280)
