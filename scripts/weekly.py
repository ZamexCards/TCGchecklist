"""Incremental catalogue intake. Existing reviewed records are immutable here."""
from collections import Counter
from pathlib import Path
from urllib.parse import quote
import concurrent.futures
import urllib.error
import os
import csv
from catalogue_gaps import audit

import enrich_catalogue as archive
import update_data as api

ROOT = Path(__file__).resolve().parents[1]
LANGS = ('en', 'ja', 'ko', 'zh-tw', 'zh-cn')
DATA = ROOT / 'data'


def source(lang, kind):
    items = api.fetch(f'https://api.tcgdex.net/v2/{lang}/{kind}', attempts=3)
    if not isinstance(items, list) or not items or any(
        not isinstance(row, dict) or not row.get('id') or not row.get('name') for row in items
    ):
        raise ValueError(f'Invalid {lang} {kind} list')
    return items


def compare(rows, existing, lang=None):
    counts = Counter(c['id'] for c in rows)
    local = {c['id'].split(':', 1)[-1]: c for c in existing}
    report = dict(sourceCount=len(rows), localCount=len(local),
                duplicates=sorted(k for k, n in counts.items() if n > 1),
                unmatched=sorted(counts.keys() - local.keys()),
                localOnly=sorted(local.keys() - counts.keys()),
                changed=sorted(c['id'] for c in rows if c['id'] in local and
                               (c['name'] != local[c['id']]['name'] or
                                str(c['localId']) != str(local[c['id']]['number']))))
    report['reviewedDifferences'] = []
    if lang in ('en','ja','ko','zh-cn') and report['changed']:
        with (ROOT/'docs/fase2a/42-controle.csv').open(encoding='utf8') as f:
            approved = {tuple(r[:6]) for r in csv.reader(f) if len(r)==7 and r[-1]}
        reviewed = sorted(c['id'] for c in rows if c['id'] in report['changed']
                          and counts[c['id']] == 1 and
                          (lang,c['id'],c['name'],str(c['localId']),local[c['id']]['name'],
                           str(local[c['id']]['number'])) in approved)
        report['reviewedDifferences'] = reviewed
        report['changed'] = sorted(set(report['changed']) - set(reviewed))
    return report


def check_snapshot(rows, known):
    if len(known.intersection(c['id'] for c in rows)) < len(known) * .9:
        raise ValueError('English source incomplete, no publication')
    if len({c['id'] for c in rows}) != len(rows):
        raise ValueError('Duplicate English ID')


def prepare(card, info):
    sid = info['id']
    result, issues = archive.process_card(api.card_summary(card), info, {}, '')
    if not (result.get('supertype') and result.get('dataQuality', {}).get('detailsArchived') and
            result['dataQuality'].get('baseImageArchived') and result.get('printings') and
            result['id'] == card['id'] and result['setId'] == sid and
            result['name'] == card['name'] and result['number'] == card['localId']):
        raise ValueError('Incomplete card or artwork')
    return result, issues


def candidates(sid, incoming, current, excluded):
    old = {c['id'] for c in current}
    numbers = {archive.num(c['number']).casefold() for c in current}
    pending = []
    for c in incoming:
        if c['id'] in old or c['id'] in excluded:
            continue
        n = str(c['localId'])
        key = archive.num(n).casefold()
        if not c['localId'] or c['id'] != sid + '-' + n or key in numbers:
            raise ValueError('Conflicting card number or ID')
        numbers.add(key)
        pending.append(c)
    return pending


