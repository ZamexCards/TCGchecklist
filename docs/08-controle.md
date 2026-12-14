# Stap 8 · Naam, nummer en zeldzaamheid

14 december 2026 · [Startversie](https://github.com/ZamexCards/TCGchecklist/commit/7e2d021f7fcc4d9c2fa58f228d38c7206609bb8b) · [Wijzigingen per kaart](../data/imports/step8.json)

Alle 23.944 kaartrecords zijn gecontroleerd op set, naam, nummer en zeldzaamheidsveld. De 218 sets verwijzen elk naar één van de 21 series. Er zijn 365 kaarten met 384 wijzigingen. Negentien kaarten kregen zowel een naamcorrectie als een andere zeldzaamheid. Bestaande kaart-ID’s, sorteernummers en scans zijn behouden.

| Veld | Aantal | Bewijs |
|---|---:|---|
| Naam | 49 | 48 gedrukte LV.X-aanduidingen en Imposter Professor Oak, Base Set 2, nummer 102 |
| Zeldzaamheid | 279 | 261 promo’s op basis van reeks en tweede catalogus, 16 fysieke kaarten op basis van scans en brongegevens en 2 digitale Wigglytuff ex met twee sterren |
| Gedrukt nummer | 56 | 30th Classic Collection, Celebrations Classic Collection en Unown ? |

## 8.1 · Vergelijking

[Overzicht per set](08-sets.csv). De kolom TCGdexNummer telt 23.919 overeenkomsten met kaartbestanden uit [TCGdex](https://github.com/tcgdex/cards-database/tree/110917524aefd6eee70d40e008e73bf629c227ff/data). De 25 andere records zijn twaalf genummerde Fighting Energy-kaarten in de Lycanroc Trainer Kit, tien [Sample-kaarten](07-aanvulling.md) en drie lettervarianten uit Unbroken Bonds. De Energy-nummers zijn visueel gecontroleerd. Voor Sample zijn de eerder opgehaalde individuele PkmnList-pagina’s opnieuw vergeleken. De lettervarianten zijn gekoppeld aan [Pokémon TCG Data](https://github.com/PokemonTCG/pokemon-tcg-data/tree/90f27d0e14cefe48ccb2b8922a7a356b2fcf0072/cards/en).

Bron2Nummer telt 20.642 overeenkomsten op set en genormaliseerd nummer in 177 gekoppelde sets. Dit is geen onafhankelijke bevestiging van elke eigenschap. De oorspronkelijke 357 signalen uit stap 4 zijn na de vier toevoegingen bij Unbroken Bonds opnieuw geteld. De [353 signalen vóór correctie](08-verschillen.csv) bevatten 132 nummers alleen in de tweede bron, 130 alleen lokaal en 91 naamverschillen. Vergelijking negeert accenten, interpunctie, hoofdletters en voorloopnullen. De tweede bron kan meerdere records per nummer hebben.

## 8.2 en 8.3 · Namen en nummering

De oorspronkelijke naam blijft bij de importregels beschikbaar voor herkenning van volgende updates. Voorbeeld van twee nummers op één kaart is 30th-c-001 met collectorNumber 4/102. De checklist en de printweergave gebruiken dit veld als het beschikbaar is. Anders blijft het bestaande nummer met de noemer uit de setgegevens gelden. Die noemer is bij promo’s soms de catalogusomvang. De zoekopdracht werkt binnen de gekozen set. De overkoepelende zoekfunctie volgt vanaf stap 21.

Voor 52 alternatieve Sun & Moon-nummers uit de tweede bron is de juiste uitvoering nog te verifiëren. De lijst staat onder “Controle uitvoering bij stap 13”. Maak geen extra exemplaren zonder beeld- en overlapcontrole. Bij ex10 staan de 28 Unown-vormen al in exu. De bronnen verdelen ook Aquapolis, promo’s en Classic Collections verschillend. Het dubbele nummer 60 bij Black Bolt staat in de tweede bron. De lokale kaarten 060 en 080 blijven gescheiden.

## 8.4 · Zeldzaamheid

[Vergelijkingslijst](08-rariteit.csv) bevat 2.058 afwijkende termen bij vergelijkbare namen en nummers na correctie. Verschillen in hoofdletters en woordvolgorde zijn buiten beschouwing gelaten. Een bron voegt soms eigenschappen van de druk toe, bijvoorbeeld Rare Holo tegenover Rare. Houd zeldzaamheid en druk apart. 579 records hebben de letterlijke waarde None, onder meer in Trainer Kits en Pocket. Dit kan betekenen dat er geen gedrukt zeldzaamheidssymbool bestaat. Laat dat per groep beoordelen voordat de webshop deze waarde toont.

## 8.5 en 8.6 · Controles

Alle set- en serieverwijzingen, de unieke sleutels binnen de sets, de kaartindex en de export zijn vergeleken. De import controleert ID, set, nummer en bekende bronnaam en geeft een foutmelding bij een onvoorziene nieuwe veldwaarde. Lokaal slaagden 24 tests en de validatie van 37.998 uitvoeringen en 25.947 afbeeldingsbestanden. In Chromium zijn Monferno, Charizard, Imposter Professor Oak, Torterra LV.X en Pokégear 3.0 gevonden binnen hun eigen set. De webshoppagina is niet gewijzigd.

[Publicatie](https://github.com/ZamexCards/TCGchecklist/actions/runs/49242229506) en [export](https://github.com/ZamexCards/TCGchecklist/commit/8afeda9dca62eb16d23febddd4ef3cab0e2010c1) gecontroleerd. De openbare index en download bevatten dezelfde 23.944 ID’s. Alle 384 veldwijzigingen zijn gecontroleerd in de openbare download en de namen en druknummers ook in de index. Daarnaast zijn alleen de archiveringstijden van 231 variantbeelden vernieuwd.
