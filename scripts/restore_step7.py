"""Add confirmed records only. Leave existing artwork and reviewed printings intact."""
import hashlib
import enrich_catalogue as m


def restore(root):
    data = root / 'data'
    sources = m.read(data / 'imports/step7.json')
    manifest = m.read(data / 'sets.json')
    sets = {s['id']: s for s in manifest['sets']}
    if 'sp' not in sets:
        sets['sp'] = sources['sample']
        manifest['sets'].append(sets['sp'])
    changed = False
    for sid in ('sp', 'sm10', 'mep'):
        path = data / 'sets' / (sid + '.json')
        rp = data / 'research/sets' / (sid + '.json')
        payload = m.read(path) if path.exists() else dict(set=sets[sid], cards=[], language='en', schemaVersion=m.SCHEMA)
        work = m.read(rp) if rp.exists() else dict(setId=sid, issues=[])
        cards = {c['id']: c for c in payload['cards']}
        if len(cards) != len(payload['cards']) or payload['set']['id'] != sid:
            raise ValueError(sid)
        dirty = False
        for c in sources.get(sid, []):
            cid = c['id']
            if cid != sid + '-' + c['number'] or c['setId'] != sid or c['language'] != 'en':
                raise ValueError(cid)
            if cid in cards:
                if m.norm(cards[cid]['name']) != m.norm(c['name']) or cards[cid]['number'] != c['number']:
                    raise ValueError('Identity conflict ' + cid)
                continue
            if any(m.num(x['number']) == m.num(c['number']) for x in cards.values()):
                raise ValueError('Number conflict ' + cid)
            if sid == 'sm10':
                asset = c['imageAssets']['base']
                if hashlib.sha256((root / asset['path'][2:]).read_bytes()).hexdigest() != asset['sha256']:
                    raise ValueError('Scan mismatch ' + cid)
            else:
                work['issues'] = [x for x in work['issues'] if x.get('cardId') != cid]
                for kind in ('base_image','variant_image','hp','illustrator','card_text','card_detail'):
                    issue = dict(type=kind, cardId=cid, setId=sid, number=c['number'], name=c['name'],
                                 source=c['provenance']['primary']['url'], reason='Only Sample identity verified')
                    if kind == 'variant_image':
                        issue.update(variantKey='sample', variant='Sample')
                    work['issues'].append(issue)
            cards[cid] = c
            dirty = True
        for info in (payload['set'], sets[sid]):
            src = sources['metadata'].get(sid)
            if src and info.get('sourceMetadata',{}).get('cardCount',{}).get('total',0) < src['cardCount']['total']:
                info['sourceMetadata'] = src
                info['provenance'] = dict(url=m.API+'/sets/'+sid, provider='TCGdex',language='en',fetchedAt='2026-12-14')
                dirty = True
            if info['total'] < len(cards):
                info['total'] = len(cards)
                dirty = True
            if sid == 'sp' and info['printedTotal'] != 93:
                info['printedTotal'] = 93
                dirty = True
        if dirty:
            changed = True
            payload['cards'] = list(cards.values())
            if sid == 'sm10':
                payload['cards'].sort(key=lambda c:(int(c['number'].rstrip('ab')),c['number']))
            payload['updated'] = work['checked'] = m.now()
            m.write(path,payload)
            m.write(rp,work)
    if changed:
        manifest['updated'] = m.now()
        m.write(data / 'sets.json',manifest)
