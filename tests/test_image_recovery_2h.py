import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import maintenance

class ImageRecovery(unittest.TestCase):
    def test_only_exact_approved_replacements(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(maintenance,'ROOT',Path(tmp)):
            root=Path(tmp)
            for lang in ('ja','ko','zh-cn','zh-tw'):
                folder=root/lang/'catalogue'
                folder.mkdir(parents=True)
                (folder/'index.json').write_text('{"files":["0.json"]}')
                (folder/'0.json').write_text('[]')
            file=root/'ja/catalogue/0.json'
            card=dict(name='A',id='ja:A-001',number='001',image='old')
            rule=dict(name='A',number='001',original='old',replacement='new')
            (root/'approved-image-replacements.json').write_text(json.dumps({card['id']:rule}))
            for changes,status,expected in [({},'403','old'),({'name':'B'},'ok','old'),({'image':'different'},'ok','different'),({},'ok','new')]:
                (root/'maintenance.json').write_text(json.dumps({'pending':{card['id']:'403'}}))
                file.write_text(json.dumps([{**card,**changes}]))
                with patch.object(maintenance,'probe',return_value=status):
                    result=maintenance.scan({'languages':{}})
                self.assertEqual(json.loads(file.read_text())[0]['image'],expected)
                self.assertEqual(result['restored'],[card['id']] if expected=='new' else [])
if __name__=='__main__':unittest.main()
