"""Reproduce the reviewed sets from Pokémon Korea detail pages saved as BS numbers without BS."""
from pathlib import Path
import csv,json,re,hashlib
from korean_import import find,HOST
ROOT=Path(__file__).resolve().parents[1]
# Printed count, last numbered card, last official page suffix
BATCH={'S10a':(71,99,148),'S11':(100,127,126),'S12a':(172,262,262),
       'S10b':(71,93,101),'S11a':(68,94,94),'S12':(98,125,125),
       'SM1S':(60,66,66),'SM1M':(60,66,66),'SM2K':(50,55,55),'SM2L':(50,55,55),
       'SM3H':(51,57,57),'SM12':(95,108,108),'S1W':(60,68,68),'S1H':(60,68,68),'SMP2':(24,24,45),'SM1+':(51,58,111),'SM5+':(50,56,109)}
# Verified directly on the scans, including the printed numerator and denominator.
SCANS={'S11':(101,'마폭시 V',210,'PLANETA Yamashita','SR'),
       'S12a':(173,'히스이 찌리리공',50,'HYOGONOSUKE','AR'),
       'SM2K':(14,'딜리버드',90,'sui','C')}
BASE='/public-assets/home/data/cards.image_www/data/wmimages/'
def read_set(code,folder):
    with (ROOT/'docs/fase2r/producten.csv').open() as f:
        row=next(r for r in csv.DictReader(f) if r['code']==code)
    total,last,pages=BATCH[code]
    prefix=row['paginareeks']
    sid='ko:'+code
    series='SM' if code.startswith('SM') else 'S'
    base=BASE+series+'/'+code+'/'+code+'_'
    if code=='SM1+':base=BASE+'SM/SM1%2B/SM1plus_'
    if code=='SM5+':base=BASE+'SM/SM5%2B/SM5plus_'
    cards={}
    def add(n,name,image,details):
        if not name or n in cards:raise ValueError((code,n,'name or duplicate'))
        cards[n]=dict(id=sid+'-'+n,setId=sid,number=n,name=name,image=HOST+image+'?w=400',
                      details=details,variants={'ko:reference':['Catalogus','reference_only']})
    if code in SCANS:
        number,name,hp,illustrator,rarity=SCANS[code]
        n=f'{number:03}'
        image=base+n+'.webp'
        add(n,name,image,dict(source=HOST+image+'?w=400',hp=hp,supertype='Pokemon',illustrator=illustrator,rarity=rarity))
    for i in range(1,pages+1):
        key=prefix+f'{i:03}'
        t=(folder/key).read_text()
        image=find(t,'src="([^"]+)" class="feature_image"').split('?')[0]
        if not image and code=="SM5+" and i in {79,85,88,91,96,97}:continue
        if not image and (code,i) in {('S12a',173),('SM2K',14)}:continue
        name=find(t,'class="card-hp title">(.*?)</span>')
        number=''.join(find(t,'class="p_num">([^<]+)').split())
        title=find(t,'class="search_href">(.*?)</a>')
        if '「'+row['officiële naam']+'」' not in title:raise ValueError((key,title))
        n=number.split('/')[0]
        source=HOST+'/cards/detail/BS'+key
        energy=code=='S10b' and i>=94
        if code=='SM5+' and 57<=i<=65 and not number:
            n='GRA FIR WAT LIG PSY FIG DAR MET FAI'.split()[i-57]
            if '에너지' not in name:raise ValueError((key,name))
            energy=True
        elif code=='SM1+' and i>=103 and not number:
            n='GRA FIR WAT LIG PSY FIG DAR MET FAI'.split()[i-103]
            if '에너지' not in name:raise ValueError((key,name))
            energy=True
        elif energy:
            if n not in 'GRA FIR WAT LIG PSY FIG DAR MET'.split() or '에너지' not in name:
                raise ValueError((key,n))
        elif number!=f'{n}/{total:03}' and not (code=='SM3H' and number=='013/052' and name=='바오프'):
            raise ValueError((key,number))
        if ((code=='SM5+' and i>=66 and image==base+f'{i-9-sum(x<i for x in [79,85,88,91,96,97]):03}.webp') or image==base+n+'_m.webp' or (code=='SMP2' and image==base+'mirror_'+n+'.webp')
            or (code=='SM1+' and 59<=i<=102 and image==base+f'{i:03}.webp')):
            if n not in cards or cards[n]['name']!=name or 'ko:mirror' in cards[n]['variants']:
                raise ValueError((key,'parallel'))
            variant,label=('ko:parallel','Parallel') if code in ('SM1+','SM5+') else ('ko:mirror','Mirror')
            if variant in cards[n]['variants']:raise ValueError((key,'duplicate'))
            cards[n]['variants'][variant]=[label,'reference_only']
            field=variant.split(':')[1]
            cards[n]['details'][field+'Source']=source
            cards[n]['details'][field+'Image']=HOST+image+'?w=400'
            continue
        if image!=base+(f'{i+38:03}' if code=='SM5+' and energy else f'{i:03}' if energy else '0007' if code=='SM3H' and n=='007' else n)+'.webp':raise ValueError((key,image,n))
        info=dict(source=source)
        if code=='SM5+' and 57<=i<=65 and not number:
            n='GRA FIR WAT LIG PSY FIG DAR MET FAI'.split()[i-57]
            if '에너지' not in name:raise ValueError((key,name))
            energy=True
        elif code=='SM1+' and i>=103 and not number:
            n='GRA FIR WAT LIG PSY FIG DAR MET FAI'.split()[i-103]
            if '에너지' not in name:raise ValueError((key,name))
            energy=True
        elif energy:info.update(supertype='Energy',unnumbered=True)
        hp=find(t,'class="hp_num">HP(.*?)<')
        kind=find(t,'class="pokemon-info">(.*?)</div>').split(':')[-1].strip()
        if hp.isdecimal():info.update(hp=int(hp),supertype='Pokemon')
        elif kind and not energy:info['supertype']='Energy' if '에너지' in kind else 'Trainer'
        for field,pattern in [('illustrator','class="illustrator">.*?<br ?/>(.*?)</p>'),('rarity','id="no_wrap_by_admin">([^<]+)')]:
            value=find(t,pattern)
            if value and value!='-':info[field]=value
        if code=='SM1S' and n=='032':
            add(n,name,image,info)
            cards[n]['image']=HOST+image.removesuffix('webp')+'png'
        else:add(n,name,image,info)
    if {n for n in cards if n.isdecimal()}!={f'{i:03}' for i in range(1,last+1)}:
        raise ValueError('Numbering '+code)
    if len(cards)!=last+8*(code=='S10b')+9*(code in ('SM1+','SM5+')):raise ValueError('Unexpected extras')
    meta=dict(id=sid,name=row['officiële naam'],official=code,codes=[code],game='pokemon-tcg',language='ko',
        seriesId=series,series='썬&문' if series=='SM' else '소드&실드',printedTotal=total,releaseDate=row['datum'])
    return meta,[cards[n] for n in sorted(cards)]
