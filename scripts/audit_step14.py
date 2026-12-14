"""Compare a downloaded public snapshot to local set files. Run with Python 3."""
import collections
import csv
import gzip
import json
import pathlib
import re
import sys
import unicodedata

def clean(value):
    if isinstance(value,dict):
        return {k:clean(v) for k,v in value.items() if k!='archivedAt'}
    if isinstance(value,list):
        return [clean(v) for v in value]
    return value

def norm(s):
    return re.sub('[^a-z0-9♂♀]','',unicodedata.normalize('NFD',s.lower()))

def number(s):
    return re.sub(r'\d+',lambda m:str(int(m[0])),s.upper())

def unique(rows):
    obj={r['id']:r for r in rows}
    assert len(rows)==len(obj)
    return obj

def audit(root,live):
    def read(path):
        return json.loads((live/path).read_text())
    bulk=json.load(gzip.open(live/'exports/pokemon-en.json.gz'))
    cards=unique(bulk['cards'])
    idx=unique(read('cards-index.json')['cards'])
    sets=unique(read('sets.json')['sets'])
    sc=unique(read('set-catalogue.json')['sets'])
    qual=read('catalogue-quality.json')
    quality=unique(qual['sets'])
    assert read('catalogue.json')['totals']==qual['totals']
    assert unique(bulk['sets'])==sets
    assert set(idx)==set(cards)
    assert set(sets)==set(quality)=={s for s in sc if sc[s]['cardsAvailable']}
    links=[(sid,group['name'])for group in read('series.json')['series'] for sid in group['sets']]
    assert len(links)==len(sets) and dict(links)=={k:v['series']for k,v in sets.items()}
    assets=read('image-assets.json')['assets']
    local=json.loads((root/'image-assets.json').read_text())['assets']
    assert {k:v['sha256']for k,v in assets.items()}=={k:v['sha256']for k,v in local.items()}
    for s in sc.values():
        assert s['codes'] and all(not p or p in assets for p in s['images'].values())
    observations=collections.Counter()
    product_ids=set()
    seen=set()
    for sid,s in sets.items():
        doc=json.loads((root/'sets'/(sid+'.json')).read_text())
        assert all(doc['set'][k]==s[k]==sc[sid][k]for k in ('id','name','series','game','releaseDate'))
        assert len(doc['cards'])==quality[sid]['cards']==sc[sid]['storedCards']
        assert len({number(c['number'])for c in doc['cards']})==len(doc['cards'])
        count=0
        for c in doc['cards']:
            i=c['id']
            assert i not in seen and c['setId']==sid and c['language']=='en'
            seen.add(i)
            assert clean(c)==clean(cards[i]),i
            assert all(c.get(k)==idx[i].get(k) for k in ('number','setId','name','images','variantOf','numberedVariants','collectorNumber')),i
            if 'variantOf'in c:
                base=cards[c['variantOf']]
                assert i in base['numberedVariants'] and base['setId']==sid and norm(c['name'])==norm(base['name'])
                assert c['number'][:-1]==base['number']
                observations['letters']+=1
            for linked in c.get('numberedVariants',[]):
                assert cards[linked]['variantOf']==i
            ps=c['printings']
            assert len(ps)==len(set(c['availableVariants'])) and c['baseVariant'] in c['availableVariants']
            keys=[key for p in ps for key in [p['key'],*p.get('keyAliases',[])]]
            assert len(keys)==len(set(keys))
            observations['aliases']+=len(keys)-len(ps)
            count+=len(ps)
            for p in ps:
                mode=p.get('imagePresentation',{}).get('mode')
                if mode=='reverse_overlay':
                    assert s['game']=='pokemon-tcg' and p['type']=='reverse' and not p.get('foil') and not p.get('stamp') and c['images']['small'] in assets
                if p['images'].get('small'):assert p['images']['small'] in assets
                if re.search(r' · (CM|TCGplayer) [0-9]+$',p['label']):
                    product_ids.add(i)
                    assert int(p['label'].split()[-1]) in p['thirdParty'].values()
        assert count==quality[sid]['printings']
        observations[s['game']]+=len(doc['cards'])
        observations['printings']+=count
    assert seen==set(cards)
    assert product_ids=={'sv10.5b-034','sv10-096','sv03-125','hgss2-82'}
    assert observations['letters']==57 and observations['aliases']==6
    issues=read('research/open.json')['issues']
    assert len(issues)==qual['totals']['openResearch']
    for issue in issues:
        if issue.get('cardId'):
            card=cards[issue['cardId']]
            assert card['setId']==issue['setId']
            if issue.get('variantKey'):
                assert any(p['key']==issue['variantKey']for p in card['printings'])
    print(dict(observations),len(assets),len(issues))
    print({k:[s['id'] for s in sc.values() if s['codes'][0]==k] for k,n in collections.Counter(s['codes'][0] for s in sc.values()).items() if n>1})

if __name__=='__main__':
    data=pathlib.Path(__file__).resolve().parents[1]/'data'
    audit(data,pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else data)
