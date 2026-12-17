# ZamexCards · 2U · 17 december 2026

De fysieke catalogus groeide van 694 naar 766 sets en van 74.335 naar 76.841 kaartregels. Een kaartregel is een combinatie van taal, set en nummer. Dezelfde illustratie kan dus meerdere keren voorkomen. Digitale Pocket-kaarten vallen buiten deze telling.

| Taal | Nieuwe sets | Nieuwe kaartregels | Extra uitvoeringen bij hetzelfde nummer |
| --- | ---: | ---: | ---: |
| Japans | 15 | 595 | 44 |
| Vereenvoudigd Chinees | 57 | 1.911 | 0 |
| Totaal | 72 | 2.506 | 44 |

## Bronnen en grenzen

- [Sets en bronnen](sets.csv) en [kaartnamen, afbeeldingen en SHA-256](kaarten.csv). De Japanse nummering volgt de officiële kaartpagina’s van Pokémon Japan. De Chinese nummering en namen zijn vergeleken tussen SenseiSet en Dexli. Leestekens en het aanvullende professorlabel zijn bij de vergelijking genormaliseerd. Voor de Chinese sets is het kaarttype alleen ingevuld waar herkenbaar, met een generieke aanduiding voor de overige kaarten. Verdere metadata en uitgiftedatums ontbreken nog deels.
- Alle 2.550 beeldverwijzingen gecontroleerd op download, formaat en controlesom. Steekproeven zijn ook visueel beoordeeld. 2.542 unieke bestanden. Acht afbeeldingen van ongenummerde Chinese basisenergie komen in meer dan één product voor. 93 ongenummerde kaartregels kregen een interne lettercode. [Japanse beeldmerken](logos.csv) zijn lokaal opgeslagen. De nieuwe Chinese sets hebben nog geen setlogo.
- Bij CSVH5C is grasenergie eenmaal opgenomen. Dexli toont GAR en GRA, SenseiSet alleen GRA. Bij CSVH1C blijven de vier extra ongenummerde energiekaarten DAR, FIG, FIR en WAT buiten de import. Deze twee producten hebben volledige genummerde reeksen met een voorbehoud voor ongenummerde kaarten.
- [Controle van 104 promonummers](promos.csv). TCG Promos noemt voor MEP 118 een toekomstige datum. De overige 103 nummers zijn niet bevestigd in de gecontroleerde lijsten. De Taiwanese site gaf tijdens de controle HTTP 403 op een deel van de detailpagina’s. TT Poke was voor alle drie de reeksen beschikbaar. Geen promonummers aangemaakt op basis van een gat in de nummering.
- [Alle 428 onderzoekspunten uit 2T](vergelijking.csv). Voor 427 Japanse en Chinese vermeldingen is de onderliggende kaartlijst opgehaald. De Engelse Jumbo-groep vraagt een aparte vergelijking van formaten. Een sterke overlap betekent minimaal vier gelijke nummer-naamcombinaties en minstens 70% van de vergelijkbare bronregels. Dit is een aanwijzing voor handmatige controle, geen besluit om bestaande sleutels samen te voegen. De kolom lokale kandidaat geeft de beste overeenkomst, ook bij lage scores.

## Vervolg

Van de 427 Japanse en Chinese vermeldingen zijn er 355 over. Daarvan hebben 63 sterke overlap, 23 tegenstrijdige bronlijsten, 42 geen vergelijkbare nummering en één een voorlopige lijst. De overige 226 vragen verder brononderzoek. Dit aantal staat niet gelijk aan het aantal ontbrekende sets. Zie ook de [actuele cataloguscontrole](../../data/catalogue-followup.json).
