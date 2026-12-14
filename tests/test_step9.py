import copy
import json
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT / 'scripts'))
from reviewed_illustrators import reconcile


def read(path):
    return json.loads((ROOT / 'data' / path).read_text(encoding='utf-8'))


class Credits(unittest.TestCase):
    def test_records(self):
        rules = read('imports/step9.json')
        self.assertEqual(len(rules),545)
        batches = Counter(r['batch'] for r in rules.values())
        self.assertEqual(len(batches),22)
        self.assertLessEqual(max(batches.values()),25)
        cache = {}
        for cid,rule in rules.items():
            sid = rule['setId']
            if sid not in cache:
                cache[sid] = {c['id']:c for c in read('sets/'+sid+'.json')['cards']}
            c = copy.deepcopy(cache[sid][cid])
            ok = reconcile(c,rule,ROOT)
            first = copy.deepcopy(c)
            reconcile(c,rule,ROOT)
            self.assertEqual(first,c)
            if rule['status']=='unresolved':
                self.assertEqual(ok,bool(c.get('illustrator')))
            elif rule['status']=='no_printed_credit':
                if not c.get('illustrator'):
                    self.assertIn('illustrator',c['dataQuality']['notApplicable'])
            else:
                self.assertEqual(c['illustrator'],', '.join(rule['artists']))
                if rule['status']=='joint_artwork':
                    self.assertEqual(len(set(c['illustrators'])),25)

    def test_reject_conflicts(self):
        r = read('imports/step9.json')['sp-002']
        c = next(c for c in read('sets/sp.json')['cards'] if c['id']=='sp-002')
        for change in ({'language':'ja'},{'name':'Other'},{'number':'003'},{'setId':'other'},{'illustrator':'Other'}):
            with self.assertRaises(ValueError):
                reconcile(dict(c,**change),r,ROOT)
