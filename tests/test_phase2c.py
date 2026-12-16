import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'


def read(path):
    return json.loads((DATA / path).read_bytes())


class Phase2C(unittest.TestCase):
    def test_korean_print_numbers(self):
        groups = {cid: group for group in read('language-links.json') for cid in group}
        for code, numbers in read('imports/phase2c-korean.json').items():
            self.assertEqual(sorted(numbers), list(range(1, len(numbers) + 1)))
            for i, j in enumerate(numbers, 1):
                cid = f'ko:{code}-{i:03}'
                if cid == 'ko:SV3a-092' and cid not in groups:
                    continue  # Energy without an illustrator
                self.assertIn(f'ja:{code}-{j:03}', groups[cid])

    def test_printed_name(self):
        folder = Path('zh-cn/catalogue')
        cards = {c['id']: c for f in read(folder / 'index.json')['files']
                 for c in read(folder / f)}
        self.assertEqual(cards['zh-cn:CSMPiC-032']['name'], '青绿的战略')
