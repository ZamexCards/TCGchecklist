# Stap 34 · Japanse proefindex

[Controle per set](34-controle.csv) · [Index](../data/ja/review/index.json) · [TCGdex-setlijst](https://api.tcgdex.net/v2/ja/sets) · [TCGdex-kaartenlijst](https://api.tcgdex.net/v2/ja/cards)

Op 15 december 2026 zijn 204 afzonderlijke setbestanden opgehaald. De algemene lijst bevatte 13.361 kaart-ID’s. De proefselectie beperkt zich tot de S- en SV-codes met overeenkomende tellingen, unieke nummers, dezelfde kaartnaam en ID in beide bestanden en een Japans afbeeldingspad per kaart. 31 sets met 3.552 kaarten voldeden hieraan. De 173 overige setvermeldingen staan met redenen in de controlelijst. Niet elke vermelding hoeft een zelfstandige Japanse set te zijn.

De twee lijsten komen van dezelfde leverancier. Een overeenkomst is geen onafhankelijke bevestiging van naam, taal of uitvoering. Afbeeldingen van S9-014, SV2a-025, SV4a-001 en SV8a-001 zijn als steekproef bekeken. De overige beeldpaden zijn niet allemaal gedownload. De bestanden bevatten geen verkoopvarianten en zijn bewust gescheiden van de Engelse zoekindex.

Zoeken in de proefindex kan met `python scripts/search_ja.py --set SV2a --number 25/165 --name ピカチュウ`. Verwacht ja:SV2a-025. Voor een nieuwe momentopname gebruik je `python scripts/prepare_ja.py /tmp/tcgdex-ja --download`. Controleer wijzigingen en uitgevallen sets voor publicatie.
