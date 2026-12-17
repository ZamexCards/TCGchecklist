"""Read Korean sets whose detail-page sequence can include parallel prints."""
from korean_import import find, HOST, fetch
from datetime import date

# product, page prefix, printed, last, pages, image directory, title
PRODUCTS={
    "S9a":(417,2022004,67,93,138,"S9a","배틀리전"),
    "S10D":(430,2022007,67,88,88,"S10","타임게이저"),
    "S10P":(429,2022008,67,88,88,"S10","스페이스 저글러"),
}

def prepare(code, reader=fetch):
    product,prefix,total,last,pages,folder,title=PRODUCTS[code]
    page=reader('/card/'+str(product))
    release=date.fromisoformat(find(page,r'<b>발매일</b>\s*([0-9-]+)'))
    if title not in page:
        raise ValueError('Product title mismatch')
    cards={}
    for i in range(1,pages+1):
        path=f'/cards/detail/BS{prefix}{i:03}'
        text=reader(path)
        printed=find(text,'class="p_num">([^<]+)')
        n=printed.split('/')[0]
        image=find(text,'src="([^"]+)" class="feature_image"').split('?')[0]
        name=find(text,'class="card-hp title">(.*?)</span>')
        base=f'/public-assets/home/data/cards.image_www/data/wmimages/S/{folder}/{code}_{n}'
        if not (name and printed==f'{n}/{total:03}' and '「'+title+'」' in find(text,'class="search_href">(.*?)</a>')):
            raise ValueError('Invalid card '+path)
        if image==base+'_m.webp':
            if n not in cards or cards[n]['name']!=name or 'ko:mirror' in cards[n]['variants']:
                raise ValueError('Unmatched parallel '+path)
            cards[n]['variants']['ko:mirror']=['Mirror','reference_only']
            cards[n]['details']['mirrorSource']=HOST+path
            cards[n]['details']['mirrorImage']=HOST+image+'?w=400'
            continue
        if n!=f'{len(cards)+1:03}' or image!=base+'.webp':
            raise ValueError('Image or number mismatch '+path)
        info=dict(source=HOST+path)
        hp=find(text,'class="hp_num">HP(.*?)<')
        kind=find(text,'class="pokemon-info">(.*?)</div>').split(':')[-1].strip()
        if hp.isdecimal():
            info.update(hp=int(hp),supertype='Pokemon')
        elif kind:
            info['supertype']='Energy' if '에너지' in kind else 'Trainer'
        for key,pattern in [('illustrator','class="illustrator">.*?<br ?/>(.*?)</p>'),('rarity','id="no_wrap_by_admin">([^<]+)')]:
            value=find(text,pattern)
            if value and value!='-':
                info[key]=value
        cards[n]=dict(id=f'ko:{code}-{n}',setId='ko:'+code,number=n,name=name,
            image=HOST+image+'?w=400',details=info,variants={'ko:reference':['Catalogus','reference_only']})
    if len(cards)!=last:
        raise ValueError('Incomplete series')
    return dict(code=code,name=title,date=release.isoformat(),printedTotal=total,cards=list(cards.values()))
