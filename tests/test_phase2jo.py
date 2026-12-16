import sys,unittest
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
from catalogue_review import review,stage

class Review(unittest.TestCase):
    def test_import(self):
        rows=[dict(id=k+'-01',name='Test',localId='01') for k in ('A','A-B','C','D')]
        diff=dict(unmatchedSets=['A'],unmatched=['A-01','A-B-01','D-01'],duplicates=['D-01'])
        stage(diff,[dict(id='A',name='New')],rows)
        self.assertEqual(diff['candidates'],[dict(id='A',name='New')])
        self.assertEqual(diff['proposedCards'],[dict(id='A-B-01',name='Test',number='01')])
    def test_data(self):
        result=review(root/'data')
        for k in ('invalidLinks','duplicates','missingCore','variantMismatch'):
            self.assertEqual(result[k],[],k)
        self.assertGreaterEqual(result['cards'],66514)
        self.assertGreaterEqual(result['linked'],22543)

if __name__=='__main__':unittest.main()
