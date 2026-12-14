import copy
import json
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT / 'scripts'))
from reviewed_texts import reconcile


def read(path):
    return json.loads((ROOT / 'data' / path).read_text(encoding='utf-8'))


class TextReview(unittest.TestCase):
    def test_scans_and_repeat_import(self):
        rules = read('imports/step10.json')
        self.assertEqual(len(rules), 111)
        sets = {}
        for cid, rule in rules.items():
            sid = rule['setId']
            if sid not in sets:
                sets[sid] = {c['id']: c for c in read('sets/' + sid + '.json')['cards']}
            c = sets[sid][cid]
            reconcile(c, rule, ROOT)
            once = copy.deepcopy(c)
            reconcile(c, rule, ROOT)
            self.assertEqual(c, once)
            if cid == '30th-c-019':
                self.assertIn('other half', c['effect'])
                self.assertFalse(c.get('attacks'))
            else:
                self.assertTrue(c['attacks'])
                for attack in c['attacks']:
                    self.assertTrue(attack['name'] and attack['cost'])
                    self.assertTrue(attack.get('damage') or attack.get('effect'))
            self.assertTrue(c['hp'])
            if c['name'] == 'Noibat':
                self.assertEqual([x['name'] for x in c['attacks']], ['Supersonic', 'Wing Attack'])
        self.assertEqual(sets['sp']['sp-088']['abilities'][0]['name'], 'Flatten')

    def test_conflicts(self):
        c = next(c for c in read('sets/sp.json')['cards'] if c['id'] == 'sp-002')
        rule = read('imports/step10.json')['sp-002']
        for field, value in [('language', 'de'), ('number', '003'), ('hp', 999),
                             ('attacks', [{'name': 'manual edit'}])]:
            with self.assertRaises(ValueError):
                reconcile({**c, field: value}, rule, ROOT)
