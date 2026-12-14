"""Apply English gameplay text from reviewed numbered scans."""
import hashlib
import json
from collections import Counter, defaultdict


def reconcile(card, rule, root):
    if (card['language'] != 'en' or card['supertype'] != 'Pokemon' or
            any(card[key] != rule[key] for key in ('setId', 'name', 'number'))):
        raise ValueError('Text identity mismatch: ' + card['id'])
    if 'expectedHp' in rule:
        scan = (root / rule['source']).resolve()
        if (not scan.is_relative_to((root / 'assets').resolve()) or
                scan != (root / card['images']['small']).resolve() or
                card.get('hp') != rule['expectedHp'] or
                hashlib.sha256(scan.read_bytes()).hexdigest() != rule['sha256']):
            raise ValueError('Recheck scan: ' + card['id'])
    elif rule['source'] != ('https://img.pulsetcg.io/cards/images/NY_PCPRESS/'
                            + card['name'] + '_' + card['number'] + '_093.webp') or card['setId'] != 'sp':
        raise ValueError('Unexpected Sample scan')
    values = rule['fields']
    if (values.keys() - {'attacks', 'effect', 'abilities', 'hp'} or
            not any(values.get(k) for k in ('attacks', 'effect', 'abilities')) or
            any(not v or (card.get(k) and card[k] != v) for k, v in values.items())):
        raise ValueError('Empty or conflicting gameplay data: ' + card['id'])
    card.update(values)
    card.setdefault('provenance', {})['textReview'] = {
        'source': rule['source'], 'sha256': rule['sha256'], 'fields': sorted(values)}


def apply(root, write):
    data = root / 'data'
    source = data / 'imports/step10.json'
    if not source.exists():
        return
    groups = defaultdict(dict)
    for cid, rule in json.loads(source.read_text(encoding='utf-8')).items():
        groups[rule['setId']][cid] = rule
    for sid, rules in groups.items():
        path = data / 'sets' / (sid + '.json')
        rp = data / 'research/sets' / (sid + '.json')
        payload = json.loads(path.read_text(encoding='utf-8'))
        work = json.loads(rp.read_text(encoding='utf-8'))
        cards = {c['id']: c for c in payload['cards']}
        for cid, rule in rules.items():
            reconcile(cards[cid], rule, root)
        work['issues'] = [x for x in work['issues'] if not (
            x.get('cardId') in rules and (x['type'] == 'card_text' or
            (x['type'] == 'hp' and 'hp' in rules[x['cardId']]['fields'])))]
        counts = Counter(x.get('cardId') for x in work['issues'])
        for cid in rules:
            cards[cid]['dataQuality']['openResearch'] = counts[cid]
        write(path, payload)
        write(rp, work)
