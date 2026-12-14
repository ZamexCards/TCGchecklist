"""Reapply reviewed English identity fields immediately before every export."""
import json
from collections import defaultdict


def apply(root, write):
    data = root / 'data'
    source = data / 'imports/step8.json'
    if not source.exists():
        return
    grouped = defaultdict(dict)
    for cid, rule in json.loads(source.read_text(encoding='utf-8')).items():
        grouped[rule['setId']][cid] = rule
    for sid, rules in grouped.items():
        path = data / 'sets' / (sid + '.json')
        payload = json.loads(path.read_text(encoding='utf-8'))
        cards = {c['id']: c for c in payload['cards']}
        dirty = False
        for cid, rule in rules.items():
            card = cards[cid]
            values = rule['values']
            if (card['setId'] != sid or card['number'] != rule['number']
                    or card['name'] not in (rule['name'], values.get('name', rule['name']))):
                raise ValueError('Reviewed card identity changed: ' + cid)
            for field, value in values.items():
                if field not in ('rarity', 'name', 'collectorNumber') or not value:
                    raise ValueError('Invalid reviewed field: ' + field)
                if card.get(field) == value:
                    continue
                if card.get(field) != rule.get(field):
                    raise ValueError('New source value requires review: ' + cid + ' ' + field)
                card[field] = value
                dirty = True
        if dirty:
            write(path, payload)
        research = data / 'research/sets' / (sid + '.json')
        if research.exists():
            report = json.loads(research.read_text(encoding='utf-8'))
            changed = False
            for row in report['issues']:
                cid = row.get('cardId')
                if cid in rules and 'name' in rules[cid]['values'] and row.get('name') == rules[cid]['name']:
                    row['name'] = cards[cid]['name']
                    changed = True
            if changed:
                write(research, report)
