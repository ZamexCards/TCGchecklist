import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from reviewed_features import apply, reconcile


class FeatureTests(unittest.TestCase):
    def test_features(self):
        seen = set()
        def verify(path, payload):
            for c in payload['cards']:
                if 'featureReview' not in c['provenance']:
                    continue
                self.assertNotIn(c['id'], seen)
                seen.add(c['id'])
                self.assertFalse({a["name"] for a in c.get("attacks", [])} & {a["name"] for a in c.get("abilities", [])})
                if c["id"] in ("gym2-42", "basep-52"):
                    self.assertEqual(c["attacks"][0]["damage"], 60)
                if c['supertype'] == 'Pokemon':
                    self.assertTrue(c['types'] and c['stage'] and c['hp'] > 0)
                    self.assertFalse(c.get('trainerType'))
                elif c['supertype'] == 'Trainer':
                    self.assertTrue(c['effect'])
                else:
                    self.assertIn(c['energyType'], ('Normal','Special'))
                    self.assertFalse(c.get('stage'))
                for a in c.get('attacks', []):
                    self.assertTrue(a['name'])
                    self.assertIsInstance(a['cost'], list)
                for a in c.get('abilities', []):
                    self.assertTrue(a['name'] and a.get('effect'))
                    self.assertNotIn('{title}', a['name'])
        apply(ROOT, verify)
        self.assertEqual(len(seen), 2842)

    def test_safeguards(self):
        cid = '2019sm-8'
        rule = json.loads((ROOT/'data/imports/step11/part1.json').read_text(encoding='utf-8'))[cid]
        card = next(c for c in json.loads((ROOT/'data/sets/2019sm.json').read_text(encoding='utf-8'))['cards'] if c['id']==cid)
        reconcile(card, rule, ROOT)
        once = copy.deepcopy(card)
        reconcile(card, rule, ROOT)
        self.assertEqual(card, once)
        self.assertEqual(card['hp'], 60)
        self.assertEqual(card['attacks'][0]['damage'], '10×')
        for change in ({'language':'fr'}, {'hp':70}, {'number':'999'}):
            with self.assertRaises(ValueError):
                reconcile({**card, **change}, rule, ROOT)
