"""Rebuild English collection membership from verified identifiers and actual printings."""
import json,re
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/'data'
W={'base2-60','base3-50','base4-63','base5-19','base5-32','gym1-54','gym2-37'}

def verify(data=DATA):
    cards={c['id']:c for c in json.loads((data/'search-index.json').read_bytes())['cards']}
    original=json.loads((data/'special-collections.json').read_bytes())['groups']
    groups={}
    for sid,count in [('bw11',25),('g1',32)]:
        ids=[f'{sid}-RC{i}' for i in range(1,count+1)]
        actual={k for k,c in cards.items() if c['setId']==sid and str(c['number']).startswith('RC')}
        if actual!=set(ids) or any(cards[k]['number']!=k.split('-')[-1] for k in ids):
            raise ValueError('Unexpected Radiant Collection '+sid)
        groups[sid]=[dict(cardId=k) for k in ids]
    if {r['cardId'] for r in original['rc']}!={r['cardId'] for r in groups['bw11']}:
        raise ValueError('Unexpected RC association')
    if len(original['wp'])!=7 or {r['cardId'] for r in original['wp']}!=W:
        raise ValueError('Unexpected W checklist')
    for r in original['wp']:
        label=cards[r['cardId']]['variants'][r['variantKey']][0].lower()
        if not re.search(r'\b(wotc|w-promo)\b',label):
            raise ValueError('Incorrect W printing')
    jumbo=[dict(cardId=cid,variantKey=k) for cid,c in cards.items()
        for k,v in c['variants'].items() if re.search('jumbo|oversize',v[0],re.I)]
    return dict(radiant=groups,wp=original['wp'],jumbo=jumbo)

if __name__=='__main__':
    result=verify()
    (DATA/'collection-members.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
