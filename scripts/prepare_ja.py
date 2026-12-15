"""Build an isolated review sample from TCGdex Japanese source lists. No sales import."""
from pathlib import Path
import csv
import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://api.tcgdex.net/v2/ja/'
ROOT = Path(__file__).resolve().parents[1]


def download(cache):
    def get(path):
        with urllib.request.urlopen(BASE+path, timeout=30) as r:
            return json.load(r)
    (cache/'details').mkdir(parents=True, exist_ok=True)
    for name in ('sets','cards'):
        (cache/name).write_text(json.dumps(get(name),ensure_ascii=False))
    def get_set(item):
        sid = item['id']
        assert re.fullmatch(r'[A-Za-z0-9.+-]+',sid)
        target = cache/'details'/sid
        target.unlink(missing_ok=True)
        try:
            target.write_text(json.dumps(get('sets/'+sid.replace('+','%2B')), ensure_ascii=False))
        except OSError as err:
            print(sid,err)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(get_set,json.loads((cache/'sets').read_bytes())))


def review(cache):
    raw = json.loads((cache/'cards').read_bytes())
    cards = {c['id']:c for c in raw}
    assert len(cards)==len(raw)
    sets = json.loads((cache/'sets').read_bytes())
    assert len(sets)==len({s['id'] for s in sets})
    output = ROOT/'data/ja/review'
    output.mkdir(parents=True,exist_ok=True)
    summary = []
    audit = []
    for s in sorted(sets,key=lambda s:s['id']):
        sid = s['id']
        f = cache/'details'/sid
        detail = json.loads(f.read_bytes()) if f.exists() else {}
        rows = detail.get('cards',[])
        total = s['cardCount']['total']
        reasons = []
        if not detail or detail.get('id')!=sid or detail.get('name')!=s['name']:
            reasons.append('setidentiteit')
        if not rows or len(rows)!=total or len({c['localId'] for c in rows})!=total:
            reasons.append('aantal of nummers')
        if sid.startswith('CS') or not re.fullmatch(r'SV?[0-9A-Za-z]+',sid):
            reasons.append('buiten proefselectie')
        selected = []
        for c in rows:
            cid, num = c['id'], c['localId']
            other = cards.get(cid,{})
            if cid!=sid+'-'+num or any(c.get(k)!=other.get(k) for k in ('name','localId','image')):
                reasons.append('afwijkende kaart')
                continue
            image=c.get('image') or ''
            if not image.startswith('https://assets.tcgdex.net/ja/') or not image.endswith('/'+sid+'/'+num):
                reasons.append('beeldpad')
                continue
            if not re.search(r'[ぁ-ヿ一-鿿]',c['name']):
                reasons.append('naam controleren')
                continue
            selected.append(dict(id='ja:'+cid,number=num,name=c['name'],image=image+'/low.webp'))
        audit.append([sid,s['name'],total,len(rows),len(selected),', '.join(sorted(set(reasons))) or 'proefindex'])
        if reasons:continue
        header=dict(id='ja:'+sid,code=sid,name=s['name'],series=detail['serie']['name'],
                    printedTotal=s['cardCount']['official'],count=len(rows),source=BASE+'sets/'+sid)
        summary.append(header)
        write(output/(sid+'.json'),dict(language='ja',set=header,cards=selected))
    write(output/'index.json',dict(language='ja',status='review',sets=summary))
    with (ROOT/'docs/34-controle.csv').open('w',encoding='utf8',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['code','naam','bron totaal','setbestand','overeenkomst met beeldpad','status'])
        writer.writerows(audit)
    print(len(audit),len(summary),sum(s['count'] for s in summary))


def write(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf8')


if __name__=='__main__':
    cache=Path(sys.argv[1])
    if '--download' in sys.argv:download(cache)
    review(cache)
