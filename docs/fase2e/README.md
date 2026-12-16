# Fase 2E · Beheer van de kaartcatalogus

[Open de beheercontroles](https://github.com/ZamexCards/TCGchecklist/actions/workflows/beheer.yml) · [Weekupdate](https://github.com/ZamexCards/TCGchecklist/actions/workflows/update.yml) · [Nulmeting](nulmeting.md) · [Vervolg](../../VOLGENDE_STAP.md)

Het faseschema vermeldde automatisering, controles en beheer als één opdracht. De vier stappen hieronder beschrijven de uitvoering.

## 77 · Automatische controle

De bestaande maandagtaak haalt de brongegevens op om 04.17 UTC. De nieuwe taak draait na iedere afgeronde database-update op main en dagelijks om 08.37 UTC (09.37 Nederlandse wintertijd, 10.37 zomertijd). GitHub kan de start uitstellen. Via Run workflow kun je de controle tussendoor starten. De nieuwe taak leest alleen en overschrijft geen aanbod of catalogus.

## 78 · Controle van de publicatie

De taak vergelijkt de openbare checklist met de rapporten, zoekindex en taalkoppelingen op GitHub. Ze vergelijkt de Engelse reservekopie, Aziatische catalogusbestanden en gekoppelde kaart-ID’s in de preview met dezelfde bron. Ze controleert ook de aanwezigheid van de zoekbalk, de testwinkelknop en het weigeren van anonieme toegang tot de testwinkel.

Een mislukte database-update, een laatste succesvolle controle van negen dagen of ouder, een onbereikbare brontaal, onbeoordeelde naam- of nummerverschillen en afwijkende publicaties geven een rode taak. Bestaande hiaten zoals ontbrekende beelden blijven zichtbaar in het rapport. Een geslaagde taak zegt niets over de bereikbaarheid van iedere externe foto of de volledigheid van de bron.

## 79 · Rapport en herstel

Open de meest recente uitvoering en lees de samenvatting. Onder Artifacts staat het beheerbestand met rapport.md en bij geslaagde controle ook catalogus.zip. De bewaartermijn is ingesteld op 30 dagen. GitHub-meldingen volgen de persoonlijke instellingen van de beheerder.

Het archief bevat openbare zoekgegevens, koppelingen en controlerapporten. Originele scans, verkopersfoto’s, accounts, voorraad en orders vallen erbuiten. Gebruik voor de bronbestanden de betreffende Git-revisie.

1. Download bij een fout de laatste geslaagde uitvoering. Pak het buitenste archief uit.
2. Controleer vanuit de repository met `python scripts/operations.py --verify /pad/naar/catalogus.zip`. Gebruik Python 3.11 of hoger.
3. Pak de gecontroleerde kopie uit in een lege map. Vergelijk met de huidige data en de Git-revisie van de uitvoering. Herstel uitsluitend beoordeelde bestanden via een aparte branch en controleer de wijzigingen vóór publicatie.
4. Is alleen de preview verouderd, vernieuw dan de previewkopie vanuit de gecontroleerde database. Bij een bronstoring controleer je de weektaak en herhaal je die zodra de bron beschikbaar is. Herhaal daarna de beheercontrole.

## 80 · Acceptatie op 16 december 2026

[GitHub-uitvoering 49736883814](https://github.com/ZamexCards/TCGchecklist/actions/runs/49736883814) werd succesvol afgerond. De vijf fouttests controleren anonieme toegang, verouderde of mislukte taken, verschillende publicaties, beschadigde archieven en taalkoppelingen. Lokaal slaagden 48 van 48 publicatiecontroles. De herstelproef vergeleek alle 44 uitgepakte bestanden byte voor byte met de bron. Alle bestanden kwamen overeen.

De eerste uitvoering is door de codewijziging gestart. Het eerstvolgende geplande tijdstip en de eerstvolgende automatische vervolguitvoering liggen nog in de toekomst. De test met twee echte winkelaccounts uit fase 2D blijft open.
