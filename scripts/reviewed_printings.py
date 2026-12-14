"""Reviewed English numbered alternatives and source-key reconciliation."""
import hashlib
import io
import json
import re
import zipfile
from PIL import Image

SOURCE = 'https://github.com/PokemonTCG/pokemon-tcg-data/blob/90f27d0e14cefe48ccb2b8922a7a356b2fcf0072/cards/en/'
DUPLICATES = {'gym2-75','gym2-76','ex2-93','ex5-9','ex14-73','ex15-89'}
PRODUCTS = {'sv10.5b-034','sv10-096','sv03-125','hgss2-82'}


def norm(name):
    return re.sub(r'\W', '', name.casefold())


def reconcile(c):
    """Retain old keys as aliases only when the duplicate carries no extra facts."""
    seen, keep, retired = {}, [], set()
    for p in c['printings']:
        label = p['label']
        if label in seen and c['id'] in DUPLICATES:
            first = seen[label]
            ignored = {'key','images','imagePresentation','imageStatus','keyAliases'}
            facts = lambda entry: {k:v for k,v in entry.items() if k not in ignored}
            if facts(first) == facts(p) and not p['images'].get('small') and p['key'] != first['key']:
                retired.add(p['key'])
                first['keyAliases'] = sorted(set(first.get('keyAliases', [])) | {p['key']})
                continue
        seen[label] = p
        keep.append(p)
    groups = {p['label'] for p in keep if sum(q['label']==p['label'] for q in keep)>1}
    for p in keep:
        if p['label'] in groups and c['id'] in PRODUCTS:
            market = p.get('thirdParty',{}).get('cardmarket')
            suffix = 'CM '+str(market) if market else 'TCGplayer '+str(p['thirdParty']['tcgplayer'])
            if p['label']==c['baseVariant'] and p['images'].get('small')==c['images'].get('small') and p['images'].get('small'):
                c['baseVariant'] += ' · '+suffix
            p['label'] += ' · '+suffix
    c['printings'] = keep
    c['availableVariants'] = [p['label'] for p in keep]
    if c['baseVariant'] not in c['availableVariants']:
        c['baseVariant'] = next(p['label'] for p in keep if p['label'].startswith(c['baseVariant']+' · '))
    return retired


def make_card(root, z, sid, r):
    number = r['number']
    cid = sid+'-'+number
    source = SOURCE+r['id'].split('-')[0]+'.json'
    ps = []
    for kind in (['base','staff'] if r['id']=='sm9-152a' else ['base']):
        meta = r.get(kind,r)
        name = r['id']+('-staff' if kind=='staff' else '')+'.webp'
        body = z.read(name)
        digest = hashlib.sha256(body).hexdigest()
        if digest != meta['webp']:
            raise ValueError(name)
        with Image.open(io.BytesIO(body)) as im:
            im.load()
            w,h = im.size
        path = './assets/sets/'+sid+'/review-'+name
        f = root/path
        if f.exists() and f.read_bytes()!=body:
            raise ValueError(path)
        if not f.exists():
            f.write_bytes(body)
        asset = dict(path=path,sourceUrl=meta.get('url',r['images']['small']),sourceSha256=meta['sha256'],
                     sha256=digest,width=w,height=h,bytes=len(body),kind='base' if kind=='base' else 'variant',
                     identityEvidence=dict(cardId=cid,number=number,name=r['name'],language='en'))
        p = dict(key='alternate-'+kind,type='base',size='standard',label='Alternate',
                 images={'small':path},source=source,verification='identity_and_image_reviewed',
                 imageStatus='catalogue_image',imagePresentation=dict(mode='catalogue_image',referenceImage=path,simulatedEffect=False))
        if r['id']=='sm9-152a':
            p.update(stamp=['oceania-championships'],label='Oceania Championships')
        if kind=='staff':
            p['stamp'].append('staff')
            p.update(imageAsset=asset,thirdParty={'tcgplayer':211520})
            p['label']+=' · STAFF'
        else:
            base=asset
            p['_baseReference']=True
        ps.append(p)
    c = {k:r[k] for k in ('name','number','subtypes','types','rarity','attacks','abilities','weaknesses','resistances','rules') if k in r}
    c.update(id=cid,setId=sid,language='en',supertype=r['supertype'].replace('é','e'),category=r['supertype'],
             illustrator=r['artist'],images=ps[0]['images'],imageAssets={'base':base},printings=ps,
             availableVariants=[p['label'] for p in ps],baseVariant=ps[0]['label'],_schemaVersion='2.0',
             _enrichedSource=source,provenance={'primary':dict(provider='PokemonTCG',url=source,language='en',sourceId=r['id'])},
             dataQuality=dict(detailsArchived=True,baseImageArchived=True,printings=len(ps),variantImagesArchived=len(ps),
                              ordinaryReverseOverlays=0,variantImagesToResearch=0,variantDisplaysReady=len(ps),openResearch=0,notApplicable=['regulationMark']))
    if r['supertype']=='Trainer':
        c.update(trainerType=r['subtypes'][0],effect=' '.join(r['rules']))
    else:
        c.update(hp=int(r['hp']),stage=r['subtypes'][0],retreat=r.get('convertedRetreatCost',0))
        for a,b in [('nationalPokedexNumbers','dexId'),('evolvesFrom','evolveFrom'),('evolvesTo','evolveTo'),('flavorText','description')]:
            if a in r:
                c[b]=r[a]
    return c


