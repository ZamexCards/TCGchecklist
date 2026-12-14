import hashlib
import json
from pathlib import Path
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


class PromotionalImages(unittest.TestCase):
    def test_scoped_sources(self):
        imports = json.loads((ROOT / 'data/imports/reviewed-variant-images.json').read_text())
        rows = [r for r in imports['images'] if r.get('reviewStep') == 19]
        self.assertEqual(len({(r['cardId'], r['variantKey']) for r in rows}), 46)
        self.assertEqual(len({r['sourceSha256'] for r in rows}), 46)
        self.assertEqual(sum(r['expected']['size'] == 'jumbo' for r in rows), 25)
        for r in rows:
            with self.subTest(card=r['cardId']):
                expected = r['expected']
                if expected['size'] == 'jumbo':
                    self.assertIn('jumbo', r['visualEvidence'][-1])
                else:
                    self.assertTrue(expected['stamp'])
                path = ROOT / r['sourcePath']
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), r['sourceSha256'])
                with Image.open(path) as im:
                    im.load()
                    self.assertGreaterEqual(im.width, 200)
                    self.assertGreaterEqual(im.height, 280)
