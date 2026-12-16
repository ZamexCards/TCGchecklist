"""Run from repo root with the TCGdex cards-database/data-asia directory as argument."""
import json,re,sys,collections
from pathlib import Path
src=Path(sys.argv[1])
root=Path('data')
read=lambda p:json.loads(p.read_bytes())
maps={'SV4K':{59:60,60:59,61:63,62:61,63:62,64:66,65:64,66:65,85:87,86:85,87:86,91:92,92:91},
'SV4M':{61:63,63:61,65:66,66:65,86:87,87:86,91:92,92:91},
'SV5K':{61:62,62:63,63:61,65:66,66:65,67:68,68:69,69:67,90:91,91:92,92:90}}
for code, numbers in read(root/'imports/phase2c-korean.json').items():
    assert sorted(numbers)==list(range(1,len(numbers)+1))
    maps[code]=dict(enumerate(numbers,1))
def tier(r):
    r=(r or '').lower()
    if r in ('rare','holo rare','rare holo'):return 'rare'
    if r in ('holo rare v','rare holo v','double rare'):return 'double'
    if r in ('common','uncommon'):return 'regular'
    return r
def key(c,dex,costs):
    if not (dex and c.get('illustrator') and c.get('hp') and c.get('types') and costs):return None
    return (tuple(dex),c['illustrator'].strip().casefold(),c['hp'],tuple(c['types']),c.get('regulationMark'),tuple(costs))
def lang(c):return c.split(':')[0] if ':' in c else 'en'
ids=collections.defaultdict(list)
records={}
for l in ['ja','zh-tw','ko','zh-cn']:
    p=root/l/'catalogue'
    for f in read(p/'index.json')['files']:
        for c in read(p/f):
            s=c['setId'].split(':')[1];n=int(c['number'])
            if l=='ko':n=maps.get(s,{}).get(n,n)
            ref=f'{s}-{n:03}'
            ids[ref].append(c['id']);records[c['id']]=c
index=read(root/'search-index.json')
physical={s['id'] for s in index['sets'] if s['game']=='pokemon-tcg' and s['seriesId'] in ('sm','sv','me','swsh')}
active={c['id'] for c in index['cards'] if c['setId'] in physical}
english=collections.defaultdict(list)
for s in sorted(physical):
    for c in read(root/'sets'/(s+'.json'))['cards']:
        if c['id'] not in active or c.get('language')!='en':continue
        k=key(c,c.get('dexId'),[tuple(a.get('cost') or []) for a in c.get('attacks') or []])
        if k:english[k].append(c)
groups={};candidates=collections.defaultdict(list)
for ref,members in sorted(ids.items()):
    s,n=ref.split('-')
    series='SM' if s.startswith(('SM','CSMPiC')) else 'SV' if s.startswith('SV') else s[0]
    p=src/series/s/(n+'.ts')
    if not p.exists():continue
    t=p.read_text()
    names=t.split('name: {',1)[-1].split('}',1)[0]
    group=[]
    for cid in members:
        c=records[cid];d=c['details']
        if not d.get('illustrator') or not c.get('variants'):continue
        if lang(cid)!='ko' and not re.search(r"""['"]?"""+lang(cid)+r"""['"]?:\s*['"]"""+re.escape(c['name'])+r"""['"]""",names):continue
        if d['illustrator'] not in t:continue
        if group and records[group[0]]['details']!=d:continue
        group.append(cid)
    if not group:continue
    groups[ref]=group
    d=records[group[0]]['details']
    dex=re.search(r'dexId:\s*\[(\d+)\]',t)
    costs=[tuple(re.findall(r"""['"]([a-zA-Z]+)['"]""",v)) for v in re.findall(r'\bcost:\s*\[([^\]]*)\]',t)]
    k=key(d,[int(dex[1])] if dex else [],costs)
    if not k:continue
    matches=[c for c in english[k] if tier(c.get('rarity'))==tier(d.get('rarity')) and d.get('rarity')]
    if s=='CSMPiC':matches=[c for c in english[k] if c['setId'].startswith('sm') and c.get('rarity') not in ('Secret Rare','Rainbow Rare')]
    if len(matches)==1:candidates[matches[0]['id']].append(ref)
for cid,refs in candidates.items():
    if len(refs)==1:groups[refs[0]].insert(0,cid)
# Charizard V confirmed from the two printed cards (dexId missing in S9).
assert 'swsh9-017' in active and 'ja:S9-014' in groups['S9-014']
groups['S9-014'].insert(0,'swsh9-017')
links=[g for g in groups.values() if len(g)>1]
assert all(len(set(map(lang,g)))==len(g) for g in links)
assert len(set(sum(links,[])))==sum(map(len,links))
(root/'language-links.json').write_text(json.dumps(links,separators=(',',':'))+'\n')
print(len(links),collections.Counter(lang(c) for g in links for c in g))
for g in links:
    if any(c in g for c in ['ja:SV2a-025','ja:S9-014','ko:SV4M-065','ko:SV4M-001','zh-cn:CSMPiC-002']):print(g)
if len(sys.argv)>2:
    cards={c['id']:c for c in index['cards'] if c['setId'] in physical}
    cards.update(records)
    codes={s['id']:s.get('official') or s['id'] for s in index['sets']}
    def display(cid):
        c=cards[cid]
        return [cid,c['name'],codes.get(c['setId'],c['setId'].split(':')[-1]),c['number']]
    Path(sys.argv[2]).write_text(json.dumps([[display(cid) for cid in group] for group in links],ensure_ascii=False,separators=(',',':')))
