"""Publish a cumulative, checked update relative to the installed 2Q catalogue."""
import hashlib, gzip, json, os, time
from pathlib import Path
from collections import Counter

DATA=Path(__file__).resolve().parents[1]/'data'
LANGS=('en','ja','ko','zh-cn','zh-tw')
def read(p):return json.loads(p.read_bytes())
def encode(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def digest(x):return hashlib.sha256(encode(x).encode()).hexdigest()[:24]
def require(test,reason):
    if not test:raise ValueError(reason)
def inventory(root):
    sets={};cards={}
    for lang in LANGS:
        folder=root/lang/'catalogue'
        data=read(root/'search-index.json' if lang=='en' else folder/'index.json')
        for s in data['sets']:
            if s['game']!='pokemon-tcg':continue
            if lang=='en':s.setdefault('language','en')
            require(s['id'] not in sets and s['language']==lang,'Duplicate or mixed set')
            sets[s['id']]=s
        items=data['cards'] if lang=='en' else [c for f in data['files']for c in read(folder/f)]
        if lang!='en':require(len(items)==data['total'],'Incomplete chunk')
        for c in items:
            if lang=='en' and c['setId'] not in sets:continue
            require(c['id'] not in cards and sets[c['setId']]['language']==lang and c['variants'] and c['name'].strip() and str(c['number']).strip(),'Invalid card')
            cards[c['id']]=c
    # Reviewed oversized printings are additive to the regenerated English index.
    jumbo=root/'imports/jumbo-2w.json'
    if jumbo.exists():
        for cid,(key,label,image) in read(jumbo).items():
            c=cards[cid]
            require(sets[c['setId']]['language']=='en' and key.startswith('jumbo-archive-')
                    and label.startswith('Jumbo · ') and image.startswith(('https://chonky.cards/preview/assets/cards/','https://tcgplayer-cdn.tcgplayer.com/product/')),
                    'Invalid Jumbo evidence '+cid)
            value=[label,'catalogue_image',image]
            require(c['variants'].get(key,value)==value,'Changed Jumbo variant '+cid)
            c['variants'][key]=value
        for cid in ('smp-SM170','g1-63','miscp-001'):
            details=cards[cid].setdefault('details',{})
            if not details.get('illustrator'):
                details['illustratorStatus']='Gecontroleerd, maker onbekend'
    return sets,cards

def freeze(root,menu):
    # Only called when preparing a new embedded webshop version.
    sets,cards=inventory(root)
    art={s['id']:[s.get('date',''),bool(s.get('logo')),bool(g.get('logo'))] for groups in menu.values() for g in groups for s in g['sets']}
    require(art.keys()==sets.keys(),'Incomplete menu')
    meta=dict(sets={k:digest(v)for k,v in sets.items()},cards={k:digest(v)for k,v in cards.items()},
              art=art,links=digest(read(root/'language-links.json')))
    (root/'shop-base-2q1.gz').write_bytes(gzip.compress(encode(meta).encode(),mtime=0))

def build(root=DATA):
    base=json.loads(gzip.decompress((root/'shop-base-2q1.gz').read_bytes()))
    sets,cards=inventory(root)
    require(base['sets'].keys()<=sets.keys() and base['cards'].keys()<=cards.keys(),'Missing baseline rows')
    links=read(root/'language-links.json')
    linked=set()
    for group in links:
        require(len(group)>1 and len({sets[cards[i]['setId']]['language']for i in group})==len(group) and not linked.intersection(group),'Invalid translation group')
        linked.update(group)
    extra=read(root/'shop-art.json') if (root/'shop-art.json').exists() else {}
    en={s['id']:s for s in read(root/'sets.json')['sets']}
    totals={};changed=set();delta=[]
    # Keep previously published patches. A new menu logo or alias does not
    # require sending every unchanged base card from that set again.
    path=root/'shop-sync.json'
    previous_ids=set()
    if path.exists():
        envelope=read(path)
        require(hashlib.sha256(envelope['content'].encode()).hexdigest()==envelope['sha256'],'Damaged previous shop release')
        old=json.loads(envelope['content'])
        previous_ids={c['id'] for c in old['cards']}
    # A new set in an existing series shares its menu artwork.
    series_art={(sets[sid]['language'],sets[sid]['seriesId']) for sid,info in base['art'].items() if info[2]}
    for sid,s in sets.items():
        date,logo,seriesLogo=base['art'].get(sid,['',False,(s['language'],s['seriesId']) in series_art])
        metadata=extra.get(sid,{})
        if digest(s)!=base['sets'].get(sid) or metadata:
            changed.add(sid)
        totals[sid]=dict(id=sid,language=s['language'],name=s['name'],code=s.get('official') or sid,
            series=s['series'],seriesId=s['seriesId'],logo=bool(logo or metadata.get('logo')),seriesLogo=seriesLogo,
            total=0,missing=0,unlinked=0,unknown=0,open=0,overlay=0)
    for cid,c in cards.items():
        row=totals[c['setId']];row['total']+=1
        row['missing']+=int(not c.get('image'));row['unlinked']+=int(cid not in linked)
        row['unknown']+=int((c.get('details') or {}).get('nameLanguage')=='en')
        for label,mode,*_ in c['variants'].values():
            require(label and mode in ('reference_only','reverse_overlay','catalogue_image'),'Invalid printing')
            row['open']+=int(mode=='reference_only' and row['language']=='en')
            row['overlay']+=int(mode=='reverse_overlay')
        if cid in previous_ids or base['cards'].get(cid)!=digest(c):
            require(cid==c['setId']+'-'+str(c['number']),'Ambiguous changed ID '+cid)
            delta.append(c)
    patches=[]
    for sid in sorted(changed):
        s=dict(sets[sid]);metadata=extra.get(sid,{})
        origin=en.get(sid,{})
        s['date']=metadata.get('date') or origin.get('releaseDate') or s.get('releaseDate','')
        s['logo']=metadata.get('logo','')
        logo=origin.get('images',{}).get('logo','')
        if logo.startswith('./assets/sets/'):
            s['logo']='https://zamexcards.github.io/TCGchecklist/'+logo[2:];totals[sid]['logo']=True
        patches.append(s)
    require(all(r['total'] for r in totals.values()),'Empty set')
    packet=dict(base='2q1',version=int(time.time()*1000),total=len(cards),cards=delta,sets=patches,coverage=list(totals.values()))
    if digest(links)!=base['links'] or any(c['id'] in linked for c in delta):
        def row(i):
            c=cards[i];s=sets[c['setId']]
            return [i,c['name'],s.get('official')or s['id'],c['number']]
        packet['links']=[[row(i)for i in group]for group in links]
    if path.exists():
        require(old['base']==packet['base'],'Unexpected catalogue baseline')
        for previous in old['cards']:
            current=cards.get(previous['id'])
            require(current and current['setId']==previous['setId'] and str(current['number'])==str(previous['number']),'Changed card identity')
            require(previous['variants'].keys()<=current['variants'].keys(),'Disappearing printing')
            for key,printing in previous['variants'].items():
                if printing[1]=='catalogue_image' and len(printing)>2 and printing[2]:
                    replacement=current['variants'][key]
                    require(replacement[1]=='catalogue_image' and len(replacement)>2 and replacement[2] and replacement[2]!=current.get('image'),'Disappearing variant image '+previous['id'])
            require(not previous.get('image') or current.get('image'),'Disappearing image')
        require(old['version']<packet['version'] and old['total']<=len(cards),'Reject stale or shrinking snapshot')
        require({c['id'] for c in old['cards']}<=cards.keys(),'Disappearing card')
    content=encode(packet)
    text=encode(dict(content=content,sha256=hashlib.sha256(content.encode()).hexdigest()))
    print('release bytes',len(text.encode()),'cards',len(delta))
    require(len(text.encode())<=14000000,'Rebuild embedded catalogue before publishing')
    tmp=path.with_suffix('.tmp');tmp.write_text(text);os.replace(tmp,path)
    if root==DATA:
        from catalogue_followup import followup
        followup(root,sets,cards,packet['coverage'])
    print('Shop sync',packet['version'],len(cards),'cards,',len(delta),'changed,',len(patches),'sets')
    return packet
if __name__=='__main__':build()
