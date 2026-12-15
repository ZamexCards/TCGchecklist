import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from import_reviewed_variants import packed_reviews

class PackedReviewTest(unittest.TestCase):
    def pack(self, root, name, body):
        base=root/'assets/reviewed-sources/phase2b'
        base.mkdir(parents=True,exist_ok=True)
        digest=hashlib.sha256(b'bytes').hexdigest()
        rule=dict(cardId='x-1',variantKey='first',sourceSha256=digest)
        with zipfile.ZipFile(base/name,'w') as z:
            z.writestr('rules.json',json.dumps([rule]))
            z.writestr(digest+'.avif',body)

    def test_digest_and_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            self.pack(root,'a.zip',b'bytes')
            self.assertEqual(list(packed_reviews(root))[0][1],b'bytes')
            self.pack(root,'b.zip',b'bytes')
            with self.assertRaisesRegex(ValueError,'identity'):
                list(packed_reviews(root))
            self.pack(root,'a.zip',b'changed')
            with self.assertRaisesRegex(ValueError,'checksum'):
                list(packed_reviews(root))

    def test_frozen_sources(self):
        keys=set()
        for rule,body in packed_reviews(Path(__file__).resolve().parents[1]):
            self.assertEqual(rule['language'],'en')
            self.assertTrue(rule['visualEvidence'])
            self.assertTrue(body)
            keys.add((rule['cardId'],rule['variantKey']))
        self.assertEqual(len(keys),1905)