def append_set(item, previous, incoming, excluded):
    sid = archive.safe(item['id'])
    path = DATA / 'sets' / (sid + '.json')
    detail = api.fetch(api.BASE + '/sets/' + quote(sid, safe=''))
    if detail.get('id') != sid or detail.get('name') != item['name']:
        raise ValueError('Set identity mismatch')
    if previous:
        payload = archive.read(path)
        if payload['set']['id'] != sid:
            raise ValueError('Local set mismatch')
    else:
        if path.exists() or not (detail.get('serie') or {}).get('id'):
            raise ValueError('Unknown series or existing file')
        info = api.set_info(item, detail)
        info.update(language='en', seriesId=detail['serie']['id'],
                    game='pokemon-tcg-pocket' if 'Pocket' in info['series'] else 'pokemon-tcg',
                    sourceMetadata={k:v for k,v in detail.items() if k != 'cards'})
        payload = dict(set=info, cards=[], language='en', schemaVersion=archive.SCHEMA)
    pending = candidates(sid, incoming, payload['cards'], excluded)
    by_id = {c['id']:c for c in detail['cards']}
    if not pending or len(by_id) != len(detail['cards']) or any(by_id.get(c['id']) != c for c in pending):
        raise ValueError('Set and card lists disagree')
    if not previous and (set(by_id) - excluded != {c['id'] for c in pending}
                         or len(by_id) < (detail.get('cardCount',{}).get('total') or 0)):
        raise ValueError('Incomplete new set')
    rp = DATA / 'research' / 'sets' / (sid + '.json')
    research = archive.read(rp) if rp.exists() else dict(setId=sid, issues=[])
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        for record, issues in pool.map(lambda c:prepare(c, payload['set']), pending):
            payload['cards'].append(record)
            research['issues'].extend(issues)
    payload['updated'] = research['checked'] = archive.now()
    payload['set']['total'] = max(payload['set'].get('total') or 0, len(payload['cards']))
    archive.write(path, payload)
    archive.write(rp, research)
    return payload['set']


def review_tw_matches(diff, rows, taiwan):
    # Only an exact, previously reviewed identity can leave the pending queue.
    with (ROOT/'docs/fase2fb/taiwan.csv').open(encoding='utf8') as f:
        approved = {(r['bron-ID'], r['nummer'], r['naam']) for r in csv.DictReader(f)}
    local = {(c['id'].removeprefix('zh-tw:'), c['number'], c['name']) for c in taiwan}
    pending = set(diff['unmatched']) - set(diff['duplicates'])
    allowed = approved & local
    matches = {r['id'] for r in rows if r['id'] in pending and
               (r['id'], str(r['localId']), r['name']) in allowed}
    diff['taiwanMatches'] = sorted(matches)
    diff['unmatched'] = sorted(set(diff['unmatched']) - matches)