def apply(root,write):
    data=root/'data'
    source=data/'imports/step13.json'
    if not source.exists():
        return
    rows=json.loads(source.read_text())
    grouped={}
    for r in rows:
        s,n=r['id'].split('-')
        if n!=r['number'] or not re.fullmatch(r'(SM)?[0-9]+[ab]',n):
            raise ValueError(r['id'])
        grouped.setdefault({'sm35':'sm3.5','sm75':'sm7.5'}.get(s,s),[]).append(r)
    for cid in DUPLICATES | PRODUCTS | {'sm10-182a'}:
        grouped.setdefault(cid.split('-')[0],[])
    with zipfile.ZipFile(source.with_suffix('.zip')) as z:
        for sid,records in grouped.items():
            path=data/'sets'/(sid+'.json')
            payload=json.loads(path.read_text())
            cards={c['id']:c for c in payload['cards']}
            if payload['set']['id']!=sid or len(cards)!=len(payload['cards']):
                raise ValueError(sid)
            rp=data/'research/sets'/(sid+'.json')
            work=json.loads(rp.read_text())
            for r in records:
                cid=sid+'-'+r['number']
                if norm(cards[cid[:-1]]['name'])!=norm(r['name']):
                    raise ValueError(cid)
                if cid not in cards:
                    if any(c['number']==r['number'] for c in cards.values()):
                        raise ValueError(cid)
                    cards[cid]=make_card(root,z,sid,r)
                if cards[cid]['number']!=r['number'] or norm(cards[cid]['name'])!=norm(r['name']):
                    raise ValueError(cid)
            for cid,c in cards.items():
                if sid.startswith('sm') and re.fullmatch(r'(SM)?[0-9]+[ab]',str(c['number'])) and cid[:-1] in cards:
                    parent=cards[cid[:-1]]
                    if norm(parent['name'])!=norm(c['name']):
                        raise ValueError(cid)
                    c['variantOf']=parent['id']
                    parent['numberedVariants']=sorted(set(parent.get('numberedVariants',[]))|{cid})
                if cid in DUPLICATES | PRODUCTS:
                    retired=reconcile(c)
                    if retired:
                        work['issues']=[i for i in work['issues'] if not (i.get('cardId')==cid and i.get('variantKey') in retired)]
                        q=c['dataQuality']
                        q.update(printings=len(c['printings']),variantImagesToResearch=sum(not p['images'].get('small') and p.get('imagePresentation',{}).get('mode')!='reverse_overlay' for p in c['printings']),
                                 openResearch=sum(i.get('cardId')==cid for i in work['issues']))
                    for i in work['issues']:
                        if i.get('cardId')==cid and i.get('variantKey'):
                            i['variant']=next(p['label'] for p in c['printings'] if p['key']==i['variantKey'])
            payload['cards']=list(cards.values())
            write(path,payload)
            write(rp,work)
