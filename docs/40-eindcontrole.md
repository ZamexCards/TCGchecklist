# Eindcontrole ZamexCards · 15 december 2026

**De geteste functies werken in de preview. De catalogus is gedeeltelijk gevuld en de preview is geen productieomgeving.** Aanbiedingen blijven lokaal in de browser. Er zijn geen echte bestellingen, betaaltransacties of wijzigingen op zamexcards.nl uitgevoerd.

[Webshoppreview](https://zamexcards.zameykat.chatgpt.site) · [Kaartzoeker](https://zamexcards.github.io/TCGchecklist/zoeken.html) · [Kwaliteitsrapport](../data/quality-report.json) · [Weekrapport](../data/weekly-review.json)

## Uitgevoerde controles

De controle gebruikte [databaseversie 3a6bc2a](https://github.com/ZamexCards/TCGchecklist/commit/3a6bc2a892ac22d61651ca0b460d1f3431dc2ef4) en webshoppreview 38 (67b370a). De laatste [GitHub Actions-run](https://github.com/ZamexCards/TCGchecklist/actions/runs/49564450966) is geslaagd. De gepubliceerde Engelse zoekindex, de taalgroepen en het kwaliteitsrapport waren byte voor byte gelijk aan de gecontroleerde bestanden.

| Controle | Uitkomst |
|---|---|
| Database, export en beeldregister | 59 tests geslaagd. 218 Engelse sets, 23.996 kaarten inclusief Pocket, 38.045 uitvoeringen en 26.517 beeldbestanden gecontroleerd |
| Zoekfunctie | 17 tests geslaagd, inclusief alle zeven combinaties van set, nummer en naam en de afkortingen BRS, PAF en PFD |
| Webshopmodules | 9 tests geslaagd, inclusief reservekopie, handmatige invoer, taalgrenzen en categorieën |
| Gegevens tussen database en preview | Alle vijf catalogi en 4.216 taalgroepen kwamen overeen. Alle 30.836 fysieke records gevonden met eigen set-ID, nummer en naam. Alle 2.480 Pocket-kaarten uitgesloten van de fysieke zoekopdracht |
| Openbare zoekpagina | Op 1.366 en 375 pixels breed zijn paginering, Pocket-filter, combinatiezoekopdracht, kaartdetails, glanseffect en een zoekopdracht zonder treffers getest |
| Openbare webshoppreview | Op desktop en in mobiele weergave is een Engelse kaart via Japans naar Koreaans gewisseld. Near Mint verscheen op Losse kaarten en PSA 10 op Graded kaarten |
| Verkoper en beheerder | In afzonderlijke browsersessies bleef BRS 017 Charizard V na herladen zichtbaar met € 42,95, Excellent en twee eigen testfoto’s. Zeven condities, zestien bedrijven, tien grades en de standaardkeuzes gecontroleerd |
| Aanvullende lokale browsertests | Japanse, Koreaanse en beide Chinese verkooproutes, filters, aanbieders, winkelwagen, voorraad en afscherming van concepten getest |

## Fysieke kaartrecords

| Taal | Doorzoekbaar |
|---|---:|
| Engels | 21.516 |
| Japans | 4.968 |
| Koreaans | 290 |
| Traditioneel Chinees | 4.014 |
| Vereenvoudigd Chinees | 48 |
| Totaal | 30.836 |

Een record is een kaart per taal. Het totaal telt dus meerdere taalversies mee. De zoekcontrole bevestigt dat de ingevoerde records terug te vinden zijn. Zij bevestigt niet onafhankelijk de juistheid van elk gedrukt kaartdetail of de beschikbaarheid van elk extern beeld.

## Nog open na de eindcontrole

- Voor 3.565 speciale uitvoeringen is apart beeldonderzoek open. Alle Engelse basisbeelden zijn lokaal aanwezig. Voor Sample ontbreekt een logo.
- 2.614 Chinese kaartrecords missen een beeldpad. Bij 92 Koreaanse en 165 Japanse setvermeldingen is de verkoopselectie nog niet gevuld. De aantallen zijn bronvermeldingen en kunnen dubbelingen bevatten.
- De 56 verschillen in naam of nummer vragen beoordeling. Daarnaast blijven 10 kaartdetails, 3 illustratoren en de telling van My First Battle open.
- Voor livegang moeten opslag en zichtbaarheid tussen accounts en apparaten in de productieomgeving apart worden aangetoond. Test vervolgens de volledige bestelroute.

## Herhalen

Voer de controles uit vanuit de database met Python, Pillow en Node 24. Voor de laatste opdracht is de uitgepakte bron van dezelfde webshopversie nodig. Deze controle meldt ook wanneer de gebundelde reservekopie na een weekupdate achterloopt.

```bash
python -m unittest discover -s tests
python scripts/validate_catalogue.py
python scripts/quality_gate.py
node --test tests/*.mjs
node tests/check_shop_catalogues.mjs /pad/naar/webshop/dist/cards
```
