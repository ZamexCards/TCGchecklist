import hashlib
import json
from pathlib import Path
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]

class FoilImages(unittest.TestCase):
    def test_ball_sources(self):
        rows = json.loads((ROOT/'data/imports/reviewed-variant-images.json').read_text())['images']
        rules = [r for r in rows if r.get('reviewStep')==17]
        self.assertEqual({r['number'] for r in rules},{'069','071','072','136'})
        self.assertEqual(len({r['sourceSha256'] for r in rules}),4)
        for r in rules:
            self.assertEqual(r['cardId'],'me02.5-'+r['number'])
            self.assertEqual(r['expected']['foil'],'pokeball')
            path = ROOT/r['sourcePath']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),r['sourceSha256'])
            with Image.open(path) as im:
                im.load()
                self.assertGreaterEqual(im.width,200)
