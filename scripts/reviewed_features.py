"""Reconcile reviewed English card features with the original field values."""
from collections import defaultdict
import hashlib
import json

FIELDS = {'stage', 'subtypes', 'types', 'evolveFrom', 'attacks', 'abilities',
          'hp', 'weaknesses', 'resistances', 'retreat', 'trainerType', 'energyType', 'effect'}


def reconcile(card, rule, root):
    cid = card['id']
    identity = [card[k] for k in ('setId', 'number', 'name', 'supertype')]
    if card['language'] != 'en' or identity != rule['identity']:
        raise ValueError('Card identity changed: ' + cid)
    values = rule['after']
    if not values or values.keys() != rule['before'].keys() or values.keys() - FIELDS:
        raise ValueError('Invalid features: ' + cid)
    for source in rule['sources']:
        if source.startswith('scan:'):
            path = (root / card['images']['small']).resolve()
            if (not path.is_relative_to((root / 'assets').resolve()) or
                    hashlib.sha256(path.read_bytes()).hexdigest() != source[5:]):
                raise ValueError('Scan replaced: ' + cid)
        elif source.startswith('pokemonTcg:'):
            if (card.get('thirdParty') or {}).get('pokemonTcg') != source.split(':')[1]:
                raise ValueError('Reference changed: ' + cid)
        elif source == 'step10:Sample':
            if card['setId'] != 'sp' or not card['provenance'].get('textReview'):
                raise ValueError('Sample scan required: ' + cid)
        elif source not in ('basic-energy-name', 'category'):
            raise ValueError('Unknown source: ' + cid)
    for key, value in values.items():
        allowed = [value, rule['before'][key]]
        if key in rule.get('intermediate', {}):
            allowed.append(rule['intermediate'][key])
        if card.get(key) not in allowed:
            raise ValueError('Conflicting feature: ' + cid + ' ' + key)
    for key, value in values.items():
        if value is None:
            card.pop(key, None)
        else:
            card[key] = value
    card.setdefault('provenance', {})['featureReview'] = {
        'directory': 'data/imports/step11', 'cardId': cid,
        'fields': sorted(values), 'sources': rule['sources']}


def apply(root, write):
    data = root / 'data'
    directory = data / 'imports/step11'
    if not directory.exists():
        return
    groups = defaultdict(dict)
    for part in range(1, 5):
        source = directory / f'part{part}.json'
        for cid, rule in json.loads(source.read_text(encoding='utf-8')).items():
            groups[rule['identity'][0]][cid] = rule
    for sid, rules in groups.items():
        path = data / 'sets' / (sid + '.json')
        payload = json.loads(path.read_text(encoding='utf-8'))
        cards = {c['id']: c for c in payload['cards']}
        for cid, rule in rules.items():
            reconcile(cards[cid], rule, root)
        write(path, payload)
