"""Reconcile the archived review, image inventory and search export after phase 2B."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
from import_reviewed_variants import packed_reviews

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = 'https://zamexcards.github.io/TCGchecklist/'

def check(root):
    def data(name):
        return json.loads((root/'data'/name).read_bytes())
    def rows(name):
        with (root/'docs/fase2b'/name).open(encoding='utf8',newline='') as f:
            return list(csv.DictReader(f))

    linked = rows('57-beelden.csv')
    remaining = rows('58-open.csv')
    def key(row):
        return row['kaart'],row['sleutel']

    done = {key(r):r for r in linked}
    extra = {key(r) for r in remaining}
    assert len(done)==len(linked) and len(extra)==len(remaining)
    assert not extra.intersection(done) and len(extra)+len(done)==3565
    totals = Counter(r['set'] for r in linked+remaining)
    counts = Counter(r['set'] for r in linked)
    assert sum(totals.values())==3565
    for row in rows('49-sets.csv'):
        sid = row['set']
        assert totals[sid]==int(row['start']) and counts[sid]==int(row['toegevoegd'])
        assert totals[sid]-counts[sid]==int(row['open'])

    assets=data('image-assets.json')['assets']
    cards={c['id']:c for c in data('search-index.json')['cards']}
    issues={(i['cardId'],i['variantKey']) for i in data('research/open.json')['issues']
            if i['type']=='variant_image'}
    checked=set()
    for review,body in packed_reviews(root):
        pair=cid,vk=review['cardId'],review['variantKey']
        row=done[pair]
        assert row['SHA256 bron']==hashlib.sha256(body).hexdigest()
        assert row['bron']==review['sourcePage']
        label,mode,path=cards[cid]['variants'][vk]
        assert mode=='catalogue_image' and label==row['uitvoering']
        assert path and path.startswith('./assets/sets/') and PUBLIC+path[2:]==row['beeld']
        assert hashlib.sha256((root/path).read_bytes()).hexdigest()==assets[path]['sha256']
        checked.add(pair)
    assert checked==set(done) and not issues.intersection(checked)
    print(len(checked),'bevestigde beelden,',len(extra.intersection(issues)),'van de oorspronkelijke restlijst open')

if __name__=='__main__':
    check(ROOT)
