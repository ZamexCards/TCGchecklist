# Stap 14 · Hercontrole op 14 december 2026

[Bronvergelijking per set](14-bronnen.csv) · [Import per set](14-import.csv) · [Afzonderlijke import](../data/imports/step14.json) · [Controlescript](../scripts/audit_step14.py)

## Actieve database

De [openbare export](https://zamexcards.github.io/TCGchecklist/data/exports/pokemon-en.json.gz) en alle 218 lokale setbestanden komen op alle kaartvelden overeen, afgezien van archiveringstijden. De 203 fysieke sets bevatten 21.516 kaarten. De 15 Pocket-sets bevatten 2.480 kaarten. De zoekindex, 38.045 uitvoeringen, seriekoppelingen, setdatums, 57 letterkoppelingen in beide richtingen en zes oude sleutels zijn gecontroleerd. De openbare beeldlijst bevat dezelfde 26.243 controlesommen als de lokaal gevalideerde bestanden. Dit was geen visuele controle van elk beeld.

De 37 tests en de catalogusvalidatie zijn geslaagd. Het controlescript leest standaard de lokale export. Geef als argument een map met dezelfde bestandsstructuur als data en de gedownloade openbare exportbestanden om de vergelijking met GitHub Pages te herhalen.

## Dekking van de bronnen

De vergelijking op set en genormaliseerd nummer gaf 23.919 treffers bij [TCGdex](https://github.com/tcgdex/cards-database/tree/110917524aefd6eee70d40e008e73bf629c227ff/data) en 20.694 bij [Pokémon TCG Data](https://github.com/PokemonTCG/pokemon-tcg-data/tree/90f27d0e14cefe48ccb2b8922a7a356b2fcf0072/cards/en). Samen dekken ze 23.974 nummers. De 22 uitzonderingen zijn twaalf afzonderlijk genummerde Fighting Energy-kaarten uit de Lycanroc Trainer Kit en tien Sample-kaarten. Zie ook [stap 8](08-controle.md) voor de andere nummering van Classic Collections en Unown. Een nummerovereenkomst bevestigt geen volledige kaarttekst. Alle [107 eerdere vergelijkingen](11-bronverschillen.csv) verwijzen nog naar de correcte kaart-ID en naam.

Voor Pocket zijn ook alle 2.480 actieve nummers gevonden in de afzonderlijke [Serebii-lijsten](https://www.serebii.net/tcgpocket/sets.shtml). Bij 19 kaarten in B2a staat ex in het veld suffix. De scans tonen dit achter de naam. Neem het mee in de zoekindex. De scans van B2a 088 en 105 tonen Team Star Grunt in het enkelvoud. P-A 037 is Cresselia ex. Bewaar deze namen ondanks de afwijkende lijst.

## Import apart gehouden

De 13 voorheen lege vermeldingen leveren 2.095 nummers op, verdeeld over 15 fysieke kaarten van M26 en 2.080 digitale kaarten uit twaalf sets. Promo A voegt nog 17 digitale nummers toe, 101 tot en met 117. De 2.112 combinaties van set en nummer zijn uniek en overlappen nergens met de actieve index. De import bewaart de bron per set en de kaartpaden, bij Pocket ook een zeldzaamheidspictogram en HP of trainercategorie. Ontbrekende HP-waarden zijn afgelezen van de afbeeldingen van [Eevee ex](https://www.serebii.net/tcgpocket/promo-a/109.jpg) en [Swanna ex](https://www.serebii.net/tcgpocket/ruleroftheskies/201.jpg).

De lijst voor [M26](https://pennysleeve.app/sets/english/mcdonald-s-collection-2026) komt voor de 15 nummers en namen overeen met [Pokellector](https://www.pokellector.com/McDonalds-Collection-2026-Expansion/?list_display=list). De bronnen geven verschillende releasedatums. Behoud de regionale onzekerheid. Controleer vóór activering per kaart identiteit, beschikbaarheid, spelling, volledige kenmerken, illustratoren en afbeeldingen. Controleer bij fysieke kaarten ook drukvarianten. Gebruik de bronpaden als onderzoeksverwijzing. Het bestand met status review_required is geen verkoopvoorraad.

## Uitvoeringen en zoekcodes

Bij Zekrom ex 034 is het verschil zichtbaar tussen de stempel rechts (TCGplayer 704471) en links (671743). De andere drie productgroepen blijven open. Rare Candy hgss2-82 deelt TCGplayer 480471 tussen twee regels. Controleer vóór samenvoegen het deck en de druk. Voor Charizard ex sv03-125 en Team Rocket’s Tyranitar sv10-096 bewijzen verschillende markt-ID’s op zichzelf geen andere uitvoering.

| Code | Mogelijke sets |
|---|---|
| 30C | 30th Classic Collection en 30th Celebration |
| HIF | Hidden Fates en Hidden Fates Shiny Vault |
| B2 | Base Set 2 en de digitale Fantastical Parade |

Gebruik set-ID en spel om de resultaten te onderscheiden. PFD blijft een alias van PAF voor Paldean Fates. BRS verwijst primair naar Brilliant Stars.

## Open punten

De actieve onderzoekslijst bevat 3.870 meldingen. Daarvan gaan er 3.839 over variantbeelden, 17 over basisbeelden, tien over kaartdetails, drie over illustratoren en één over My First Battle. De 34 aanwezige records van My First Battle zijn geen bewijs dat er 14 andere unieke kaarten ontbreken. De apart geïmporteerde nummers vallen buiten deze lijst.
