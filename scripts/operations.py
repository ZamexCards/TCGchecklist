"""Read-only publication check. Run from repository root with Python 3.11+."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import tempfile
import hashlib, json, os, re, sys, time, zipfile

SHOP = 'https://zamexcards.zameykat.chatgpt.site/'
PAGES = 'https://zamexcards.github.io/TCGchecklist/'
RUNS = 'https://api.github.com/repos/ZamexCards/TCGchecklist/actions/workflows/update.yml/runs?per_page=30'
LANGS = ('en', 'ja', 'ko', 'zh-tw', 'zh-cn')
DATA = Path('data')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads((DATA / path).read_bytes())


def catalogue(root=None):
    if root is None:root=DATA
    def read(path):return json.loads((root/path).read_bytes())
    report = read('quality-report.json')
    files = ['quality-report.json', 'weekly-review.json', 'search-index.json', 'language-links.json']
    checks = {PAGES+'data/'+p: p for p in files}
    files.append('shop-sync.json')
    checks[SHOP+'api/v1/cards/release'] = 'release'
    physical = set()
    for lang in LANGS:
        if lang == 'en':
            index = read('search-index.json')
            cards = index['cards']
        else:
            folder = lang+'/catalogue/'
            index = read(folder+'index.json')
            cards = []
            for name in ['index.json', *index['files']]:
                require(re.fullmatch(r'(index|[A-Za-z0-9_-]+)\.json',name), 'Ongeldige bestandsnaam')
                files.append(folder+name)
                checks[PAGES+'data/'+folder+name] = folder+name
                if name != 'index.json':
                    cards.extend(read(folder+name))
            require(len(cards)==index['total'], 'Onjuist totaal '+lang)
            require(sum(not c.get('image') for c in cards)==report['missingImagePaths'][lang], 'Beeldtelling '+lang)
        ids = {c['id'] for c in cards}
        sets = {s['id']:s['game'] for s in index['sets']}
        require(len(ids)==len(cards)==report['cards'][lang] and not ids.intersection(physical), 'Kaart-ID’s of aantal '+lang)
        physical.update(c['id'] for c in cards if sets[c['setId']]=='pokemon-tcg')
    require(len(physical)==report['physical'] and sum(report['cards'].values())-len(physical)==report['pocket'], 'Fysieke en digitale aantallen')
    groups = read('language-links.json')
    linked = [i for group in groups for i in group]
    require(len(groups)==report['groups'] and len(set(linked))==len(linked)==report['linked'] and physical.issuperset(linked), 'Taalkoppelingen')
    return files, checks


def freshness(runs, now):
    done = [r for r in runs if r['status']=='completed' and r['head_branch']=='main']
    require(done and done[0]['conclusion']=='success', 'Laatste afgeronde weekcontrole ontbreekt of is mislukt')
    stamp = datetime.fromisoformat(done[0]['updated_at'])
    require(now-stamp < timedelta(days=9), 'Weekcontrole is negen dagen of ouder')
    return stamp.isoformat()


def fetch(url):
    headers = {'User-Agent':'ZamexCards-publication-check'}
    if url==RUNS and os.getenv('GH_TOKEN'):
        headers['Authorization']='Bearer '+os.environ['GH_TOKEN']
    for attempt in range(3):
        try:
            with urlopen(Request(url,headers=headers),timeout=35) as response:
                return response.read()
        except HTTPError as exc:
            if url==SHOP+'api/v1/test/store' and exc.code==401:
                return None
            if attempt==2 or exc.code<500:
                raise
        except OSError:
            if attempt==2:
                raise
        time.sleep(2**attempt)


def compare(url, path, raw):
    if path=='access':
        require(raw is None, 'Testwinkel vereist geen aanmelding')
    elif path=='home':
        require(b'id="trial-open"' in raw and b'id="searchInput"' in raw, 'Webshoponderdelen ontbreken')
    elif path=='card':
        require('아라리' in raw.decode() and 'S9' in raw.decode(),'Koreaanse kaart ontbreekt in winkel')
    elif path=='release':
        envelope=read('shop-sync.json')
        require(hashlib.sha256(envelope['content'].encode()).hexdigest()==envelope['sha256'],'Ongeldige controlesom')
        expected=json.loads(envelope['content'])
        expected.pop('coverage')
        require(expected['total']==read('quality-report.json')['physical'] and json.loads(raw)==expected,'Winkelversie wijkt af van database')
    elif path=='translations':
        groups = [[c[0] for c in g] for g in json.loads(raw)]
        require(groups==read('language-links.json'), 'Taalkoppelingen wijken af')
    else:
        require(json.loads(raw)==read(path), 'Publicatie wijkt af van GitHub')


def snapshot(files, target):
    hashes = {p:hashlib.sha256((DATA/p).read_bytes()).hexdigest() for p in files}
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
        for path in files:
            z.write(DATA/path,path)
        z.writestr('sha256.json',json.dumps(hashes))
    verify(target)


def verify(target, destination=None):
    with zipfile.ZipFile(target) as z:
        require(len(z.namelist())==len(set(z.namelist())), 'Dubbele archiefnaam')
        hashes=json.loads(z.read('sha256.json'))
        require(set(z.namelist())==set(hashes)|{'sha256.json'} and 'search-index.json' in hashes,'Onvolledig archief')
        for path,digest in hashes.items():
            require(re.fullmatch(r'[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*\.json',path),'Onveilig archiefpad')
            raw=z.read(path)
            require(hashlib.sha256(raw).hexdigest()==digest,'Afwijkende controlewaarde '+path)
            json.loads(raw)
            if destination is not None:
                out=destination/path
                out.parent.mkdir(parents=True,exist_ok=True)
                with out.open('xb') as f:f.write(raw)


def drill(target):
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        verify(target,root)
        files,_=catalogue(root)
        for name in files:
            require((root/name).read_bytes()==(DATA/name).read_bytes(),'Afwijking na herstel '+name)
        envelope=json.loads((root/'shop-sync.json').read_bytes())
        compare('', 'release', json.dumps({k:v for k,v in json.loads(envelope['content']).items() if k!='coverage'}).encode())
        return len(files)


def source_status(key, raw):
    """Report candidates only. Never assign a scan, credit or card automatically."""
    if key == 'M7a':
        links = set(re.findall(r'href="(/cards/ja/[^"]+)"', raw.decode()))
        require(links, 'Geen herkenbare kaartlijst')
        expected = {'/cards/ja/japan-preview-m7a-'+n for n in ('208','214','217','218')}
        if links != expected:
            return f'Kaartlijst gewijzigd ({len(links)} links). Controleer de Japanse uitgave.'
        return 'Vier voorlopige kaarten, nog geen volledige lijst.'
    if key == 'CSVL2C':
        body = raw.decode().replace(r'\"', '"')
        codes = set('GRA FIR WAT LIG PSY FIG DAR MET'.split())
        rows = re.findall(r'"imageUrl":"([^"]*)"[^{}]{0,300}?"cardCode":"([A-Z]{3})"', body)
        found = {code for url, code in rows if code in codes and url.strip()}
        absent = codes - {code for _,code in rows}
        notes = []
        if found:
            notes.append('Controleer mogelijke beelden voor '+', '.join(sorted(found)))
        if absent:
            notes.append('Bron niet uitleesbaar voor '+', '.join(sorted(absent)))
        return '. '.join(notes) or 'Alle acht ongenummerde kaarten hebben een leeg beeldveld.'
    obj = json.loads(raw)
    require(obj.get('id') == key, 'Verkeerde kaart')
    name = str(obj.get('illustrator') or '').strip().casefold()
    if name not in ('', 'unknown', 'unknown artist', 'n/a'):
        return 'Mogelijke illustrator vermeld. Controleer de vermelding op de juiste druk.'
    return 'Geen bevestigde naam in TCGdex.'


def source_watch():
    urls = {key:'https://api.tcgdex.net/v2/en/cards/'+key
            for key in ('miscp-001','g1-63','smp-SM170')}
    urls['M7a'] = 'https://dexli.st/sets/japan/m7a'
    urls['CSVL2C'] = 'https://www.tt-poke.com/zh-TW/products/raw-card/sc-csvl2c'
    def inspect(key):
        try:
            request = Request(urls[key],headers={'User-Agent':'ZamexCards-catalogue-review'})
            with urlopen(request,timeout=12) as res:
                result = source_status(key,res.read(3000000))
        except Exception as exc:
            result = 'Controle niet gelukt ('+type(exc).__name__+').'
        return f'- [{key}]({urls[key]}) — {result}'
    with ThreadPoolExecutor(max_workers=3) as pool:
        return list(pool.map(inspect,urls))


def main():
    out=Path('beheer')
    out.mkdir(exist_ok=True)
    now=datetime.now(timezone.utc)
    errors=[]
    lines=['# ZamexCards · beheer',now.isoformat(timespec='minutes')]
    try:
        files,checks=catalogue()
        archive=out/'catalogus.tmp'
        try:
            snapshot(files,archive)
            count=drill(archive)
            archive.replace(out/'catalogus.zip')
            lines.append(f'Herstelproef geslaagd voor {count} bestanden uit GitHub. Publicatiestatus staat verderop.')
        finally:
            archive.unlink(missing_ok=True)
        checks.update({SHOP+'kaart/ko%3AS9-001':'card',SHOP:'home',SHOP+'api/v1/test/store':'access'})
        q,w=read('quality-report.json'),read('weekly-review.json')
        lines.extend(['',f"**{q['physical']} fysieke kaarten · {q['groups']} taalgroepen**",'',
                      '| Taal | Kaarten | Alleen in bron bij inlezing | Zonder beeldpad |',
                      '|---|---:|---:|---:|'])
        for lang in LANGS:
            n=len(w['languages'][lang]['unmatched']) if lang in w['languages'] else 'onbekend'
            lines.append(f"| {lang} | {q['cards'][lang]} | {n} | {q['missingImagePaths'].get(lang,'zie beeldaudit')} |")
        lines+=['','Engels is inclusief digitale kaarten.','', '## Open punten']
        lines.extend(f'- {k} ({v})' for k,v in q['warnings'].items() if v)
        if w['unavailable'] or set(w['languages'])!=set(LANGS):
            errors.append('Broncontrole onvolledig')
        if any(d['duplicates'] or d['changed'] for d in w['languages'].values()):
            errors.append('Nieuwe dubbele bron-ID of afwijkende naam of nummer')
        def check(pair):
            url,path=pair
            try:
                compare(url,path,fetch(url))
            except Exception as exc:
                return url+' · '+(str(exc) if type(exc)==ValueError else type(exc).__name__)
        # Pages and the shop cache roll out independently. Retry only failed URLs,
        # in rounds so the delay is bounded even when many files are stale.
        pending=list(checks.items())
        with ThreadPoolExecutor(5) as pool:
            for delay in (0,30,90,210):
                if delay:time.sleep(delay)
                failed=[(pair,error) for pair,error in zip(pending,pool.map(check,pending)) if error]
                if not failed:break
                pending=[pair for pair,_ in failed]
        failures=[error for _,error in failed]
        errors.extend(failures)
        lines+=['','## Publicatie',f'{len(checks)-len(failures)} van {len(checks)} controles geslaagd.']
        stamp=freshness(json.loads(fetch(RUNS))['workflow_runs'],now)
        lines.append('Laatste geslaagde databasecontrole op '+stamp)

    except Exception as exc:
        errors.append(type(exc).__name__+' · '+str(exc)[:160])
    lines+=['','## Externe bronnen voor handmatige beoordeling','',*source_watch()]
    lines+=['','## Actie nodig' if errors else '## Technische controle geslaagd']
    lines.extend('- '+e for e in errors)
    text='\n'.join(lines)+'\n'
    (out/'rapport.md').write_text(text)
    print(text)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f:
            f.write(text)
    return int(bool(errors))


if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--verify':
        verify(sys.argv[2])
    else:
        sys.exit(main())
