"""Publish reviewed set marks and dates without adding cardless sets to the checklist."""
import hashlib
import io
import json
import re
import zipfile
from datetime import date
from PIL import Image


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def restore(root, pack, sid, spec):
    rel = spec['path']
    if not re.fullmatch(r'\./assets/sets/' + re.escape(sid) + r'/(logo|symbol)-reviewed\.(png|webp|avif|jpeg)', rel):
        raise ValueError('Invalid set asset path')
    path = (root / rel).resolve()
    if not path.is_relative_to((root / 'assets/sets').resolve()):
        raise ValueError('Unexpected set asset location')
    digest = spec['sha256']
    raw = pack.read(digest)
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError('Changed source for ' + sid)
    with Image.open(io.BytesIO(raw)) as im:
        im.load()
        if im.size != (spec['width'], spec['height']) or not im.getbbox():
            raise ValueError('Invalid set artwork for ' + sid)
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError('Preserve replacement artwork for ' + sid)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)


def review(info, rule):
    sid = info['id']
    if info['name'] != rule['name'] or info.get('language', 'en') != 'en':
        raise ValueError('Set identity changed: ' + sid)
    if info.get('releaseDate') not in (rule['releaseDate'], rule.get('previousDate')):
        raise ValueError('Review new release date for ' + sid)
    date.fromisoformat(rule['releaseDate'])
    info['releaseDate'] = rule['releaseDate']
    images = info.setdefault('images', {})
    for kind, asset in rule['assets'].items():
        old = images.get(kind)
        if old and old not in (asset.get('previous'), asset['path']):
            raise ValueError('Review alternate artwork for ' + sid)
        images[kind] = asset['path']
    info['setReview'] = {
        'dateSource': rule['dateSource'], 'datePrecision': rule.get('precision', 'day'),
        'logoKind': rule.get('logoKind', 'logo'),
        'symbolStatus': rule.get('symbolStatus', 'archived'),
        'sources': {k: v['source'] for k, v in rule['assets'].items()}}


def clear_recovered(data, payload, evidence, write):
    sid = payload['set']['id']
    path = data / 'research/sets' / (sid + '.json')
    job = read(path)
    if (evidence['id'] != sid or evidence['name'] != payload['set']['name'] or
            evidence['date'] != payload['set']['releaseDate'] or
            evidence['total'] != len(payload['cards']) or
            evidence['ids'] != sorted(c['id'] for c in payload['cards'])):
        return
    keep = [x for x in job['issues'] if not (
        x['type'] == 'set_metadata' and x['setId'] == sid and
        x.get('source') == 'https://api.tcgdex.net/v2/en/sets/' + sid and
        x.get('reason') == 'HTTP Error 503: Service Unavailable' and
        job['checked'].startswith('2026-11-16'))]
    if len(keep) != len(job['issues']):
        job['issues'] = keep
        write(path, job)


def apply(root, manifest, write):
    data = root / 'data'
    source = data / 'imports/step12.json'
    if not source.exists():
        return []
    rules = read(source)
    sets = {v['id']: v for v in manifest['sets']}
    codes = {v['id']: v['codes'] for v in read(data / 'set-search-codes.json')['sets']}
    counts = {}
    additional = []
    with zipfile.ZipFile(source.with_suffix('.zip')) as pack:
        for sid, rule in rules.items():
            if rule.get('metadataOnly') and sid in sets:
                continue
            for spec in rule['assets'].values():
                restore(root, pack, sid, spec)
            if rule.get('metadataOnly'):
                item = dict(id=sid, name=rule['name'], series=rule['series'], language='en',
                            game=rule['game'], releaseDate=rule['releaseDate'])
                review(item, rule)
                additional.append(item)
                continue
            path = data / 'sets' / (sid + '.json')
            payload = read(path)
            if payload['set']['id'] != sid:
                raise ValueError('Wrong set payload')
            counts[sid] = len(payload['cards'])
            review(sets[sid], rule)
            review(payload['set'], rule)
            if 'recovered' in rule:
                clear_recovered(data, payload, rule['recovered'], write)
            write(path, payload)
    write(data / 'sets.json', manifest)
    entries = []
    for item in [*sets.values(), *additional]:
        sid = item['id']
        record = {k: item.get(k) for k in ('id', 'name', 'series', 'releaseDate', 'images', 'game', 'setReview')}
        if sid in sets and sid not in counts:
            counts[sid] = len(read(data / 'sets' / (sid + '.json'))['cards'])
        record.update(codes=codes.get(sid, [sid]), cardsAvailable=sid in sets,
                      storedCards=counts.get(sid))
        entries.append(record)
    entries.sort(key=lambda s: s['releaseDate'] or '', reverse=True)
    write(data / 'set-catalogue.json', {'language':'en', 'sets':entries})
    return additional
