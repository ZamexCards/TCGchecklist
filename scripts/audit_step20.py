"""Decode the active archive and cross-check image references against exports."""
import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / 'data' / name).read_bytes())


def check_file(path, record):
    target = (ROOT / path).resolve()
    if not target.is_relative_to(ROOT / 'assets'):
        raise ValueError(path)
    body = target.read_bytes()
    if len(body) != record['bytes'] or hashlib.sha256(body).hexdigest() != record['sha256']:
        raise ValueError(f'Checksum failed for {path}')
    with Image.open(target) as im:
        im.load()
        if im.size != (record['width'], record['height']):
            raise ValueError(f'Image dimensions differ for {path}')


def main():
    assets = read('image-assets.json')['assets']
    for path, record in assets.items():
        check_file(path, record)
    print('Decoded', len(assets), flush=True)
    index = {c['id']: c for c in read('cards-index.json')['cards']}
    pending = {(r['cardId'], r['variantKey']) for r in read('research/open.json')['issues']
               if r['type'] == 'variant_image'}
    with gzip.open(ROOT / 'data/exports/pokemon-en.json.gz') as stream:
        bulk = {c['id']: c for c in json.load(stream)['cards']}
    refs = defaultdict(set)
    hashes = defaultdict(set)
    warnings = []
    modes = Counter()
    seen = set()
    gaps = set()
    for entry in read('sets.json')['sets']:
        sid = entry['id']
        data = read(f'sets/{sid}.json')
        for field in ('logo', 'symbol'):
            path = data['set']['images'].get(field)
            if path and path.startswith('./'):
                assert path in assets, path
                refs[path].add(sid)
        for card in data['cards']:
            cid = card['id']
            assert cid not in seen and card['setId'] == sid
            seen.add(cid)
            base = card['images']['small']
            assert base == index[cid]['images']['small'] == bulk[cid]['images']['small']
            exported = {v['key']: v for v in bulk[cid]['printings']}
            assert len(exported) == len(card['printings'])
            paths = {base}
            for p in card['printings']:
                key = p['key']
                path = p['images']['small']
                mode = p['imagePresentation']['mode']
                modes[mode] += 1
                assert exported[key]['images']['small'] == path
                assert exported[key]['imagePresentation']['mode'] == mode
                assert p['imagePresentation'].get('referenceImage', base if mode == 'catalogue_image' else None) in ({base, path} if mode == 'catalogue_image' else {base}), cid
                if mode == 'catalogue_image':
                    paths.add(path)
                    info = p.get('imageAsset')
                    if info:
                        assert info['sha256'] == assets[path]['sha256'] and info['path'] == path
                elif mode == 'reverse_overlay':
                    assert not path and p['imagePresentation']['simulatedEffect']
                else:
                    assert not path
                    gaps.add((cid, key))
            for path in paths:
                record = assets[path]
                refs[path].add(cid)
                hashes[record['sha256']].add(cid)
                w, h = record['width'], record['height']
                if w < 200 or h < 280 or not .66 <= w/h <= .78:
                    warnings.append(('formaat', cid, path, f'{w}x{h}'))
    assert seen == set(index) == set(bulk)
    assert gaps == pending, len(gaps ^ pending)
    for digest, ids in hashes.items():
        if len(ids) > 1:
            warnings.append(('gedeeld', ' '.join(sorted(ids)), digest, len(ids)))
    for entry in read('set-catalogue.json').get('sets', []):
        for path in (entry.get('images') or {}).values():
            if isinstance(path, str) and path in assets:
                refs[path].add(entry['id'])
    for path in assets.keys() - refs.keys():
        warnings.append(('geen verwijzing', '', path, ''))
    with (ROOT / 'docs/20-controle.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['controle', 'kaart', 'bestand of SHA-256', 'afmetingen of aantal'])
        writer.writerows(sorted(warnings))
    print(len(seen), modes, Counter(w[0] for w in warnings))


if __name__ == '__main__':
    main()
