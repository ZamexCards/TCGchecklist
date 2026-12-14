"""Reapply the reviewed base images on every catalogue rebuild."""
from collections import defaultdict
import hashlib
from PIL import Image


def link(root, card, rule):
    cid = rule['cardId']
    if (card['id'] != cid or cid != rule['setId']+'-'+rule['number']
            or rule['language'] != 'en' or any(card.get(k) != rule[k]
            for k in ('name','number','setId','language','hp'))):
        raise ValueError('Identity mismatch: '+cid)
    matches = [p for p in card['printings'] if p['key'] == rule['variantKey']]
    if len(matches) != 1 or matches[0]['label'] != card['baseVariant']:
        raise ValueError('Wrong base printing: '+cid)
    printing = matches[0]
    path = rule['path']
    file = (root/path).resolve()
    if not file.is_relative_to((root/'assets/sets'/rule['setId']).resolve()):
        raise ValueError('Outside set: '+cid)
    body = file.read_bytes()
    if len(body) != rule['bytes'] or hashlib.sha256(body).hexdigest() != rule['sha256']:
        raise ValueError('Changed image: '+cid)
    with Image.open(file) as im:
        im.load()
        if im.size != (rule['width'], rule['height']) or im.width < 200 or im.height < 280:
            raise ValueError('Wrong dimensions: '+cid)
    for record in (card, printing):
        previous = record['images'].get('small','')
        if previous.startswith('./') and previous != path:
            raise ValueError('Preserve conflicting local image: '+cid)
    asset = {k:rule[k] for k in ('sourceUrl','path','sha256','bytes','width','height')}
    asset.update(kind='base', sourceSha256=rule['sha256'], identityEvidence={
        k:rule[k] for k in ('sourcePage','cardId','language','name','number','variantKey','visualEvidence')})
    card.setdefault('imageAssets',{})['base'] = asset
    card['images']['small'] = printing['images']['small'] = path
    printing.update(imageStatus='catalogue_image', independentlyVisuallyReviewed=True,
                    verification='identity_and_image_reviewed',
                    imagePresentation=dict(mode='catalogue_image',referenceImage=path,simulatedEffect=False))


def apply(root,read,write,image_quality):
    data = root/'data'
    source = data/'imports/step16.json'
    if not source.exists():
        return
    groups = defaultdict(list)
    for rule in read(source):
        groups[rule['setId']].append(rule)
    for sid, rules in groups.items():
        path = data/'sets'/(sid+'.json')
        rp = data/'research/sets'/(sid+'.json')
        payload, work = read(path), read(rp)
        cards = {c['id']:c for c in payload['cards']}
        if payload['set']['id'] != sid or work['setId'] != sid or len(cards)!=len(payload['cards']):
            raise ValueError(sid)
        for rule in rules:
            cid = rule['cardId']
            card = cards[cid]
            link(root,card,rule)
            work['issues'] = [i for i in work['issues'] if not (i.get('cardId')==cid and
                (i['type']=='base_image' or (i['type']=='variant_image' and i.get('variantKey')==rule['variantKey'])))]
            card['dataQuality'].update(image_quality(card),baseImageArchived=True,
                openResearch=sum(i.get('cardId')==cid for i in work['issues']))
        write(path,payload)
        write(rp,work)
