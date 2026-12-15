"""Look up Japanese review records without mixing them into English sales data."""
import argparse
import json
from pathlib import Path
import re
import unicodedata

DATA = Path(__file__).resolve().parents[1] / 'data/ja/review'


def fold(value):
    return ''.join(unicodedata.normalize('NFKC', str(value)).casefold().split())


def number(value):
    return re.sub(r'[0-9]+', lambda m: str(int(m[0])), fold(value))


def search(code='', num='', name=''):
    index = json.loads((DATA / 'index.json').read_bytes())
    for item in index['sets']:
        if code and fold(code) not in (fold(item['code']), fold(item['name'])):
            continue
        token, slash, total = fold(num).partition('/')
        if slash and (not token or number(total) != number(item['printedTotal'])):
            continue
        document = json.loads((DATA / (item['code']+'.json')).read_bytes())
        if document['language'] != 'ja' or document['set'] != item:
            raise ValueError(item['code'])
        for card in document['cards']:
            if token and number(token) != number(card['number']):
                continue
            if fold(name) in fold(card['name']):
                yield card


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for flag in ('set','number','name'):
        parser.add_argument('--'+flag, default='')
    args = parser.parse_args()
    for result in search(args.set,args.number,args.name):
        print(json.dumps(result,ensure_ascii=False))
