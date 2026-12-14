import hashlib
import json
from pathlib import Path
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'


class ReviewedImages(unittest.TestCase):
    def test_evidence(self):
        rows = json.loads((DATA/'imports/reviewed-variant-images.json').read_text())['images']
        keys = {(r['cardId'], r['variantKey']): r for r in rows}
        self.assertEqual(len(keys), len(rows))
        hashes = set()
        for part, size, found in [(5, 2, 2), (6, 18, 16), (7, 25, 25)]:
            path, = (DATA/'research/completed').glob(f'part-{part:03d}-*.json')
            report = json.loads(path.read_text())
            self.assertEqual(len(report['items']), size)
            self.assertEqual(report['verifiedImagesFound'], found)
            checked = set()
            for item in report['items']:
                key = item['cardId'], item['variantKey']
                if item['outcome'] == 'searched_no_verified_image':
                    self.assertTrue(item['sourcesChecked'])
                    self.assertEqual(key[0], 'sv08.5-082')
                    self.assertTrue(key[1].startswith('normal-set-logo'))
                    continue
                rule = keys[key]
                self.assertEqual(rule['researchPart'], part)
                self.assertEqual(rule['language'], 'en')
                self.assertEqual(rule['number'], item['number'])
                self.assertEqual(rule['name'], item['name'])
                self.assertEqual(rule['expected']['type'], 'holo')
                source = ROOT/rule['sourcePath']
                digest = hashlib.sha256(source.read_bytes()).hexdigest()
                self.assertEqual(digest, rule['sourceSha256'])
                self.assertEqual(digest, item['sourceSha256'])
                self.assertNotIn(digest, hashes)
                hashes.add(digest)
                with Image.open(source) as image:
                    image.load()
                    self.assertGreaterEqual(image.width, 200)
                    self.assertGreaterEqual(image.height, 280)
                checked.add(key)
            self.assertEqual(len(checked), found)
