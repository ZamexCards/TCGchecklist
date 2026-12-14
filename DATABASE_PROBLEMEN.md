# Open punten bij de nulmeting van 13 december 2026

Zie [projectstatus](PROJECT_STATUS.md) voor de bronversie en [CSV](docs/nulmeting-2026-12-13.csv) voor de uitsplitsing.

- My First Battle (mfb) heeft 34 records tegenover 48 verwacht. Onderzoek of het verschil door herhaalde kaarten of ontbrekende records komt.
- 191 sets hebben sourceMetadata.abbreviation.official. Bij 7 extra sets is alleen ptcgoCode beschikbaar. 19 hebben geen van beide, waaronder alle 15 Pocket-sets en xya, exu, ex5.5 en miscp. Controleer of officiële codes bestaan. Houd aliassen afzonderlijk.
- 547 lege illustratorvelden. De werklijst bevat 535 onderzoekspunten. Het verschil in aantallen zit bij tk-sm-l, waar ook niet-toepasselijke velden voorkomen. Beoordeel dit per kaart.
- data/research/batches.json meldt 101 kaartteksten en 3 mislukte broncontroles (me04, sm5, sv07, HTTP 503). Opnieuw controleren.
- Volgens dataQuality zijn alle basisbeelden gearchiveerd. Er ontbreken 3.828 speciale beelden, waarvan 4 eerder zonder resultaat onderzocht. De 8.425 gewone reverse-overlays zijn uitgesloten.
- De werklijst bevat 220 beelddelen en 29 gegevensdelen. Deze aantallen staan los van de 40 projectstappen.
- De gegevens dateren van 16 november 2026. Controleer bij stap 2 of latere uitgaven ontbreken en onderzoek bij stap 38 de wekelijkse updates.

## Stap 2 · 14 december 2026

Onderzoek wp, jumbo, sp, rc, sm10 en mep voor import. Controleer detailmetadata van sm5 en sv07 opnieuw bij aanvulling.

## Stap 3 · 14 december 2026

Alle sets hebben een zoekingang. Gebruik bij ambigue codes alle treffers. 19 ID-terugvallen zijn geen officiële afkortingen. Zie [codes](docs/03-setcodes.md).

## Stap 4 · 14 december 2026

MEP 111–117 ontbreken. Zie [nummercontrole](docs/04-nummers.md) voor de overige signalen en bronlinks.

## Stap 5 · 14 december 2026

Geen interne sleutelfouten gevonden. Externe dubbele nummers bij 30th-c, cel25cc en Black Bolt uitsluiten van blind overschrijven.

## Stap 6 · 14 december 2026

Fase 1 afgerond. Gebruik [het rapport](docs/06-rapport.md) voor de prioriteiten. Open onderzoekspunten blijven staan tot verificatie.

## Stap 7 · 14 december 2026

MEP en sm10 aangevuld. Sample heeft 10 basisrecords. 17 nieuwe basisbeelden ontbreken. MFB 34/48 en de individuele samenstelling van de Jumbo-bronlijst blijven onzeker. Zie [rapport](docs/07-aanvulling.md).

## Stap 8 · 14 december 2026

[Vergelijking](docs/08-controle.md). Controleer bij stap 13 de 52 aanvullende lettervarianten van Sun & Moon. Onderzoek de 579 None-waarden per groep en behoud de afzonderlijke aanduidingen voor druk en zeldzaamheid. Zie ook de 2.058 verschillen in classificatie. Er zijn 545 illustratorvragen na stap 7, inclusief de tien Sample-kaarten. De bestaande import vernieuwt bij elke uitvoering de archiveringstijd van 231 variantafbeeldingen. Beoordeel dit bij stap 38.

## Stap 9 · 14 december 2026

[Resultaten](docs/09-illustratoren.md). Alleen g1-63, miscp-001 en smp-SM170 blijven open voor illustratoren. Bij 396 energiekaarten ontbreekt een gedrukte vermelding. De actuele werklijst bevat 111 kaartteksten.

## Stap 10 · 14 december 2026

[Kaartteksten](docs/10-kaartteksten.md). Alle 111 tekstvragen en 10 HP-vragen zijn afgehandeld. Open blijven 3.845 variantafbeeldingen, 17 basisafbeeldingen, 10 detailrecords, 3 illustratorvragen, 3 vragen over setgegevens en 1 over het kaartaantal van een set. Gebruik de vastgelegde Sample-scans bij de controle van kaartkenmerken en de latere beeldimport.

## Stap 11 · 14 december 2026

