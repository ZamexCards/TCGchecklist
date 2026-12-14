"""Audit English card features. Optional argument: pokemon-tcg-data/cards/en."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def missing(card):
    kind = card['supertype']
    if kind == 'Pokemon':
        for key in ('stage', 'types', 'hp'):
            if not card.get(key):
                yield key
        stage = card.get('stage')
        if stage in ('Stage1', 'Stage2', 'MEGA', 'VMAX', 'VSTAR', 'BREAK') and not card.get('evolveFrom'):
            yield 'evolveFrom'
        if card['setId'] != 'mfb' and stage != 'BREAK' and card.get('retreat') is None:
            yield 'retreat'
        if not any(card.get(k) for k in ('attacks', 'abilities', 'effect')):
            yield 'card_text'
    elif kind == 'Trainer':
        if not card.get('effect'):
            yield 'trainerEffect'
    elif kind == 'Energy':
        if card.get('energyType') not in ('Normal', 'Special'):
            yield 'energyType'
        if card.get('energyType') == 'Special' and not card.get('effect'):
            yield 'energyEffect'
    else:
        yield 'supertype'
    attacks = card.get('attacks', [])
    for a in attacks:
        if not (a.get('name') and isinstance(a.get('cost'), list) and (a.get('damage') or a.get('effect'))):
            yield 'attack'
    for a in card.get('abilities', []):
        if not a.get('effect') or not a.get('name') or '{title}' in str(a):
            yield 'ability'
        if any(a.get('name') == x.get('name') for x in attacks):
            yield 'duplicateAction'


def names(entries):
    return [re.sub('[^a-z0-9]', '', a.get('name', '').lower().replace('é', 'e')) for a in entries]


def differences(card, other):
    for key in ('attacks', 'abilities'):
        left, right = card.get(key, []), other.get(key, [])
        if len(left) != len(right):
            yield key + 'Count'
        elif names(left) != names(right):
            yield key + 'Name'
        elif key == 'attacks':
            for a, b in zip(left, right):
                if sorted(a.get('cost', [])) != sorted(v for v in b.get('cost', []) if v != 'Free'):
                    yield 'costDiff'
                if str(a.get('damage', '')).replace('×', 'x') != str(b.get('damage', '')).replace('×', 'x'):
                    yield 'damageDiff'
                if b.get('text') and not a.get('effect'):
                    yield 'missingEffect'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference', nargs='?', type=Path)
    parser.add_argument('--csv', type=Path)
    args = parser.parse_args()
    refs = {}
    if args.reference:
        for path in sorted(args.reference.glob('*.json')):
            refs.update({c['id']: c for c in json.loads(path.read_text(encoding='utf-8'))})
        if not refs:
            parser.error('No English reference cards found')
    counts = Counter()
    rows = []
    for path in sorted((ROOT / 'data/sets').glob('*.json')):
        for card in json.loads(path.read_text(encoding='utf-8'))['cards']:
            counts[card['supertype']] += 1
            issues = sorted(set(missing(card)))
            ref = refs.get((card.get('thirdParty') or {}).get('pokemonTcg'))
            diff = sorted(set(differences(card, ref))) if ref else []
            counts['linked'] += int(bool(ref))
            counts['differences'] += int(bool(diff))
            counts['incomplete'] += int(bool(issues))
            if issues or diff:
                rows.append([card['id'], card['name'], (ref or {}).get('id', ''),
                             ', '.join(issues), ', '.join(diff), card['images']['small']])
    if args.csv:
        with args.csv.open('w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(['Kaart-ID', 'Naam', 'Bron-ID', 'Ontbreekt', 'Bronverschil', 'Scan'])
            writer.writerows(rows)
    print(dict(counts))
    if counts['incomplete']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
