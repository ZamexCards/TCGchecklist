"""Generate the English card lookup from the same snapshot as the catalogue."""
import json
from pathlib import Path


def build(root):
    data = root / 'data'

    def read(name):
        return json.loads((data / name).read_bytes())

    def unique(rows):
        result = {r['id']: r for r in rows}
        if len(result) != len(rows):
            raise ValueError('Duplicate ID')
        return result

    sets = unique(read('sets.json')['sets'])
    codes = unique(read('set-search-codes.json')['sets'])
    index = unique(read('cards-index.json')['cards'])
    assets = read('image-assets.json')['assets']
    totals = read('catalogue.json')['totals']
    output = dict(version=1, language='en', sets=[], cards=[])
    count = 0
    for sid, s in sets.items():
        source = read(f'sets/{sid}.json')
        if source['set']['id'] != sid:
            raise ValueError(sid)
        code = codes.get(sid, {})
        official = s.get('sourceMetadata', {}).get('abbreviation', {}).get('official') or code.get('official')
        names = [official, s.get('ptcgoCode'), sid, *code.get('codes', []), *code.get('aliases', [])]
        fields = ('id', 'name', 'series', 'seriesId', 'printedTotal', 'game')
        item = {key: s[key] for key in fields}
        item.update(official=official, codes=list(dict.fromkeys(v.upper() for v in names if v)),
                    aliases=code.get('aliases', []), path=f'data/sets/{sid}.json')
        output['sets'].append(item)
        for c in source['cards']:
            cid = c['id']
            row = index.pop(cid)
            base = c['images']['small']
            if (c['setId'] != sid or row['images']['small'] != base or base not in assets or
                    any(c[k] != row[k] for k in ('name', 'number', 'setId'))):
                raise ValueError(cid)
            variants = {}
            for p in c['printings']:
                key = p['key']
                mode = p['imagePresentation']['mode']
                path = p['images']['small']
                if key in variants or mode not in ('catalogue_image', 'reverse_overlay', 'reference_only'):
                    raise ValueError((cid, key))
                if (path not in assets if mode == 'catalogue_image' else bool(path)):
                    raise ValueError((cid, key, path))
                variants[key] = [p['label'], mode, path if path != base else None]
            count += len(variants)
            output['cards'].append(dict(id=cid, setId=sid, name=c['name'], number=str(c['number']),
                                        image=base, variants=variants))
    if index or (len(sets), len(output['cards']), count) != tuple(totals[k] for k in ('sets','cards','printings')):
        raise ValueError('Catalogue totals do not match')
    return output


def publish(root):
    result = build(root)
    path = root / 'data/search-index.json'
    path.write_text(json.dumps(result, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    print('Search index', len(result['sets']), len(result['cards']), path.stat().st_size)


if __name__ == '__main__':
    publish(Path(__file__).resolve().parents[1])
