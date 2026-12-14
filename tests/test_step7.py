import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'data'


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


class ReviewedRecords(unittest.TestCase):
    def test_import_identities(self):
        extra = read('imports/step7.json')
        for sid, cards in [('mep', read('imports/mep-111-117.json')),
                           ('sp', extra['sp']), ('sm10', extra['sm10'])]:
            current = read('sets/' + sid + '.json')['cards']
            for row in cards:
                actual = [c for c in current if c['number'] == row['number']]
                self.assertEqual([c['id'] for c in actual], [row['id']])
                self.assertEqual(actual[0]['name'], row['name'])

    def test_group_links(self):
        groups = read('special-collections.json')['groups']
        cache = {}
        for group, rows in groups.items():
            seen = set()
            for row in rows:
                cid = row['cardId']
                sid = cid.rsplit('-', 1)[0]
                if sid not in cache:
                    cache[sid] = {c['id']: c for c in read('sets/' + sid + '.json')['cards']}
                card = cache[sid][cid]
                key = row.get('variantKey')
                self.assertNotIn((cid, key), seen)
                seen.add((cid, key))
                if group == 'rc':
                    self.assertTrue(cid.startswith('bw11-RC'))
                else:
                    printing, = [p for p in card['printings'] if p['key'] == key]
                    if group == 'jumbo':
                        self.assertEqual(printing['size'], 'jumbo')
                    if group == 'wp':
                        self.assertTrue({'wotc','w-promo'}.intersection(printing['stamp']))
