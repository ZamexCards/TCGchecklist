# Stappen 25 en 26 · Kaartzoeker en testresultaten

[Open de kaartzoeker](https://zamexcards.github.io/TCGchecklist/zoeken.html) of gebruik ‘Zoek in alle sets’ op de checklist. De startpagina toont Charizard als voorbeeld. ‘Wis alles’ geeft de fysieke catalogus weer. Pocket is apart te kiezen.

## Uitvoeringen bekijken

Zoek via één regel of de aparte invoervelden. De velden werken samen. De lijst toont 24 resultaten per pagina. Open een kaart en kies de uitvoering. De detailweergave vermeldt het type afbeelding en biedt een link die de kaart en uitvoering opnieuw opent. Er wordt geen voorraad of product opgeslagen.

Probeer [Charizard V](https://zamexcards.github.io/TCGchecklist/zoeken.html?query=BRS+017) en [Ho-Oh](https://zamexcards.github.io/TCGchecklist/zoeken.html?query=Ho-Oh+CRI). Ho-Oh heeft een catalogusbeeld, een reverse-voorbeeld en stempelvarianten waarvoor alleen het basisbeeld beschikbaar is.

## Zoekkwaliteit

De 17 tests controleren onder meer de zeven veldcombinaties, vier vrije invoervormen voor elk van de 23.996 kaarten, dubbele codes, foutieve combinaties en de scheiding tussen fysieke en digitale kaarten. Elke combinatie van unieke set-ID en oorspronkelijk nummer gaf bij de meting precies één kaart terug. Een vrije setcode kan meerdere sets opleveren. G1 verwijst naar Generations en Gym Heroes. Gebruik bij een vastgelegde keuze bijvoorbeeld `db.findCards({setId:'g1',number:'1'})`. Bewaar voor een concrete uitvoering de kaart-ID en uitvoeringssleutel samen.

## Snelheid in Chromium

Lokale HTTP-server met een index van 5.085.867 bytes. Na tien opwarmopdrachten zijn per profiel vijftig opdrachten gemeten, van verzenden tot de volgende animatieframe-callback. De eerste resultaten zijn gemeten vanaf de navigatie tot het eerste kaartelement. De tijden omvatten geen wachttijd tot alle afbeeldingen geladen zijn.

| Profiel | Eerste resultaten | Mediaan | 95e percentiel |
|---|---:|---:|---:|
| 1366 px, normale CPU | 332 ms | 16,8 ms | 20,3 ms |
| 375 px, CPU viermaal vertraagd | 689 ms | 17,4 ms | 90,1 ms |

Dit zijn lokale metingen. Op een echte telefoon hangt de laadtijd mede af van de verbinding en de cache. De browsertest controleert beide schermbreedtes, paginering, filters, uitvoeringen, gedeelde links en lege resultaten.

## Opnieuw uitvoeren

Draai `node --test tests/search*.mjs`. Start `python -m http.server 8125 --bind 127.0.0.1` vanuit de projectmap. Draai in een tweede terminal met Python Playwright en Chromium `python tests/check_search_ui.py` en `python tests/benchmark_search.py`. Stel CHROMIUM in als het uitvoerbare bestand niet op /usr/bin/chromium staat.
