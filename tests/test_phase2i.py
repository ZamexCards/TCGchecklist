import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from korean_import import read_card
from maintenance import compare_coverage

class Coverage(unittest.TestCase):
    def test_change_and_repeat(self):
        old={'sets':['A','B'],'cards':['A-002'],'gaps':[]}
        diff={'unmatchedSets':['C'],'unmatched':['C-001'],'coverage':{'missingNumbers':{'ko:X':[7]}}}
        current,changes=compare_coverage(diff,old,{'A'})
        self.assertEqual(changes,dict(newSets=['C'],newCards=['C-001'],newGaps=['ko:X-007'],resolved=['A']))
        self.assertFalse(any(compare_coverage(diff,current,{'A'})[1].values()))
        self.assertFalse(any(compare_coverage(diff,None,{'A'})[1].values()))

    def test_card_identity(self):
        src='<span class="p_num">001/073</span><span class="card-hp title">트로피우스</span><a class="search_href">「트리플렛비트」</a><img src="/public-assets/home/data/cards.image_www/data/wmimages/SV/SV1a/SV1a_001.webp?w=512" class="feature_image">'
        parse=lambda s:read_card('SV1a','001',73,'트리플렛비트','test',s)
        self.assertEqual(parse(src)['id'],'ko:SV1a-001')
        for field in ('001/073','SV1a_001','트리플렛비트','트로피우스'):
            with self.assertRaises(ValueError):parse(src.replace(field,''))
if __name__=='__main__':unittest.main()
