import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import weekly as w


class Weekly(unittest.TestCase):
    def setUp(self):
        self.old = dict(id='base4-21',number='21',name='Reviewed',attacks=['verified'])
        self.new = dict(id='base4-22',localId='22',name='New')
        self.info = dict(id='base4',name='Base Set 2',total=1)

    def test_existing_and_excluded(self):
        changed = dict(id='base4-21',localId='21',name='Changed')
        self.assertEqual(w.candidates('base4',[changed,self.new],[self.old],{'base4-22'}),[])
        self.assertEqual(w.compare([changed],[self.old])['changed'],['base4-21'])

    def test_duplicate_number(self):
        with self.assertRaises(ValueError):
            w.candidates('base4',[dict(self.new,id='base4-021',localId='021')],[self.old],set())

    def test_incomplete_and_duplicate_lists(self):
        for rows in [[],[self.new,self.new]]:
            with self.assertRaises(ValueError):
                w.check_snapshot(rows,{'base4-22'})

    def test_add_and_retry(self):
        with tempfile.TemporaryDirectory() as d, patch.object(w,'DATA',Path(d)):
            p=Path(d)/'sets/base4.json'
            w.archive.write(p,dict(set=self.info,cards=[self.old]))
            original=p.read_bytes()
            detail=dict(self.info,cards=[self.new])
            with patch.object(w.api,'fetch',return_value=detail):
                with patch.object(w,'prepare',side_effect=ValueError('bad image')):
                    with self.assertRaises(ValueError):
                        w.append_set(self.info,self.info,[self.new],set())
                self.assertEqual(original,p.read_bytes())
                with patch.object(w,'prepare',return_value=(dict(self.new,number='22'),[])):
                    w.append_set(self.info,self.info,[self.new],set())
                result=json.loads(p.read_bytes())
                self.assertEqual(result['cards'][0],self.old)
                self.assertEqual(len(result['cards']),2)
                self.assertFalse(w.candidates('base4',[self.new],result['cards'],set()))

class NameReview(unittest.TestCase):
    def test_exact_pair_only(self):
        a = dict(id='base4-102',name='Impostor Professor Oak',localId='102')
        b = dict(id=a['id'],name='Imposter Professor Oak',number='102')
        self.assertEqual(w.compare([a],[b],'en')['reviewedDifferences'],[a['id']])
        for x,y in [(dict(a,name='New'),b),(a,dict(b,name='New')),
                    (dict(a,localId='103'),b),(a,dict(b,number='103'))]:
            self.assertEqual(w.compare([x],[y],'en')['changed'],[a['id']])

class AnnouncementTest(unittest.TestCase):
    def test_announcements_are_metadata_only(self):
        import hashlib
        import datetime
        rows = json.loads((w.ROOT/'data/announced-sets.json').read_text())
        self.assertEqual(len(rows), len({r['id'] for r in rows}))
        for r in rows:
            self.assertFalse(r['cardsAvailable'])
            self.assertIsNone(r['storedCards'])
            datetime.date.fromisoformat(r['releaseDate'])
            logo = (w.ROOT/r['images']['logo']).resolve()
            self.assertTrue(logo.is_relative_to((w.ROOT/'assets/announced').resolve()))
            self.assertEqual(hashlib.sha256(logo.read_bytes()).hexdigest(),r['setReview']['sha256'])