def run(fetch=source):
    report = {'logos':[], 'languages':{}, 'added':[], 'deferred':{}, 'unavailable':[]}
    index = archive.read(DATA/'search-index.json')
    manifest = archive.read(DATA/'sets.json')
    sets = {s['id']:s for s in manifest['sets']}
    excluded = set(archive.read(DATA/'catalogue-overrides.json')['excludedFromEnglish'])
    for lang in LANGS:
        try:
            rows = fetch(lang,'cards')
            listing = fetch(lang,'sets')
        except (OSError,ValueError,TimeoutError):
            if lang == 'en':
                raise
            report['unavailable'].append(lang)
            continue
        local = index
        if lang != 'en':
            folder = DATA/lang/'catalogue'
            local = archive.read(folder/'index.json')
            local['cards'] = [c for f in local['files'] for c in archive.read(folder/f)]
        diff = compare(rows,local["cards"],lang)
        if lang in ("ja","ko","zh-tw","zh-cn"):
            diff["coverage"] = audit(local)
        if lang == 'zh-cn':
            folder = DATA/'zh-tw'/'catalogue'
            tw = archive.read(folder/'index.json')
            review_tw_matches(diff, rows, [c for f in tw['files'] for c in archive.read(folder/f)])
        report['languages'][lang] = diff
        diff['sourceSets'] = len(listing)
        diff['unmatchedSets'] = sorted({s['id'] for s in listing} -
                                       {s['id'].split(':',1)[-1] for s in local['sets']})
        from catalogue_review import stage
        stage(diff,listing,rows)
        from source_review import classify
        classify(lang, diff, listing, rows, local["cards"])
        if lang != 'en':
            continue
        check_snapshot(rows, {c['id'] for c in index['cards']})
        check_snapshot(listing, set(sets))
        new = set(diff['unmatched']) - excluded
        grouped = {}
        for c in rows:
            if c['id'] in new:
                grouped.setdefault(c['id'].rsplit('-',1)[0],[]).append(c)
        available = {s['id']:s for s in listing}
        for sid, cards in grouped.items():
            try:
                sets[sid] = append_set(available[sid],sets.get(sid),cards,excluded)
                report['added'].extend(c['id'] for c in cards)
            except (KeyError,ValueError,TimeoutError,ConnectionError,urllib.error.URLError) as e:
                report['deferred'][sid] = str(e)[:160]
        for sid, info in sets.items():
            logo = available.get(sid, {}).get('logo')
            current = info.get('images', {}).get('logo', '')
            if not logo or not logo.startswith('https://assets.tcgdex.net/') or current.startswith('./assets/'):
                continue
            asset = archive.archive(api.logo_url(logo), sid, 'logo-archived.webp',
                                    'logo', {'setId':sid,'kind':'logo','language':'en'})
            if asset and not asset.get('error'):
                path = DATA/'sets'/(sid+'.json')
                payload = archive.read(path)
                info.setdefault('images', {})['logo'] = asset['path']
                info.setdefault('imageAssets', {})['logo'] = asset
                payload['set'] = info
                archive.write(path,payload)
                report['logos'].append(sid)
    if report['added'] or report['logos']:
        manifest.update(sets=sorted(sets.values(),key=lambda s:s.get('releaseDate') or '',reverse=True),
                        updated=archive.now())
        archive.write(DATA/'sets.json',manifest)
    report['missingLogos'] = sorted(s for s,v in sets.items() if not v.get('images',{}).get('logo','').startswith('./assets/'))
    if fetch is source:
        import maintenance
        maintenance.scan(report)
    archive.write(DATA/'weekly-review.json',report)
    if os.getenv('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'],'a') as f:
            print('added=' + str(len(report['added']) + len(report['logos'])), file=f)
    lines = ['## Weekcontrole',f"Nieuwe Engelse kaarten toegevoegd: {len(report['added'])}",
             'Taal | Bronkaarten | Lokaal vóór verwerking | Alleen in bron | Open verschillen | Gecontroleerd',
             '---|---:|---:|---:|---:|---:']
    for lang,d in report['languages'].items():
        lines.append(f"{lang} | {d['sourceCount']} | {d['localCount']} | {len(d['unmatched'])} | {len(d['changed'])} | {len(d['reviewedDifferences'])}")
    for lang, stats in report['languages'].items():
        if 'coverage' in stats:
            coverage=stats['coverage']
            lines.append(f"\n{lang} · {len(coverage['missingNumbers'])} sets met mogelijke nummergaten · {coverage['withoutImage']} zonder beeldadres")
    for lang,stats in report['languages'].items():
        if stats['unmatchedSets']:
            lines.append(f"\n{lang} · {len(stats['unmatchedSets'])} broncodes, {len(stats['openSets'])} te beoordelen. Zie data/maintenance.json.")
    if 'zh-cn' in report['languages']:
        lines.append(f"\nExacte eerder beoordeelde Taiwan-overeenkomsten: {len(report['languages']['zh-cn']['taiwanMatches'])}")
    for key in ('unavailable','deferred','missingLogos'):
        if report[key]:
            lines.append(f"::warning::{key}: {len(report[key])}. Zie data/weekly-review.json")
    print('\n'.join(lines))
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f:
            print('\n'.join(lines),file=f)
    return report


if __name__ == '__main__':
    run()
