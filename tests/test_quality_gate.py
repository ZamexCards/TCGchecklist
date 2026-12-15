import copy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quality_gate as q


class Gate(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.card=dict(id='a-1',setId='a',number='1',name='Test',variants={'v':[]})
        self.index=dict(sets=[dict(id='a',game='pokemon-tcg')],cards=[self.card])

    def git(self,*args):
        subprocess.run(['git',*args],cwd=self.root,check=True,capture_output=True)

    def test_asset_recovery_and_refusal(self):
        key='./assets/cards/a.webp'
        path=self.root/key
        path.parent.mkdir(parents=True)
        body=b'original image bytes'
        meta=dict(bytes=len(body),sha256=q.digest(body))
        path.write_bytes(body)
        self.git('init')
        self.git('add','assets')
        def commit():
            self.git('-c','user.name=Test','-c','user.email=test@example.invalid',
                     'commit','-m','fixture')
        commit()
        path.write_bytes(b'wrong')
        self.git('add','assets')
        commit()
        with self.assertRaises(ValueError):
            q.verify_asset(self.root,key,meta,False)
        self.assertTrue(q.verify_asset(self.root,key,meta,True))
        self.assertEqual(path.read_bytes(),body)
        self.assertFalse(q.verify_asset(self.root,key,meta,True))
        path.unlink()
        self.assertTrue(q.verify_asset(self.root,key,meta,True))
        with self.assertRaises(ValueError):
            q.verify_asset(self.root,key,dict(meta,sha256='wrong'),True)
        self.assertEqual(path.read_bytes(),body)
        with self.assertRaises(ValueError):
            q.verify_asset(self.root,'./assets/../other',meta,True)

    def test_corrupt_search_index(self):
        path=self.root/'data/search-index.json'
        path.parent.mkdir()
        path.write_bytes(b'{')
        with self.assertRaises(ValueError):
            q.check_index(self.root,self.index,False)
        self.assertTrue(q.check_index(self.root,self.index,True))
        self.assertEqual(q.read(path),self.index)
        self.assertFalse(q.check_index(self.root,self.index,True))

    def test_regression(self):
        before=q.catalogue(self.index,'en')
        for change in ({'name':'other'},{'variants':{'x':[]}}):
            after=copy.deepcopy(self.index)
            after['cards'][0].update(change)
            with self.assertRaises(ValueError):
                q.compare(before,q.catalogue(after,'en'))
        with self.assertRaises(ValueError):
            q.compare(before,{})
        self.index['cards'].append(dict(self.card,id='a-2'))
        with self.assertRaises(ValueError):
            q.catalogue(self.index,'en')

    def test_language_links(self):
        cards=q.catalogue(self.index,'en')
        cards['ja:Z-1']=cards['a-1'].copy()
        cards['a-2']=cards['a-1'].copy()
        good=['ja:Z-1','a-1']
        self.assertEqual(q.check_links([good],cards),2)
        for groups in ([good,good],[['a-1','a-2']],[['a-1','ko:absent']]):
            with self.assertRaises(ValueError):
                q.check_links(groups,cards)
        cards['a-1'][3]='pokemon-tcg-pocket'
        with self.assertRaises(ValueError):
            q.check_links([good],cards)
