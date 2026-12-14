"""Restore verified MEP records absent from an upstream snapshot."""
import enrich_catalogue as m


def restore(root):
    path = root / 'data/sets/mep.json'
    research = root / 'data/research/sets/mep.json'
    manifest = root / 'data/sets.json'
    payload, work, catalog = map(m.read, (path, research, manifest))
    existing = {c['id']: c for c in payload['cards']}
    added = []
    for c in m.read(root / 'data/imports/mep-111-117.json'):
        cid = c['id']
        if cid in existing:
            old = existing[cid]
            if old['number'] != c['number'] or old['name'] != c['name']:
                raise ValueError(f'Conflicting MEP identity {cid}')
            continue
        if any(str(x['number']).lstrip('0') == c['number'] for x in existing.values()):
            raise ValueError(f'Duplicate number {cid}')
        existing[cid] = c
        added.append(cid)
        p = c['printings'][0]
        common = dict(setId='mep', cardId=cid, name=c['name'], number=c['number'],
                      reason='English scan pending verification', source=c['_enrichedSource'])
        work['issues'] = [x for x in work['issues'] if x.get('cardId') != cid]
        work['issues'].extend([dict(common, type='base_image'),
                               dict(common, type='variant_image', variantKey=p['key'], variant=p['label'])])
    if not added:
        return
    payload['cards'] = sorted(existing.values(), key=lambda c: int(c['number']) if c['number'].isdigit() else 10**9)
    now = m.now()
    payload['updated'] = catalog['updated'] = work['checked'] = now
    for s in (payload['set'], next(x for x in catalog['sets'] if x['id']=='mep')):
        s['total'] = len(existing)
        if not s.get('sourceMetadata', {}).get('cardCount', {}).get('official'):
            s['printedTotal'] = len(existing)
    for f, data in ((path,payload),(research,work),(manifest,catalog)):
        m.write(f, data)
    print('Restored MEP cards', added)
