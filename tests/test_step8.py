import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT / 'scripts'))
import enrich_catalogue as m
import reviewed_fields


class FieldChecks(unittest.TestCase):
    def test_patches(self):
        manifest = m.read(ROOT/'data/sets.json')['sets']
        reviewed = m.read(ROOT/'data/imports/step8.json')
        sets = {}
        for cid,rule in reviewed.items():
            sid = rule['setId']
            if sid not in sets:
                data = m.read(ROOT/'data/sets'/f'{sid}.json')
                self.assertEqual(data['set']['series'],next(s['series'] for s in manifest if s['id']==sid))
                sets[sid] = {c['id']:c for c in data['cards']}
            c = sets[sid][cid]
            self.assertEqual((c['setId'],c['number']),(sid,rule['number']))
            for field,value in rule['values'].items():
                self.assertIn(c.get(field),[rule.get(field),value])
        self.assertEqual(reviewed['30th-c-001']['values']['collectorNumber'],'4/102')

    def test_identity(self):
        c = dict(id='swshp-SWSH135',number='SWSH135',name='Zacian LV.X')
        d = dict(id=c['id'],localId=c['number'],name='Zacian',set={'id':'swshp'})
        m.identity(c,d,'swshp')
        for change in ({'localId':'SWSH136'},{'name':'Zamazenta'},{'set':{'id':'other'}}):
            with self.assertRaises(ValueError):
                m.identity(c,dict(d,**change),'swshp')

    def test_scanned_spelling(self):
        c = dict(id='base4-102',number='102',name='Imposter Professor Oak')
        self.assertTrue(m.checked_name(c, 'Impostor Professor Oak'))
        self.assertFalse(m.checked_name(dict(c,id='base4-103'), 'Impostor Professor Oak'))
