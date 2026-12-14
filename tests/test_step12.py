import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from reviewed_sets import read, restore, review, clear_recovered


class SetReviewTests(unittest.TestCase):
    def setUp(self):
        self.rules = read(ROOT / 'data/imports/step12.json')
        self.active = {s['id']: s for s in read(ROOT / 'data/sets.json')['sets']}

    def test_artwork_and_dates(self):
        with tempfile.TemporaryDirectory() as work, zipfile.ZipFile(ROOT / 'data/imports/step12.zip') as archive:
            for sid, spec in self.rules.items():
                if spec.get('metadataOnly'):
                    self.assertEqual({'logo','symbol'}, set(spec['assets']))
                    continue
                item = copy.deepcopy(self.active[sid])
                review(item, spec)
                once = copy.deepcopy(item)
                review(item, spec)
                self.assertEqual(once, item)
                if sid == 'me06':
                    self.assertTrue(item['images']['logo'] and item['images']['symbol'])
                    self.assertEqual(item['releaseDate'], '2026-11-06')
                if sid == 'sp':
                    self.assertFalse(item['images'].get('logo'))
            for sid, spec in self.rules.items():
                for asset in spec['assets'].values():
                    restore(Path(work), archive, sid, asset)
            self.assertEqual(set(archive.namelist()), {a['sha256'] for s in self.rules.values() for a in s['assets'].values()})

    def test_manual_changes(self):
        item = self.active['me06']
        for field in [{'name':'Other'}, {'releaseDate':'2020-01-01'}, {'images':{'logo':'./manual.png'}}]:
            with self.assertRaises(ValueError):
                review({**item, **field}, self.rules['me06'])

    def test_recovered_metadata(self):
        for sid in ('sv07','sm5','me04'):
            payload = read(ROOT / ('data/sets/'+sid+'.json'))
            proof = self.rules[sid]['recovered']
            # The frozen TCGdex snapshot predates reviewed PokemonTCG letter cards.
            extras = {r['id'] for r in read(ROOT/'data/imports/step13.json') if r['id'].startswith(sid+'-')}
            ids = sorted(c['id'] for c in payload['cards'])
            self.assertIn(ids, [proof['ids'], sorted(proof['ids'] + list(extras))])
            clear_recovered(ROOT/'data', payload, {**proof,'ids':[]},
                            lambda *args: self.fail('Changed membership must stay open'))
