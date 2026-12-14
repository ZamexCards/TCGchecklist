import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from PIL import Image
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import audit_step20 as audit


class ImageChecks(unittest.TestCase):
    def test_decoding_and_integrity(self):
        with tempfile.TemporaryDirectory() as folder:
            original = audit.ROOT
            self.addCleanup(setattr, audit, 'ROOT', original)
            audit.ROOT = Path(folder)
            path = audit.ROOT / 'assets/test.png'
            path.parent.mkdir()
            Image.new('RGB', (10, 20)).save(path)
            body = path.read_bytes()
            info = dict(width=10, height=20, bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
            audit.check_file('assets/test.png', info)
            for change in (dict(width=12), dict(sha256='invalid'), dict(bytes=0)):
                with self.assertRaises(ValueError):
                    audit.check_file('assets/test.png', {**info, **change})

    def test_rejected_links(self):
        rejected = audit.read('imports/rejected-image-links.json')
        self.assertEqual(len({(cid, key) for cid, key, digest in rejected}), 13)
        for cid, key, digest in rejected:
            self.assertEqual(len(bytes.fromhex(digest)), 32)
        rules = audit.read('imports/reviewed-variant-images.json')['images']
        rule, = [r for r in rules if r.get('reviewStep') == 20]
        self.assertEqual((rule['cardId'], rule['expected']['foil']), ('hgss3-10', 'cracked-ice'))
        self.assertEqual(hashlib.sha256((ROOT / rule['sourcePath']).read_bytes()).hexdigest(),
                         rule['sourceSha256'])
