import csv,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def rows(name):
    with (ROOT/'docs/fase2s'/name).open(encoding='utf8') as f:
        return list(csv.reader(f))[1:]
def read(name):
    return json.loads((ROOT/'data'/name).read_bytes())
class Phase2S(unittest.TestCase):
    def test_scans_and_positions(self):
        manifest={x[0]:x[1:] for x in rows('scans.csv')}
        index=read('ko/catalogue/index.json')
        for k,_,_,_,_,count,action in rows('korea.csv'):
            if action!='ingevoerd':continue
            f=k.replace('+','plus')+'.json'
            self.assertIn(f,index['files'])
            cards=read('ko/catalogue/'+f)
            self.assertEqual(len(cards),int(count))
            for c in cards:
                key=c['id']
                self.assertEqual(key,'ko:'+k+'-'+c['number'])
                self.assertEqual(manifest[key][:2],[c['details']['source'],c['image']])
                self.assertRegex(manifest[key][2],r'^[a-f0-9]{64}$')
                if 'ko:parallel' in c['variants']:
                    self.assertEqual(manifest[key+' parallel'][1],c['variants']['ko:parallel'][2])
        parts=[c for c in read('ko/catalogue/S8a.json') if c['number'] in ('025','026','027','028')]
        self.assertEqual(len({c['details']['position'] for c in parts}),4)
    def test_japanese_scans(self):
        cards={c['id']:c for n in ('20','33') for c in read('ja/catalogue/'+n+'.json')}
        for key,name,url,_ in rows('nieuwe-kaarten.csv'):
            self.assertEqual((cards[key]['name'],cards[key]['image']),(name,url))
    def test_sm3plus_printed_numbers(self):
        cards={c['number']:c for c in read('ko/catalogue/SM3p.json')}
        for n,name,artist in [('061','수퍼볼','Ryo Ueda'),('062','수퍼 포켓몬 회수','Toyste Beach')]:
            c=cards[n]
            self.assertEqual(c['name'],name)
            self.assertEqual(c['details']['illustrator'],artist)
            self.assertIn('SM3plus_'+n+'.webp',c['image'])
        self.assertEqual(sum(bool(c['details'].get('unnumbered')) for c in cards.values()),9)
