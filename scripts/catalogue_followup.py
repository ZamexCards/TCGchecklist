"""Recompute unresolved inventory issues for each weekly shop snapshot."""
from collections import defaultdict
import json,os

def followup(root,sets,cards,coverage):
    images=[];numbers=defaultdict(list);labels=defaultdict(list);sequences=defaultdict(set)
    for sid,s in sets.items():
        labels[s['language'],s['name'].strip().casefold()].append(sid)
    for cid,c in cards.items():
        if not c.get('image'):images.append(cid)
        sid=c['setId'];n=str(c['number']).strip().casefold()
        numbers[sid,str(int(n)) if n.isdecimal() else n].append(cid)
        if n.isdecimal():sequences[sid].add(int(n))
    gaps={}
    for sid,nums in sequences.items():
        end=sets[sid].get('printedTotal')
        if type(end)!=int or not 1<=end<=5000:continue
        missing=sorted(set(range(1,end+1))-nums)
        if missing:gaps[sid]=missing
    art_path=root/'shop-art.json'
    art=json.loads(art_path.read_bytes()) if art_path.exists() else {}
    examples={sid:[m['artKind'],m['artSourceId']] for sid,m in art.items()
              if sid in sets and m.get('artKind') in ('kaartvoorbeeld','productvoorbeeld')}
    result=dict(setArtExamples=examples,physical=len(cards),sets=len(sets),missingImages=sorted(images),
        missingSetArt=sorted(x['id'] for x in coverage if not x['logo']),
        missingSeriesArt=sorted({x['language']+':'+x['seriesId'] for x in coverage if not x['seriesLogo']}),
        referenceOnlyEN={x['id']:x['open'] for x in coverage if x['open']},
        inspectNumbers=sorted(sorted(v) for v in numbers.values() if len(v)>1),
        inspectSetNames=sorted(sorted(v) for v in labels.values() if len(v)>1),
        inspectGaps=gaps)
    path=root/'catalogue-followup.json';tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf8')
    os.replace(tmp,path)
    return result
