# Stap 13 · Uitvoeringen en koppelingen

[Controle per set](13-sets.csv) · [Letterkaarten](13-koppelingen.csv) · [Zeldzaamheid per groep](13-rariteit.csv) · [Open onderzoek](https://zamexcards.github.io/TCGchecklist/data/research/open.json)

Op 14 december 2026 zijn de 218 Engelse sets met kaarten gecontroleerd. De 13 vermeldingen zonder kaarten blijven buiten deze telling.

| Bereik | Kaarten | Uitvoeringen |
|---|---:|---:|
| Fysiek | 21.516 | 35.565 |
| Pocket | 2.480 | 2.480 |
| Samen | 23.996 | 38.045 |

## Zoekindex en kaartgegevens

De 52 letterkaarten uit de vergelijking van stap 8 hebben een eigen nummer, kaart-ID, bron, kaartgegevens en afbeelding. Vijf bestaande letterkaarten zijn eveneens gekoppeld. Zoek in de [index](https://zamexcards.github.io/TCGchecklist/data/cards-index.json) op set en volledig nummer inclusief letters. Het veld variantOf wijst naar de basiskaart. Via numberedVariants vind je de letterkaarten terug. Lees printings uit het setbestand en bewaar de combinatie van kaart-ID en key. Raadpleeg keyAliases voor oude verwijzingen. Zo houdt elke illustratie haar eigen gegevens.

Voorbeeld in Team Up (TEU) is Pokémon Communication 152 met 152a en 152b. De [oorspronkelijke bron](https://github.com/PokemonTCG/pokemon-tcg-data/tree/90f27d0e14cefe48ccb2b8922a7a356b2fcf0072/cards/en) geeft voor 152a een Portugese afbeelding. Alleen de Engelse [Oceania](https://pokumon.com/card/oceania-championships-pokemon-communication-152a-181-international-championships-oceania-special-print/) en [STAFF](https://tcgplayer-cdn.tcgplayer.com/product/211520_in_1000x1000.jpg) zijn gepubliceerd. De kaart 152b heeft eigen artwork van OOYAMA. De 53 gebruikte beeldbestanden staan met controlesommen in de import. De aanduiding Alternate legt geen onbevestigde glanssoort vast.

## Controle en beperkingen

- Zes dubbele bronregels op gym2-75, gym2-76, ex2-93, ex5-9, ex14-73 en ex15-89 zijn samengevoegd. Alle oorspronkelijke sleutels zijn behouden als sleutel of alias. De rekensom is 37.998 + 53 − 6 = 38.045.
- Bij sv10.5b-034, sv10-096, sv03-125 en hgss2-82 zijn verschillende productverwijzingen zichtbaar gemaakt. Die bewijzen op zichzelf geen afwijkende fysieke druk. Controleer dit voor verkoop.
- De opgegeven normale, holo-, reverse-, eerste editie- en W-promokenmerken zijn vergeleken met de uitvoeringen. Bij 5.787 fysieke en 2.480 digitale vermeldingen gebruikt de bron een gegenereerde standaardwaarde. Volledigheid van alle ooit verschenen drukken is daarmee niet bewezen.
- De 579 letterlijke None-waarden vallen in Trainer Kits (224), McDonald’s (166), Pocket (60) en overige sets (129). Laat de zeldzaamheid weg bij weergave zolang die onbevestigd is.
- Er zijn 25.781 uitvoeringen met een opgeslagen beeld en 8.425 met een gewone reverse-glanslaag. Speciale patronen krijgen geen nagemaakte afbeelding. Van 303 Poké Ball-vermeldingen hebben er 299 een afbeelding. De vier open nummers zijn me02.5 069, 071, 072 en 136. Alle 211 geregistreerde Master Ball-vermeldingen hebben een afbeelding. Dit is een controle op aanwezigheid.
- Van 3.870 open onderzoekspunten gaan 3.839 over variantbeelden. De overige punten betreffen basisbeelden, kaartdetails, illustratoren en de telling van My First Battle.

De 36 tests, catalogusvalidatie en vergelijking van oude kaart-ID’s, beelden, sleutels en kaartvelden zijn uitgevoerd. [Publicatieproces](https://github.com/ZamexCards/TCGchecklist/actions/runs/49343592297).
