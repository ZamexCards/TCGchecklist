import json
import unittest
from pathlib import Path

class LanguageLinks(unittest.TestCase):
    def test_links(self):
        root=Path(__file__).resolve().parents[1]/'data'
        read=lambda p:json.loads(p.read_bytes())
        en=read(root/'search-index.json')
        sets={s['id'] for s in en['sets'] if s['game']=='pokemon-tcg'}
        valid={c['id'] for c in en['cards'] if c['setId'] in sets}
        for lang in ['ja','ko','zh-cn','zh-tw']:
            p=root/lang/'catalogue'
            for f in read(p/'index.json')['files']:
                valid.update(c['id'] for c in read(p/f))
        by_id={}
        for group in read(root/'language-links.json'):
            self.assertGreater(len(group),1)
            self.assertEqual(len(group),len({c.partition(':')[0] if ':' in c else 'en' for c in group}))
            for c in group:
                self.assertIn(c,valid)
                self.assertNotIn(c,by_id)
                by_id[c]=group
        self.assertIn('ja:S9-014',by_id['swsh9-017'])
        self.assertIn('ja:SV4M-066',by_id['ko:SV4M-065'])
        self.assertNotIn('ja:SV4M-065',by_id['ko:SV4M-065'])
