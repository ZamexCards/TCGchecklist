"""Prepare verified Korean expansion chunks without overwriting existing sets."""
import argparse, html, json, re, urllib.request
from pathlib import Path
from datetime import date

# product number, card-page prefix, printed total, final numbered card
SETS={'S9':(407,2022002,100,127),'SV8':(675,2024017,106,138),'SV8a':(708,2024019,187,237),'SV10':(785,2025006,98,132),'SV11B':(797,2025007,86,174),'SV11W':(796,2025008,86,174),'SV4a':(601,2024001,190,360),'SV6a':(650,2024011,64,94),'SV7':(659,2024012,102,135),'SV7a':(668,2024016,64,94),'SV2a':(551,2023014,165,210),'SV3':(558,2023015,108,141),'SV1a':(536,2023010,73,103),'SV2P':(546,2023011,71,99),'SV2D':(545,2023012,71,99)}
HOST='https://pokemoncard.co.kr'

def clean(text):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', text)).split())

def find(text, pattern):
    m=re.search(pattern,text,re.S)
    return clean(m[1]) if m else ''

def fetch(path):
    with urllib.request.urlopen(HOST+path,timeout=25) as response:
        return response.read(2000000).decode('utf-8')

def read_card(code,number,total,title,source,s):
    printed=find(s,'class="p_num">([^<]+)')
    image=find(s,'src="([^"]+)" class="feature_image"')
    family='S' if code=='S9' else 'SV'
    expected=f'/public-assets/home/data/cards.image_www/data/wmimages/{family}/{code}/{code}_{number}.webp'
    name=find(s,'class="card-hp title">(.*?)</span>')
    if (not name or printed!=f'{number}/{total:03}' or image.split('?')[0]!=expected
        or '「'+title+'」' not in find(s,'class="search_href">(.*?)</a>')):
        raise ValueError(f'Unexpected set, number, name or scan at {source}')
    hp=find(s,'class="hp_num">HP(.*?)<')
    kind=find(s,'class="pokemon-info">(.*?)</div>').split(':')[-1].strip()
    d=dict(source=source,supertype='Pokemon' if hp else 'Energy' if '에너지' in kind else 'Trainer' if kind else 'Kaart')
    if hp.isdecimal():d['hp']=int(hp)
    for field,pattern in [('illustrator','class="illustrator">.*?<br ?/>(.*?)</p>'),('rarity','id="no_wrap_by_admin">([^<]+)')]:
        value=find(s,pattern)
        if value:d[field]=value
    for part in s.split('<div class="ability ')[1:]:
        text=part.split('</p>')[0]
        attack=find(text,'class="skil_name">(.*?)</span>')
        damage=find(text,'class="plus">(.*?)</span>')
        effect=clean(re.sub('<img [^>]*title="([^"]*)"[^>]*>',r' [\1] ',text.split('<p>')[-1])) if '<p>' in text else ''
        if attack:
            item={'name':attack}
            if damage:item['damage']=damage
            if effect:item['effect']=effect
            d.setdefault('abilities' if '특성' in text else 'attacks',[]).append(item)
        elif not hp and effect and '룰' not in text:d.setdefault('effect',effect)
    return dict(id=f'ko:{code}-{number}',setId='ko:'+code,number=number,name=name,image=HOST+expected+'?w=400',
                details=d,variants={'ko:reference':['Catalogus','reference_only']})

def prepare(code,reader=fetch):
    product,prefix,total,last=SETS[code]
    page=reader('/card/'+str(product))
    release=date.fromisoformat(find(page,r'<b>발매일</b>\s*([0-9-]+)'))
    cards=[]
    for i in range(1,last+1):
        n=f'{i:03}'
        path=f'/cards/detail/BS{prefix}{n}'
        text=reader(path)
        if not cards:
            title=find(find(text,'class="search_href">(.*?)</a>'),'「([^」]+)」')
            if not title or title not in page:raise ValueError('Product mismatch')
        cards.append(read_card(code,n,total,title,HOST+path,text))
    return dict(code=code,name=title,date=release.isoformat(),printedTotal=total,cards=cards)

def install(payload,folder):
    """Append a complete chunk locally. Publish after reviewing the diff."""
    index_path=folder/'index.json'
    index=json.loads(index_path.read_bytes())
    code=payload['code']
    sid='ko:'+code
    records=payload['cards']
    if index['language']!='ko' or len(records)!=SETS[code][3]:
        raise ValueError('Wrong language or incomplete set')
    if any(c['setId']!=sid or c['id']!=f'{sid}-{i:03}' for i,c in enumerate(records,1)):
        raise ValueError('Unexpected card order')
    if any(s['id']==sid for s in index['sets']):
        old=[c for f in index['files'] for c in json.loads((folder/f).read_bytes()) if c['setId']==sid]
        if old!=records:raise ValueError('Existing set differs, review manually')
        return False
    family='S' if code=='S9' else 'SV'
    series='소드&실드' if family=='S' else next(s['series'] for s in index['sets'] if s['seriesId']=='SV')
    index['sets'].append(dict(id=sid,name=payload['name'],official=code,codes=[code],
        game='pokemon-tcg',language='ko',seriesId=family,series=series,printedTotal=payload['printedTotal']))
    file=code+'.json'
    if file in index['files']:raise ValueError('File already indexed')
    index['files'].append(file)
    index['total']+=len(records)
    encode=lambda obj:json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n'
    with (folder/file).open('x',encoding='utf8') as f:f.write(encode(records))
    temp=index_path.with_suffix('.tmp')
    temp.write_text(encode(index),encoding='utf8')
    temp.replace(index_path)
    return True

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('code',choices=SETS)
    parser.add_argument('output',type=Path)
    parser.add_argument('--install',action='store_true',help='Append to a local Korean catalogue folder instead of writing a review file')
    args=parser.parse_args()
    payload=prepare(args.code)
    if args.install:install(payload,args.output)
    else:
        with args.output.open('x',encoding='utf8') as f:json.dump(payload,f,ensure_ascii=False)
