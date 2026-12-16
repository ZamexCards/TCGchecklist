"""Cross-check physical variants and language groups. No network or pricing changes."""
from collections import Counter
import json
from pathlib import Path

def review(root):
    read=lambda p:json.loads((root/p).read_bytes())
    en=read('search-index.json')
    physical={s['id'] for s in en['sets'] if s['game']=='pokemon-tcg'}
    lookup={};modes=Counter();unverified={};missing=[];duplicates=[]
    def record(c):
        if c['id'] in lookup:duplicates.append(c['id'])
        lookup[c['id']]=c['name']
        if not c['name'].strip() or not str(c['number']).strip() or not c['variants']:missing.append(c['id'])
    for c in en['cards']:
        if c['setId'] not in physical:continue
        record(c)
        for key,(label,mode,*_) in c['variants'].items():
            modes[mode]+=1
            if mode=='reference_only':unverified[c['id'],key]=label
    issues=read('research/open.json')['issues']
    pending={(r['cardId'],r['variantKey']):r['variant'] for r in issues if r['type']=='variant_image'}
    mismatch=[cid+' '+key for cid,key in sorted(unverified.keys()|pending.keys()) if unverified.get((cid,key))!=pending.get((cid,key))]
    for lang in ('ja','ko','zh-cn','zh-tw'):
        folder=Path(lang)/'catalogue'
        for file in read(folder/'index.json')['files']:
            for c in read(folder/file):record(c)
    seen=set();bad=[]
    groups=read('language-links.json')
    for group in groups:
        langs=set()
        for cid in group:
            lang=cid.split(':')[0] if ':' in cid else 'en'
            if len(group)<2 or lang in langs or cid not in lookup or cid in seen:bad.append(cid)
            seen.add(cid);langs.add(lang)
    return dict(cards=len(lookup),groups=len(groups),linked=len(seen),invalidLinks=bad,
        duplicates=duplicates,missingCore=missing,variantModes=dict(modes),variantMismatch=mismatch,
        bySet=dict(sorted(Counter(cid.split('-')[0] for cid,key in unverified).items())))

def stage(diff,listing,rows):
    """Report source changes for verification without changing seller records."""
    pending=set(diff['unmatchedSets'])
    missing=set(diff['unmatched'])-set(diff['duplicates'])
    diff['candidates']=[dict(id=s['id'],name=s.get('name') or s['id'])
        for s in listing if s['id'] in pending]
    diff['proposedCards']=[]
    for row in rows:
        key=row['id']
        number=str(row.get('localId') or '').strip()
        name=(row.get('name') or '').strip()
        if key in missing and number and name and key.endswith('-'+number) and key[:-len(number)-1] not in pending:
            diff['proposedCards'].append(dict(id=key,number=number,name=name))
