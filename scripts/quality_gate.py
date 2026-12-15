"""Validate the weekly snapshot. Only derived indexes and hash-proven images are repairable."""
import argparse
from collections import Counter
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import tempfile

from build_search_index import build

ROOT = Path(__file__).resolve().parents[1]
LANGS = ('ja', 'ko', 'zh-tw', 'zh-cn')


def read(path):
    return json.loads(path.read_bytes())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replace(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(raw)
    tmp = Path(f.name)
    try:
        tmp.chmod(0o644)
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def save(path, data):
    replace(path, (json.dumps(data, ensure_ascii=False, separators=(',', ':'))+'\n').encode())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify_asset(root, key, meta, repair):
    path = root/key
    require(key.startswith('./assets/') and not path.is_symlink() and
            path.resolve().is_relative_to(root.resolve()/'assets'), 'Ongeldig beeldpad '+key)
    def matches(raw):
        return len(raw) == meta['bytes'] and digest(raw) == meta['sha256']
    if path.is_file() and matches(path.read_bytes()):
        return False
    if repair:
        for ref in ('HEAD', 'HEAD^'):
            obj = subprocess.run(['git','show',ref+':'+key[2:]], cwd=root, capture_output=True)
            if obj.returncode == 0 and matches(obj.stdout):
                replace(path, obj.stdout)
                return True
    raise ValueError('Geen geverifieerd beeld beschikbaar voor '+key)


def catalogue(index, lang):
    sets = {s['id']:s for s in index['sets']}
    require(sets and len(sets)==len(index['sets']), 'Dubbele of ontbrekende sets '+lang)
    prefix = '' if lang=='en' else lang+':'
    for sid,s in sets.items():
        require(sid.startswith(prefix) and s['game'] in ('pokemon-tcg','pokemon-tcg-pocket')
                and (lang=='en' or (s['language']==lang and s['game']=='pokemon-tcg')),
                'Verkeerde settaal of spel '+sid)
    result, numbers = {}, set()
    for c in index['cards']:
        cid, sid, n = c['id'], c['setId'], str(c['number'])
        key=(sid,re.sub(r'^0+(?=[0-9])','',n).casefold())
        require(c['number'] is not None and sid in sets and cid and cid not in result and c['name'].strip() and n and
                key not in numbers and c['variants'], 'Dubbele of onvolledige kaart '+cid)
        if lang!='en':
            require(cid==sid+'-'+n and all(k.startswith(prefix) for k in c['variants']),
                    'Taal of kaartnummer wijkt af '+cid)
        numbers.add(key)
        result[cid] = [sid,n,c['name'],sets[sid]['game'],sorted(c['variants']),bool(c.get('image'))]
    require(result and len(result)==index.get('total',len(result)), 'Onjuist aantal '+lang)
    return result


def compare(before, after):
    for cid, old in before.items():
        require(cid in after, 'Kaart verdwenen '+cid)
        current=after[cid]
        require(current[:4]==old[:4], 'Kaartidentiteit gewijzigd '+cid)
        require(not old[5] or current[5], 'Basisbeeld verdwenen '+cid)
        require(set(old[4])<=set(current[4]), 'Uitvoering verdwenen '+cid)


def check_links(groups, cards):
    seen=set()
    for group in groups:
        langs=set()
        require(len(group)>1, 'Onvolledige taalgroep')
        for cid in group:
            lang=cid.partition(':')[0] if ':' in cid else 'en'
            require(cid in cards and cards[cid][3]=='pokemon-tcg' and cid not in seen
                    and lang not in langs, 'Ongeldige taalkoppeling '+cid)
            seen.add(cid)
            langs.add(lang)
    return len(seen)


def check_index(root, expected, repair):
    path=root/'data/search-index.json'
    try:
        if read(path)==expected:
            return False
    except (FileNotFoundError,ValueError):
        pass
    require(repair, 'Zoekindex wijkt af van de database')
    save(path, expected)
    require(read(path)==expected, 'Herstel zoekindex mislukt')
    return True


def inspect(root, repair, baseline, start):
    data=root/'data'
    assets=read(data/'image-assets.json')['assets']
    recovered=[key for key,meta in assets.items() if verify_asset(root,key,meta,repair)]
    index=build(root)
    cards=catalogue(index,'en')
    counts={'en':len(cards)}
    missing={}
    for lang in LANGS:
        folder=data/lang/'catalogue'
        local=read(folder/'index.json')
        require(local['language']==lang,'Onjuiste taal '+lang)
        local['cards']=[c for f in local['files'] for c in read(folder/f)]
        extra=catalogue(local,lang)
        require(not cards.keys() & extra.keys(), 'Dubbel kaart-ID over taalgrenzen')
        counts[lang]=len(extra)
        missing[lang]=sum(not c.get('image') for c in local['cards'])
        cards.update(extra)
    groups=read(data/'language-links.json')
    linked=check_links(groups,cards)
    if baseline and not start:
        previous=read(baseline)
        compare(previous['cards'],cards)
        require(previous['links']==groups,'Taalkoppelingen gewijzigd tijdens weekupdate')
    if check_index(root,index,repair):
        recovered.append('data/search-index.json')
    print('Gecontroleerd',counts,'beelden',len(assets),'hersteld',len(recovered))
    if recovered:
        print('::notice::Hersteld na verificatie: '+str(len(recovered)))
    if start:
        save(baseline,dict(cards=cards,links=groups,recovered=recovered))
        return
    if baseline:
        recovered=previous['recovered']+recovered
    if recovered and root==ROOT:
        import audit_images
        audit_images.main()
    audit=read(data/'image_audit.json')['totals']
    require(audit['cards']==counts['en'] and audit['local_cards']==counts['en'] and
            not audit['broken_logos'], 'Controle van lokale afbeeldingen mislukt')
    weekly=read(data/'weekly-review.json')
    issues=Counter(x['type'] for x in read(data/'research/open.json')['issues'])
    warnings={
        'Ontbrekende lokale logo’s':audit['sets']-audit['local_logos'],
        'Open vragen over uitvoeringsbeelden':issues['variant_image'],
        'Overige open gegevensvragen':sum(issues.values())-issues['variant_image'],
        'Aziatische kaarten zonder beeldpad':sum(missing.values()),
        'Uitgestelde sets':len(weekly['deferred']),
        'Onbereikbare talen':len(weekly['unavailable']),
        'Bronverschillen in naam of nummer':sum(len(v['changed']) for v in weekly['languages'].values()),
        'Dubbele kaart-ID’s in bronlijsten':sum(len(v['duplicates']) for v in weekly['languages'].values())
    }
    for label,count in warnings.items():
        if count:
            print(f'::warning::{label}: {count}')
    report=dict(status='waarschuwingen' if any(warnings.values()) else 'ok',
                cards=counts,physical=sum(v[3]=='pokemon-tcg' for v in cards.values()),
                pocket=sum(v[3]=='pokemon-tcg-pocket' for v in cards.values()),
                assets=len(assets),linked=linked,groups=len(groups),warnings=warnings,
                openByType=dict(issues),missingImagePaths=missing,recovered=recovered)
    target=data/'quality-report.json'
    if repair:
        save(target,report)
    lines=['## Kwaliteitscontrole',f"{len(cards)} kaartrecords, {len(assets)} bestanden, {len(recovered)} hersteld.",'']
    lines.extend(f'- {label} — {n}' for label,n in warnings.items())
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f:
            print('\n'.join(lines),file=f)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--repair',action='store_true')
    parser.add_argument('--baseline',type=Path)
    parser.add_argument('--start',action='store_true')
    args=parser.parse_args()
    if args.start and not args.baseline:
        parser.error('--start requires --baseline')
    try:
        inspect(ROOT,args.repair,args.baseline,args.start)
    except Exception as exc:
        print('::error::Kwaliteitscontrole gestopt: '+str(exc).replace('\n',' ')[:300])
        raise
