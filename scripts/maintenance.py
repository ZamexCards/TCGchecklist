"""Check references and restore only pre-approved image paths."""
from collections import Counter
import concurrent.futures, datetime, json, urllib.request, urllib.parse
from pathlib import Path
from io import BytesIO
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]/'data'
HOSTS={'lastsold.com','cdn.shopify.com','tcgplayer-cdn.tcgplayer.com','assets.tcgdex.net','asia.pokemon-card.com','www.pokemon-card.com','pokemoncard.co.kr','static.tcgcollector.com','den-cards.pokellector.com','img.cardcorpus.com','cncardsupply.com','jihuanshe-r2-imagex.jihuanshe.com','test-image-2825.s3.ap-east-1.amazonaws.com'}
class Direct(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args):return None

def probe(url):
    try:
        parts=urllib.parse.urlsplit(url)
        local=parts.netloc=='zamexcards.github.io' and parts.path.startswith('/TCGchecklist/assets/reviewed-sources/')
        if parts.scheme!='https' or (parts.netloc not in HOSTS and not local):return 'onbekende bron'
        with urllib.request.build_opener(Direct).open(url,timeout=6) as response:
            # A small number of official, full-size PNGs exceed 6 MB.
            limit=10000000 if parts.netloc=='asia.pokemon-card.com' else 6000000
            buf=response.read(limit+1)
        if len(buf)>limit:return 'te groot'
        with Image.open(BytesIO(buf)) as pic:
            if pic.width*pic.height>16000000:return 'te groot'
            if min(pic.size)<80:return 'te klein'
            pic.verify()
        return 'ok'
    except Exception as exc:return str(getattr(exc,'code',type(exc).__name__))

def compare_coverage(diff,baseline,local_sets):
    # A missing source must never turn last week's entire backlog into new alerts.
    now=dict(sets=sorted(diff['unmatchedSets']),cards=sorted(diff['unmatched']),
             gaps=sorted(f'{sid}-{number:03}' for sid,numbers in diff.get('coverage',{}).get('missingNumbers',{}).items() for number in numbers))
    old=baseline if baseline is not None else now
    return now,dict(newSets=sorted(set(now['sets'])-set(old['sets'])),
                    newCards=sorted(set(now['cards'])-set(old['cards'])),
                    newGaps=sorted(set(now['gaps'])-set(old['gaps'])),
                    resolved=sorted((set(old['sets'])-set(now['sets'])) & local_sets))

def scan(report,observed=None):
    read=lambda p:json.loads(p.read_bytes())
    path=ROOT/'maintenance.json'
    previous=read(path) if path.exists() else {}
    urls={}; langs={}; restored=[]
    rules=ROOT/'approved-image-replacements.json'
    approved=read(rules) if rules.exists() else {}
    for lang in ('en','ja','ko','zh-tw','zh-cn'):
        diff=report['languages'].get(lang)
        stats=langs[lang]={'available':diff is not None}
        if diff is not None:
            for key in ('sourceReview','sourceSummary','openSets'):
                if key in diff:
                    stats[key]=diff[key]
            stats.update(candidates=diff.get('candidates',[]),proposedCards=diff.get('proposedCards',[]))
            stats.update(sets=diff['unmatchedSets'],cards=len(diff['unmatched']),differences=len(diff['changed']),gaps=diff.get('coverage',{}).get('missingNumbers',{}))
        baseline=previous.get('languages',{}).get(lang,{}).get('baseline')
        if diff is not None:
            index=read(ROOT/'search-index.json' if lang=='en' else ROOT/lang/'catalogue/index.json')
            local_sets={s['id'].split(':',1)[-1] for s in index['sets']}
            stats['baseline'],stats['changes']=compare_coverage(diff,baseline,local_sets)
        elif baseline is not None:
            stats['baseline']=baseline
        if lang=='en':continue
        folder=ROOT/lang/'catalogue'
        seen=set()
        inv=stats['inventory']=dict(total=0,noArtist=0,noRarity=0,referenceNames=0,effects=0,duplicates=0)
        for f in read(folder/'index.json')['files']:
            items=read(folder/f)
            modified=False
            for c in items:
                rule=approved.get(c['id'])
                if (rule and observed is None and c['id'] in previous.get('pending',{})
                    and all(c.get(key)==rule[key] for key in ('name','number'))
                    and c.get('image')==rule['original'] and probe(rule['replacement'])=='ok'):
                    c['image']=rule['replacement']
                    restored.append(c['id'])
                    modified=True
                d=c.get('details') or {}
                inv['total']+=1
                inv['duplicates']+=int(c['id'] in seen)
                seen.add(c['id'])
                inv['noArtist']+=int(not d.get('illustrator'))
                inv['noRarity']+=int(not d.get('rarity'))
                inv['referenceNames']+=int(d.get('nameLanguage')=='en')
                inv['effects']+=int(bool(d.get('effect') or any(a.get('effect') for k in ('attacks','abilities') for a in d.get(k) or [])))
                if c.get('image'):urls[c['id']]=c['image']
            if modified:
                dest=folder/f
                temp=dest.with_suffix('.tmp')
                temp.write_text(json.dumps(items,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf8')
                temp.replace(dest)
    keys=sorted(urls)
    if observed is None:
        start=previous.get('next',0)%max(len(keys),1)
        batch=(keys[start:]+keys[:start])[:100]
        retries=[k for k in previous.get("pending",{}) if k in urls and k not in batch][:15]
        sample=batch+retries
        with concurrent.futures.ThreadPoolExecutor(5) as pool:
            observed=dict(zip(sample,pool.map(probe,[urls[k] for k in sample])))
        cursor=(start+len(batch))%max(len(keys),1)
    else:cursor=previous.get("next",0)
    pending={k:v for k,v in previous.get('pending',{}).items() if k in urls}
    for k in restored:observed.setdefault(k,'ok')
    for k,status in observed.items():
        if status=='ok':pending.pop(k,None)
        else:
            pending.pop(k,None)
            pending[k]=status
    now=datetime.datetime.now(datetime.timezone.utc).isoformat()
    result=dict(checked=now,languages=langs,checkedImages=len(observed),next=cursor,pending=pending,restored=restored,
        statuses=dict(Counter(pending.values())),missingLogos=report.get('missingLogos',[]))
    if (ROOT/'search-index.json').exists() and (ROOT/'research/open.json').exists() and (ROOT/'language-links.json').exists():
        from catalogue_review import review
        result['review']=review(ROOT)
    path.write_text(json.dumps(result,ensure_ascii=False,separators=(',',':'))+'\n')
    print('Beeldcontrole',len(observed),'gecontroleerd,',len(pending),'opnieuw controleren')
    return result
