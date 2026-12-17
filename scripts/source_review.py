"""Explain source-only sets without suppressing raw signals or creating aliases."""
from collections import Counter, defaultdict

CS = set("CS1.5 CS1a CS1b CS2.5 CS2a CS2b CS3.5 CS3D CS3a CS3b CS4 CS4Da CS4a CS4b CSA".split())
PLACEHOLDER = {"ja":"トリプレットビート", "ko":"트리플렛비트", "zh-tw":"三連音爆"}
TW = {"SV10":98,"SV7":132,"SV7a":64,"SV8":106,"SV8a":237,"SV9":100,"SV9a":92}
CSM = {"csm1a","csm1b","csm1c","csm1.5","csm2a","csm2b","csm2c","csm2.5"}

def classify(lang, diff, listing, rows, local):
    signals = set(diff["unmatchedSets"])
    metadata = defaultdict(list)
    ids = defaultdict(list)
    for item in listing:
        metadata[item["id"]].append(item)
    for card in rows:
        ids[card["id"].rsplit("-",1)[0]].append(card["id"])
    approved = set(diff.get("taiwanMatches", []))
    counts = Counter(c.get("setId") for c in local)
    result = {}
    for code in sorted(signals):
        entries = metadata[code]
        item = entries[0] if len(entries)==1 else {}
        size = item.get("cardCount") or {}
        nums = ids[code]
        row = dict(status="review", sourceRows=len(nums), count=size.get("total"))
        if lang in PLACEHOLDER and code in CS:
            if not nums and item.get("name")==PLACEHOLDER[lang] and size.get("total")==size.get("official")==101:
                row.update(status="placeholder")
        elif lang=="zh-cn" and code in TW:
            n = TW[code]
            if len(set(nums))==len(nums)==n and set(nums)<=approved and size.get("total")==n and size.get("official")=={"SV7":102,"SV8a":187,"SV9a":63}.get(code,n):
                row.update(status="taiwan_exact", target="zh-tw:"+code)
        elif lang=="zh-cn" and code in CSM and not nums and item:
            target="zh-cn:"+code.upper()[:3]+code[3:]+"C"
            row.update(target=target, localRows=counts[target])
            if counts[target] and row["count"]:
                row["status"]="possible_alias" if counts[target]==row["count"] else "count_conflict"
        elif lang=="en" and code in {"wp","rc","jumbo"} and not nums:
            row.update(status="collection_review")
        elif lang=="ko" and code.startswith("S") and not nums:
            row.update(status="verify_prints")
        result[code]=row
    diff["sourceReview"]=result
    diff["sourceSummary"]=dict(Counter(r["status"] for r in result.values()))
    diff["openSets"]=[k for k,r in result.items() if r["status"] not in {"placeholder","taiwan_exact"}]