[Kaartkenmerken](docs/11-kenmerken.md). De controle op ontbrekende verplichte kenmerken is geslaagd. Bewaar bij stap 14 de [107 bronverschillen](docs/11-bronverschillen.csv) als vergelijkingslijst. De 173 Trainer-kaarten zonder afzonderlijk subtype kunnen als Trainer worden getoond. Voor 3.712 kaarten was geen tweede bron gekoppeld. De tien Sample-kaarten missen nog volledige bronrecords en lokale basisafbeeldingen.

## Stap 12 · 14 december 2026

Zie [controle per set](docs/12-sets.csv). Bij stap 14 de 13 sets met alleen setgegevens apart importeren en controleren. Houd Pocket gescheiden van fysieke kaarten. MFB blijft 34/48. Verifieer symbolen MFB en MEE en zoek een eventueel afzonderlijk Sample-logo. De drie eerdere 503-meldingen voor me04, sv07 en sm5 zijn opgelost.

## Stap 13 · Uitvoeringen

De 52 vragen uit stap 8 over letterkaarten zijn afgehandeld. Zie [rapport](docs/13-uitvoeringen.md). Controleer vóór webshopgebruik de 5.787 fysieke bronstandaarden, de vier kaarten met meerdere gelijknamige productvermeldingen en de 579 zeldzaamheidswaarden None. Er staan 3.839 variantbeelden open, waaronder vier Poké Ball-beelden van me02.5. De 17 ontbrekende basisbeelden blijven apart. Gebruik variantOf, numberedVariants en keyAliases bij het inlezen.

## Stap 14 · Hercontrole

[Uitkomsten](docs/14-hercontrole.md) en [afzonderlijke import](data/imports/step14.json). Controleer vóór activering de 15 fysieke M26-kaarten en 2.097 Pocket-kaarten, inclusief P-A 101–117. Vul ontbrekende details, scans, officiële namen en uitvoeringen aan. Voorkom dubbele import bij nieuwe bronupdates. De 107 vergelijkingen uit stap 11 blijven behouden.

Bij stap 21–24 de suffixen opnemen in de zoektermen. Toon alle resultaten voor gedeelde codes 30C, HIF en B2. Maak Pocket niet standaard verkoopbaar als fysieke kaart. Kijk bij stap 19 naar de stempelpositie van Zekrom ex en de drie resterende productgroepen.

## Stap 15 · Beeldimport delen 5–7

[Overzicht](docs/15-beeldimport.md). De actieve lijst bevat nu 3.796 open variantbeelden, inclusief zes gevallen die pas bij een nieuwe bron of expliciete vraag opnieuw worden onderzocht. Twee daarvan zijn de gestempelde Lugia ex 082 in standaard- en Jumbo-formaat zonder bevestigde holo. Controleer of dit echt aparte drukken zijn. De Holofoil-beelden niet hergebruiken voor deze sleutels. De 25 Delta Reign-beelden zijn catalogusbeelden van Holofoil-producten. Controleer de door de bron gegenereerde normale uitvoering afzonderlijk voordat die als verkoopoptie wordt vrijgegeven.

## Stap 16 · Basisbeelden

Alle 17 basisbeelden zijn aangevuld. De 10 Sample-detailvragen blijven open. Nog 3.779 variantbeelden te onderzoeken. De losse import van stap 14 is niet inbegrepen. Voor stap 38 is een afzonderlijk probleem vastgesteld. De [eerdere automatische update](https://github.com/ZamexCards/TCGchecklist/actions/runs/49390319140) stopte op Conflicting feature bij base4-21, veld attacks. Vergelijk de nieuwe bron met de eerdere handmatige correctie voordat de wekelijkse update hervat wordt. De publicatie van stap 16 is geslaagd.

## Stappen 17 en 18 · Uitvoeringen

Van 3.779 naar 3.598 open variantbeelden. De [balpatronen](docs/17-balpatronen.md) zijn afgedekt voor alle geregistreerde Poké Ball- en Master Ball-uitvoeringen. De [holocontrole](docs/18-controle.csv) bevat 284 open vermeldingen. Zoek voor 85 gedeelde beelden een eigen scan, controleer 38 kandidaten visueel opnieuw en zoek aanvullend bewijs voor de 161 overige vermeldingen. De 10 Sample-detailvragen en de aparte import uit stap 14 blijven open.

## Stappen 19 en 20 · Promo’s en beeldcontrole

Na 46 toevoegingen en het terugzetten van 13 koppelingen blijven 3.565 beeldvragen open. De [inventaris van stap 19](docs/19-controle.csv) is een momentopname vóór stap 20. Gebruik data/research/open.json voor de actuele lijst. Zoek vervangende scans voor de [13 losgekoppelde uitvoeringen](docs/20-beeldcontrole.md). Houd de basisafbeelding herkenbaar als referentie. De 10 ontbrekende Sample-details en de aparte import van stap 14 blijven open.
