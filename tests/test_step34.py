import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from search_ja import DATA, search


class JapaneseReview(unittest.TestCase):
    def test_isolation(self):
        index=json.loads((DATA/'index.json').read_bytes())
        self.assertEqual(index['status'],'review')
        seen=set()
        for item in index['sets']:
            rows=list(search(item['code']))
            self.assertEqual(len(rows),item['count'])
            for row in rows:
                self.assertEqual(row['id'],item['id']+'-'+row['number'])
                self.assertTrue(row['id'].startswith('ja:'))
                self.assertNotIn(row['id'],seen)
                self.assertTrue(row['image'].startswith('https://assets.tcgdex.net/ja/'))
                seen.add(row['id'])

    def test_lookup(self):
        for code in ['sv2a','ＳＶ２ａ','ポケモンカード151']:
            self.assertEqual([x['id'] for x in search(code,'25/165','ピカチュウ')],['ja:SV2a-025'])
        self.assertFalse(list(search('SV2a','25/166')))
        self.assertFalse(list(search('BRS')))
