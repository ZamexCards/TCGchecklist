# Stap 34 · Japanse kaarten

[Controle per set](34-controle.csv) · [Index](../data/ja/review/index.json) · [TCGdex-setlijst](https://api.tcgdex.net/v2/ja/sets) · [TCGdex-kaartenlijst](https://api.tcgdex.net/v2/ja/cards)

Op 15 december 2026 zijn 204 afzonderlijke setbestanden opgehaald. De algemene lijst bevatte 13.361 kaart-ID’s. De proefselectie beperkt zich tot de S- en SV-codes met overeenkomende tellingen, unieke nummers, dezelfde kaartnaam en ID in beide bestanden en een Japans afbeeldingspad per kaart. 31 sets met 3.552 kaarten voldeden hieraan. De 173 overige setvermeldingen staan met redenen in de controlelijst. Niet elke vermelding hoeft een zelfstandige Japanse set te zijn.

De twee lijsten komen van dezelfde leverancier. Een overeenkomst is geen onafhankelijke bevestiging van naam, taal of uitvoering. Afbeeldingen van S9-014, SV2a-025, SV4a-001 en SV8a-001 zijn als steekproef bekeken. De overige beeldpaden zijn niet allemaal gedownload. De bestanden bevatten geen verkoopvarianten en zijn bewust gescheiden van de Engelse zoekindex.

Zoeken in de proefindex kan met `python scripts/search_ja.py --set SV2a --number 25/165 --name ピカチュウ`. Verwacht ja:SV2a-025. Voor een nieuwe momentopname gebruik je `python scripts/prepare_ja.py /tmp/tcgdex-ja --download`. Controleer wijzigingen en uitgevallen sets voor publicatie.

## Webshoppreview 35 · 15 december 2026

[Japanse verkoopcatalogus](../data/ja/catalogue/index.json) · [Dekking per set](34-dekking.csv) · [Webshop](https://zamexcards.zameykat.chatgpt.site)

De eerdere proefindex blijft als controlemateriaal bestaan. De webshop gebruikt de nieuwe catalogus met 4.968 kaarten in 39 sets en 6.326 uitvoeringen. Selecteer Japans in de kaartzoeker. Probeer SV2a 025, 25/165 of ピカチュウ. De verkoopfoto komt van de verkoper. Het basisbeeld dient alleen ter herkenning. Verkoopgegevens blijven lokaal in de browser van de preview.

De [Japanse kaartzoeker](https://www.pokemon-card.com/card-search/index.php) is voor 42 vermeldingen vergeleken met TCGdex. De controle telt gelijke namen binnen de setcode op dezelfde positie na sortering op numeriek officieel kaart-ID en lokaal kaartnummer. Bij 26 sets kwam de hele reeks overeen. Dit is geen controle van elk gedrukt nummer of iedere foto. Buiten de proefselectie zijn alleen volledige overeenkomsten met doorlopende nummers toegelaten. De overige opgenomen sets gebruiken de Japanse beeldpaden uit de proefselectie. Verschillen in sortering betekenen niet automatisch dat de bron fout is.

Naam en ID zijn gekoppeld aan [TCGdex data-asia](https://github.com/tcgdex/cards-database/tree/master/data-asia) voor details en expliciete uitvoeringen. Velden zonder bronwaarde zijn weggelaten. De sleutels beginnen met ja:. Beelden worden extern geladen. De MIT-licentie staat bij de catalogus.

165 vermeldingen blijven buiten de verkoopselectie, waaronder SVK, SVLS en SVLN zonder expliciete uitvoeringen. Bij SV8 ontbreekt 095 om dezelfde reden. Controleer verder de afwijkende reeksen, ontbrekende bronnen, oudere namen, mogelijke dubbelingen en afzonderlijke beeldbestanden. Het aantal vermeldingen is geen telling van alle bestaande Japanse sets.
