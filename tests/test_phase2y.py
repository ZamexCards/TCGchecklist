"""Examples must belong to their exact set and keep their original bytes."""
import csv, hashlib, json, unittest
from pathlib import Path
from scripts.shop_release import inventory, DATA

class Phase2Y(unittest.TestCase):
    def test_examples(self):
        sets,cards=inventory(DATA)
        menu=json.loads((DATA/'shop-art.json').read_bytes())
        with (DATA.parent/'docs/fase2y/beelden.csv').open(encoding='utf-8') as f:
            rows=list(csv.reader(f))[1:]
        self.assertEqual(len({r[0] for r in rows}),79)
        self.assertEqual(len({r[2] for r in rows}),79)
        for sid,url,sha,path,kind,ref,name in rows:
            self.assertIn(sid,sets)
            self.assertEqual(hashlib.sha256((DATA.parent/path).read_bytes()).hexdigest(),sha)
            self.assertTrue(menu[sid]['logo'].endswith('/'+path))
            self.assertEqual((menu[sid]['artKind'],menu[sid]['artSourceId']),(kind,ref))
            if kind=='kaartvoorbeeld':
                self.assertEqual(cards[ref]['setId'],sid)
                self.assertEqual(cards[ref]['image'].replace('./assets/','https://zamexcards.github.io/TCGchecklist/assets/'),url)
            else:
                self.assertEqual(kind,'productvoorbeeld')
                self.assertEqual({'zh-cn:CSFC':'CSFC4','zh-cn:CSEC':'CSEC','zh-cn:CSVE1C':'CSVE1C1','zh-cn:CSVE2C':'CSVE2C1'}[sid],ref)
