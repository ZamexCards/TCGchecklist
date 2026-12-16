# Fase 2C · Buitenlandse kaarten en taalversies

16 december 2026 · [Databasewijziging](https://github.com/ZamexCards/TCGchecklist/commit/c14e883ba970b2cb63bb553ed2b4000415adfba3) · [GitHub-controle](https://github.com/ZamexCards/TCGchecklist/actions/runs/49725495586) · [Webshoppreview, getest op versie 39](https://zamexcards.zameykat.chatgpt.site)

Het faseschema vermeldde één gezamenlijke opdracht voor 59–68. De onderstaande indeling legt de uitvoering per onderdeel vast.

| Taal | Sets | Kaarten | Nieuw | Zonder beeld | Zonder taalkoppeling | Bronregels buiten catalogus |
|---|---:|---:|---:|---:|---:|---:|
| Japans | 82 | 9.287 | 4.319 | 0 | 3.679 | 4.074 |
| Koreaans | 6 | 578 | 288 | 0 | 4 | 0 |
| Traditioneel Chinees | 39 | 4.014 | 0 | 2.475 | 39 | 3.422 |
| Vereenvoudigd Chinees | 1 | 48 | 0 | 33 | 43 | 829 |
| Totaal | 128 | 13.927 | 4.607 | 2.508 | 3.765 | 8.325 |

## Uitvoering

59. De nulmeting telde 9.320 Aziatische kaarten. De twee Chinese taalversies houden eigen namen, nummers en beelden.
60. Voor 42 Japanse sets zijn 4.200 kaarten opgenomen. Namen en uitvoeringen komen uit TCGdex en cards-database/data-asia. Set, nummer en gedrukt totaal zijn vergeleken met [Pennysleeve](https://pennysleeve.app/sets/japanese/) via de [setlijst](../../data/imports/phase2c-japan.json). Eerste en laatste beeld per set zijn steekproefsgewijs gecontroleerd. SM7a blijft open wegens de afwijkende noemer 50 tegenover 60.
61. Voor M5 zijn de 118 Japanse kaarten vergeleken met [Pokémon Japan](https://www.pokemon-card.com/card-search/) groep 954. SV8-095 is aangevuld aan de hand van de officiële kaart 46435. ACE SPEC is alleen een referentie.
62. Voor Korea zijn SV5M (100), SV5a (96) en SV3a (92) toegevoegd. De namen zijn van de Koreaanse scans overgenomen. De [nummertabel](../../data/imports/phase2c-korean.json) bevat per Koreaanse positie het Japanse nummer, vanaf 1. De vergelijking van de illustraties gaf 29 verschuivingen. Details en uitvoeringen zijn afgeleid van de Japanse tegenhanger. Controleer de Koreaanse uitvoering vóór verkoop.
63. Voor Taiwan zijn 77 beelden uit SV5M en 14 uit SV6a toegevoegd na controle van setmarkering, naam, nummer en noemer in de [officiële kaartzoeker](https://asia.pokemon-card.com/tw/card-search/).
64. Voor CSMPiC zijn 025–034 en 044–048 gecontroleerd via [CN Card Supply](https://cncardsupply.com/card-library/simplified-chinese/set-abaffd3d01eafbf3ebbbfd43). De gedrukte naam 青绿的战略 op 032 staat in de [controlelijst](../fase2a/42-controle.csv). De weekcontrole accepteert alleen de vastgelegde afwijking.
65. De [koppelingen](../../data/language-links.json) omvatten 13.947 vermeldingen in 5.613 groepen. Alle eerdere groepen zijn behouden of uitgebreid. De zoekfunctie gebruikt bestaande namen in andere talen. Ontbrekende vertalingen blijven open.
66. De preview gebruikt dezelfde catalogi en Engelse reservekopie. Externe beeldadressen zijn begrensd per bron. Externe beschikbaarheid kan veranderen. De scans zijn geen eigen verkoopfoto’s.
67. De tien previewtests slaagden. Bij de lokale browsertest kwam SV5M 001 스라크 met foto en prijs bij de losse kaarten als Near Mint en afzonderlijk bij graded als PSA 10. De [zoektest](../../tests/check_shop_catalogues.mjs) vond alle 35.443 fysieke vermeldingen met set-ID, kaartnummer en naam. De 2.480 digitale Pocket-kaarten bleven uitgesloten.
68. De [kwaliteitscontrole](../../data/quality-report.json) en [weekvergelijking](../../data/weekly-review.json) houden resterende verschillen bij. De preview bewaart verkoopgegevens lokaal. De productiewebshop is ongewijzigd.

## Restlijsten van 16 december

- [4.713 nieuwe beeldadressen](68-toegevoegd.csv) bij 4.607 nieuwe en 106 bestaande kaarten.
- [2.508 kaarten zonder beeld](68-beeldvragen.csv) en [3.765 zonder gekoppelde taalversie](68-zonder-koppeling.csv). Deze lijsten kunnen overlappen.
- [8.325 TCGdex-bronregels buiten de catalogus](68-bronregels.csv). Controleer eerst markt, set en uitvoering. Een bronregel is niet noodzakelijk een unieke fysieke kaart. Omgekeerd staan 339 opgenomen Koreaanse kaarten buiten de Koreaanse bronlijst.

[Verder met stap 69](../../VOLGENDE_STAP.md)
