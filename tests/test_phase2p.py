"""Regression checks for the five sets and individually reviewed scans."""
from pathlib import Path
import json,unittest,hashlib
root=Path(__file__).resolve().parents[1]
def read(p):return json.loads((root/'data'/p).read_bytes())
def catalogue(language):
    base=Path(language)/'catalogue'
    return {c['id']:c for f in read(base/'index.json')['files'] for c in read(base/f)}

class Phase2P(unittest.TestCase):
    def test_expansions(self):
        for lang,sets in [('ko',{'SV4a':360,'SV6a':94,'SV7':135,'SV7a':94}),('ja',{'PCG10':108})]:
            data=catalogue(lang)
            for code,count in sets.items():
                sid=lang+':'+code
                for n in range(1,count+1):
                    c=data[sid+f'-{n:03}']
                    self.assertEqual((c['setId'],c['number']),(sid,f'{n:03}'))
                    self.assertTrue(c['image'].startswith('https://') and c['name'].strip())
    def test_gem_packs(self):
        data=catalogue('zh-cn')
        for pack in ('4','7'):
            for group in range(1,29):
                for card in range(1,8):
                    c=data[f'zh-cn:CBB{pack}C-{group:02}-{card:02}']
                    self.assertTrue(c['image'])
                    if 'cn-gem-pack-vol-' in c['image']:
                        self.assertTrue(c['image'].endswith(f'vol-{pack}-{group:02}{card:02}.jpg'))
    def test_stamps(self):
        registry=read('imports/reviewed-variant-images.json')['images']
        images=[x for x in registry if '/phase2p/' in x['sourcePath']]
        self.assertEqual(len(images),7)
        self.assertEqual(len({(x['cardId'],x['variantKey']) for x in images}),7)
        for x in images:
            self.assertEqual(hashlib.sha256((root/x['sourcePath']).read_bytes()).hexdigest(),x['sourceSha256'])
if __name__=='__main__':unittest.main()
