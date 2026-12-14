import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from reviewed_printings import make_card, reconcile


class TestPrintings(unittest.TestCase):
    def test_numbered(self):
        rows=json.loads((ROOT/'data/imports/step13.json').read_text())
        self.assertEqual(len({r['id'] for r in rows}),52)
        with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(ROOT/'data/imports/step13.zip') as archive:
            for r in rows:
                sid=r['id'].split('-')[0]
                sid={'sm35':'sm3.5','sm75':'sm7.5'}.get(sid,sid)
                (Path(tmp)/'assets/sets'/sid).mkdir(parents=True,exist_ok=True)
                c=make_card(Path(tmp),archive,sid,r)
                self.assertEqual(c['id'],sid+'-'+r['number'])
                if r['id']=='sm9-152a':
                    self.assertNotEqual(c['imageAssets']['base']['sourceSha256'],r['sha256'])
                    self.assertIn('staff',c['printings'][1]['stamp'])
                    self.assertNotEqual(c['images'],c['printings'][1]['images'])

    def test_alias(self):
        p=dict(label='Normal',key='n',images={'small':''})
        c=dict(id='gym2-75',baseVariant='Normal',printings=[p,dict(p,key='old')])
        self.assertEqual(reconcile(c),{'old'})
        self.assertEqual(p['keyAliases'],['old'])
        before=copy.deepcopy(c)
        self.assertFalse(reconcile(c))
        self.assertEqual(c,before)

    def test_products(self):
        c=dict(id='sv10-096',baseVariant='Holo',images={'small':'a'},printings=[
            dict(label='Holo',key=str(k),images={'small':v},thirdParty={'cardmarket':k})
            for k,v in [(11,'a'),(12,'')]])
        self.assertFalse(reconcile(c))
        self.assertEqual(len(set(c['availableVariants'])),2)
        self.assertEqual(c['baseVariant'],'Holo · CM 11')
