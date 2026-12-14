"""Reconcile reviewed English illustration credits before generating exports."""
import hashlib
import json
from collections import Counter, defaultdict


def reconcile(card, rule, root):
    if (card['language'] != 'en' or
            any(card[field] != rule[field] for field in ('setId', 'number', 'name'))):
        raise ValueError('Illustrator identity mismatch: ' + card['id'])
    status = rule['status']
    if status == 'unresolved':
        return bool(card.get('illustrator'))
    if 'sha256' in rule:
        path = (root / rule['source']).resolve()
        if not path.is_relative_to((root / 'assets').resolve()):
            raise ValueError('Invalid scan path')
        if hashlib.sha256(path.read_bytes()).hexdigest() != rule['sha256']:
            raise ValueError('Review replacement scan for ' + card['id'])
    meta = {k:rule[k] for k in ('source','status','sha256','artwork') if k in rule}
    if status == 'no_printed_credit':
        if card['category'] != 'Energy':
            raise ValueError('Unverified credit exception')
        if not card.get('illustrator'):
            for target, key in [(card,'_notApplicable'), (card['dataQuality'],'notApplicable')]:
                target[key] = sorted(set(target.get(key, [])) | {'illustrator'})
        else:
            for target, key in [(card,'_notApplicable'), (card['dataQuality'],'notApplicable')]:
                target[key] = [v for v in target.get(key, []) if v != 'illustrator']
    else:
        people = rule['artists']
        if not people or any(not v.strip() for v in people):
            raise ValueError('Empty credit')
        value = ', '.join(people)
        if card.get('illustrator') and card['illustrator'] != value:
            raise ValueError('Conflicting illustrator: ' + card['id'])
        card['illustrator'] = value
        if status == 'joint_artwork':
            card['illustrators'] = people
    card.setdefault('provenance', {})['illustratorReview'] = meta
    return True


def apply(root, write):
    data = root / 'data'
    source = data / 'imports/step9.json'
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
        cards = {c['id']:c for c in payload['cards']}
        done = {cid for cid,rule in rules.items() if reconcile(cards[cid], rule, root)}
        work['issues'] = [x for x in work['issues'] if not (
            x['type'] == 'illustrator' and x.get('cardId') in done)]
        counts = Counter(x.get('cardId') for x in work['issues'])
        for cid in done:
            cards[cid]['dataQuality']['openResearch'] = counts[cid]
        write(path,payload)
        write(rp,work)
