# Stap 10 · Engelse kaartteksten

14 december 2026 · [111 kaarten per werkdeel met bron](10-kaartteksten.csv) · [Importregels](../data/imports/step10.json) · [Databaseversie](https://github.com/ZamexCards/TCGchecklist/commit/45366536a70816449ba4f1046fa1627bda6710ff)

De vijf werkdelen uit [de werklijst na stap 9](https://github.com/ZamexCards/TCGchecklist/blob/a8c8f5cd0c34eeb598e39e9539238f3604c5dbe9/data/research/batches.json) omvatten 25, 25, 25, 25 en 11 kaarten. Er zijn 169 aanvallen op 110 kaarten toegevoegd, inclusief energiekosten, schade en effecten waar van toepassing.

| Groep | Kaarten | Controle |
| --- | ---: | --- |
| Acht XY Trainer Kits | 100 | Aanvallen vergeleken met de Engelse scans en bestaande kaartgegevens. Noibat heeft Supersonic en Wing Attack. De twee versies van Fletchling hebben verschillende aanvallen. |
| New York Sample | 10 | De afzonderlijke Engelse scans met Sample-opdruk en nummer uit 093 tonen ook de HP, de Baby-regel van Pichu en de Poké-POWER Flatten van Machamp. |
| Darkrai & Cresselia LEGEND | 1 | De bovenste helft 30th-c-019 vermeldt de spelregel voor het combineren van de twee helften. De aanvallen staan op 30th-c-020. |

De herhaalbare import controleert de kaartidentiteit en stopt bij een afwijkende bestaande veldwaarde. Voor lokale scans wordt ook de bestandshash gecontroleerd. De externe Sample-scans zijn met URL en hash vastgelegd. De import downloadt die bij herhaling niet opnieuw.

## Controle

Alle 28 tests, de cataloguscontrole en de beeldcontrole zijn geslaagd. De openbare export en index bevatten dezelfde 23.944 kaart-ID’s als vóór stap 10. De catalogus telt 218 sets en 37.998 uitvoeringen. Het aantal open vragen daalde van 4.000 naar 3.879.

Er staan geen vragen meer open voor ontbrekende kaarttekst of HP. De controle op ontbrekende tekst zoekt Pokémon zonder aanval, vermogen én effect. Bij stap 11 moeten ook gedeeltelijk ingevulde kaarten worden gecontroleerd. De tien Sample-kaarten missen nog een volledig bronrecord en lokaal beeld.
