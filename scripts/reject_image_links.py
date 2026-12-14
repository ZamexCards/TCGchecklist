"""Remove only known incorrect combinations, allowing future replacement scans."""
import hashlib
import enrich_catalogue as m


def apply(root):
    for cid, key, digest in m.read(root / 'data/imports/rejected-image-links.json'):
        sid = cid.split('-')[0]
        path = root / 'data/sets' / (sid + '.json')
        data = m.read(path)
        card = next(c for c in data['cards'] if c['id'] == cid)
        variant = next(p for p in card['printings'] if p['key'] == key)
        image = variant['images'].get('small')
        if not image or hashlib.sha256(m.local(image).read_bytes()).hexdigest() != digest:
            continue
        base = card['images']['small']
        assert image != base and not m.ordinary_reverse(variant)
        variant.pop('imageAsset', None)
        variant.pop('independentlyVisuallyReviewed', None)
        variant.update(images={'small': ''}, imageStatus='needs_additional_sources',
                       verification='source_record', imagePresentation={
                           'mode': 'reference_only', 'referenceImage': base, 'simulatedEffect': False})
        report = root / 'data/research/sets' / (sid + '.json')
        research = m.read(report)
        issues = research['issues']
        if not any(i.get('cardId') == cid and i.get('variantKey') == key
                   and i.get('type') == 'variant_image' for i in issues):
            issues.append(dict(setId=sid, cardId=cid, number=card['number'], name=card['name'],
                               type='variant_image', variantKey=key, variant=variant['label'],
                               reason='Rejected shared scan after identity review. Find an exact English scan.',
                               source='https://api.tcgdex.net/v2/en/cards/' + cid))
        card['dataQuality'].update(m.image_quality(card))
        card['dataQuality']['openResearch'] = sum(i.get('cardId') == cid for i in issues)
        if 'summary' in data:
            data['summary'].update(actualImages=sum(m.valid_image(p['images'].get('small', ''))
                for c in data['cards'] for p in c['printings']),
                openImageResearch=sum(i['type'] == 'variant_image' for i in issues))
        m.write(report, research)
        m.write(path, data)
