import json
from pathlib import Path
import unittest

DATA = Path(__file__).resolve().parents[1]/'data'


class ImportReviewTests(unittest.TestCase):
    def test_candidate_identities(self):
        snapshot=json.loads((DATA/'imports/step14.json').read_text())
        self.assertEqual(snapshot['status'],'review_required')
        self.assertEqual(len(snapshot['sets']),14)
        ids=set()
        for sid,group in snapshot['sets'].items():
            for card in group['cards']:
                number=card['number']
                self.assertTrue(card['name'].strip())
                self.assertRegex(number, r'^[0-9]{3}$')
                self.assertNotIn((sid,int(number)), ids)
                ids.add((sid,int(number)))
                if sid=='M26':
                    self.assertEqual(group['game'],'pokemon-tcg')
                    self.assertTrue(card['path'].endswith('/'+number))
                    self.assertTrue(card['imageUrl'].startswith('https://img.cardcorpus.com/'))
                else:
                    self.assertEqual(group['game'],'pokemon-tcg-pocket')
                    self.assertTrue(card['path'].endswith('/'+number+'.shtml'))
                    self.assertIn('rarityIcon',card)
                    self.assertTrue(bool(card.get('hp')) ^ bool(card.get('trainerLabel')))
        self.assertEqual(len(ids),2112)
        self.assertEqual({n for s,n in ids if s=='P-A'},set(range(101,118)))
        self.assertEqual({n for s,n in ids if s=='M26'},set(range(1,16)))
