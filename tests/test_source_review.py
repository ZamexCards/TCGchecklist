import sys, unittest, tempfile, json
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from source_review import classify
import shop_release as shop

class SourceTest(unittest.TestCase):
    def test_placeholder(self):
        item=dict(id='CS1a',name='트리플렛비트',cardCount=dict(total=101,official=101))
        d=dict(unmatchedSets=['CS1a'])
        classify('ko',d,[item],[],[])
        self.assertEqual(d['openSets'],[])
        for listing,rows in [([item],[dict(id='CS1a-001')]),([item,item],[]),([dict(item,name='new')],[]),([dict(item,cardCount=dict(total=100,official=100))],[])]:
            classify('ko',d,listing,rows,[])
            self.assertEqual(d['openSets'],['CS1a'])
            self.assertEqual(d['unmatchedSets'],['CS1a'])

    def test_exact_taiwan(self):
        listing=[dict(id='SV7',cardCount=dict(total=132,official=102))]
        ids=[f'SV7-{n:03}' for n in range(1,133)]
        d=dict(unmatchedSets=['SV7'],taiwanMatches=ids[:])
        for rows,expected in [(ids,[]),(ids[:-1],['SV7']),(ids[:-1]+[ids[0]],['SV7'])]:
            classify('zh-cn',d,listing,[dict(id=x) for x in rows],[])
            self.assertEqual(d['openSets'],expected)
        d['taiwanMatches'].pop()
        classify('zh-cn',d,listing,[dict(id=x) for x in ids],[])
        self.assertEqual(d['openSets'],['SV7'])

    def test_alias_is_not_approval(self):
        d=dict(unmatchedSets=['csm1a'])
        for count,status in [(1,'possible_alias'),(2,'count_conflict')]:
            classify('zh-cn',d,[dict(id='csm1a',cardCount=dict(total=count))],[],[dict(setId='zh-cn:CSM1aC')])
            self.assertEqual(d['openSets'],['csm1a'])
            self.assertEqual(d['sourceReview']['csm1a']['status'],status)

    def test_broken_previous_release(self):
        import gzip,hashlib
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/'shop-base-2q1.gz').write_bytes(gzip.compress(b'{"sets":{},"cards":{},"art":{},"links":""}'))
            (root/'language-links.json').write_text('[]')
            (root/'sets.json').write_text('{"sets":[]}')
            p=root/'shop-sync.json'
            card=dict(id='a-1',number='1',setId='a',variants={'v':['Normal','reference_only']})
            sets={'a':dict(id='a',language='en',name='A',series='A',seriesId='A')}
            old=dict(card,variants=dict(card['variants'],extra=['Rare','reference_only']))
            raw=json.dumps(dict(base='2q1',version=1,total=1,cards=[old]))
            for checksum,reason in [('bad','Damaged'),(hashlib.sha256(raw.encode()).hexdigest(),'Disappearing printing')]:
                p.write_text(json.dumps(dict(content=raw,sha256=checksum)))
                before=p.read_bytes()
                with patch.object(shop,'inventory',return_value=(sets,{'a-1':card})):
                    with self.assertRaisesRegex(ValueError,reason):
                        shop.build(root)
                self.assertEqual(before,p.read_bytes())

class KoreanTest(unittest.TestCase):
    def test_expansions(self):
        folder=shop.DATA/'ko'/'catalogue'
        index=shop.read(folder/'index.json')
        sources=set()
        for code,count,extra in [('S9a',93,45),('S10D',88,0),('S10P',88,0)]:
            self.assertIn(code+'.json',index['files'])
            cards=shop.read(folder/(code+'.json'))
            self.assertEqual(len(cards),count)
            self.assertEqual(sum('ko:mirror' in c['variants'] for c in cards),extra)
            for i,c in enumerate(cards,1):
                self.assertEqual(c['id'],f'ko:{code}-{i:03}')
                self.assertTrue(c['image'].endswith(f'/{code}_{i:03}.webp?w=400'))
                sources.add(c['details']['source'])
                if 'ko:mirror' in c['variants']:
                    self.assertTrue(c['details']['mirrorImage'].endswith(f'/{code}_{i:03}_m.webp?w=400'))
                    sources.add(c['details']['mirrorSource'])
        self.assertEqual(len(sources),314)
