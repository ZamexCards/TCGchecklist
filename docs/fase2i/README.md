# Fase 2I · 16 december 2026

De catalogus bevat 66.163 fysieke kaartvermeldingen in 617 sets. Elke taalversie telt afzonderlijk. De 2.480 digitale kaarten vallen buiten de telling. Het aantal vermeldingen zegt niets over verkoopvoorraad.

## A · Koreaanse import

[Drie uitbreidingen](sets.csv) voegen 301 kaarten toe. SV1a telt 103 kaarten bij een gedrukt totaal van 73. SV2P en SV2D tellen elk 99 kaarten bij een gedrukt totaal van 71. De preview gebruikt drie officiële setsymbolen.

De [importeur](../../scripts/korean_import.py) controleert productnaam, code, nummer, noemer, scanpad en de volledigheid van de geconfigureerde reeks. Een voorbeeld vanaf de projectmap is `python scripts/korean_import.py SV1a controle.json`. Voor een lokale import kan `python scripts/korean_import.py SV1a data/ko/catalogue --install` worden gebruikt. Het script weigert overschrijven van afwijkende sets. De drie huidige sets zijn al verwerkt. Controleer bij uitbreiding de productcode, de laatste kaart inclusief geheime nummers en de releasedatum. Voeg daarna de reeks toe aan SETS en werk de preview, afbeeldingen, zoekcontroles en rapporten bij. De importeur publiceert niet zelfstandig.

## B · Chinese beelden

[461 eerder lege beeldadressen](beelden.csv) zijn aangevuld uit [TCGGuy](https://tcgguy.com/blogs/card-lists). De vergelijking gebruikt de setcode, het kaartnummer en de Engelse basisnaam. Alle gekoppelde bestanden zijn geopend, op formaat en dubbele bestandsinhoud gecontroleerd en met SHA-256 vastgelegd. Er zijn visuele steekproeven gedaan. Niet iedere folievariant is handmatig bevestigd.

| Set | Nieuwe beelden |
|---|---:|
| CSVL1C | 132 |
| CSVL2C | 109 |
| CSV10.5C | 86 |
| CSV10.6C | 86 |
| CSVNC | 21 |
| CBB7C | 27 |

## C · Japanse namen

[416 vermeldingen](namen.csv) zijn met 175 naamvoorbeelden gekoppeld aan een Japanse basisnaam. Bij 411 veranderde de schrijfwijze. De Engelse naam blijft beschikbaar voor zoeken. Dezelfde basisnaam kan op meerdere drukken voorkomen. Niet alle afzonderlijke opschriften zijn bevestigd. [347 referentienamen](referenties.csv) staan nog open.

## D · Engelse uitvoeringen

[Zes niet-holografische deckuitvoeringen](uitvoeringen.csv) uit EX Emerald en EX Deoxys zijn verwerkt in de zoekindex, de export en de preview. De oorspronkelijke scans zijn 200 bij 279 pixels. Alleen de specifiek gecontroleerde bestandscontrolesommen zijn toegevoegd aan de bestaande uitzondering. De scans zijn niet vergroot. Het [onderzoeksoverzicht](../../data/research/open.json) bevat nog 1.630 uitvoeringen en drie vragen over illustratoren.

## E · Gegevens en symbolen

De Koreaanse records bevatten waar beschikbaar HP, zeldzaamheid, illustrator, aanvallen en effecten. Bij de vertaalde Japanse vermeldingen is de kaartsoort bijgewerkt. De drie Koreaanse sets hebben een symbool. Het Engelse Sample-logo blijft open. De Engelse logotelling dekt niet alle ontbrekende Aziatische logo’s.

## F · Automatische signalering

De [wekelijkse controle](../../scripts/maintenance.py) vergelijkt per taal de laatst beschikbare bronlijst met de nieuwe meting. Het adminoverzicht toont nieuwe ongekoppelde setcodes, nieuw ontbrekende kaarten en nummergaten. Het markeert een verdwenen melding pas als gekoppeld wanneer de set ook lokaal aanwezig is. Bij een bronstoring blijft de vorige vergelijking bewaard. Nieuwe codes vragen menselijke beoordeling en kunnen ook een alternatieve indeling zijn. Uitgaven die de bron zelf mist, kunnen onopgemerkt blijven.

Er zijn 132 ongekoppelde broncodes en [499 kaarten zonder beeldadres](ontbrekend.csv), waarvan 27 Japans, 14 traditioneel Chinees en 458 vereenvoudigd Chinees. De eerdere 102 technische beeldmeldingen blijven afzonderlijk open. Deze ronde controleerde de 461 nieuw toegevoegde beelden.

Praktijktesten, domeinkoppeling en Google-activering blijven voor de laatste fase.
