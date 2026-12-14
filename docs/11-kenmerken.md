# Stap 11 · Kaartkenmerken per kaarttype

14 december 2026 · [Databaseversie](https://github.com/ZamexCards/TCGchecklist/commit/12e5cc37ae74ac2cf79ab70c50bf87fc8eba6818) · [Wijzigingen per kaart](11-kenmerken.csv) · [Bronverschillen](11-bronverschillen.csv)

| Kaarttype | Gecontroleerd | Gewijzigd |
| --- | ---: | ---: |
| Pokémon | 20.264 | 2.232 |
| Trainer | 3.089 | 231 |
| Energie | 591 | 379 |
| Totaal | 23.944 | 2.842 |

Alle 218 Engelse sets zijn gecontroleerd. De wijzigingen raken 168 sets. Het aantal kaarten en de 37.998 uitvoeringen blijven gelijk. De controle omvat ook digitale Pocket-kaarten. De volledige database is automatisch gecontroleerd. Alleen bij geselecteerde kaarten zijn de scans beoordeeld.

## Wat is aangepast?

- Bij Pokémon zijn onder meer 874 stadiumvermeldingen, 27 evolutieverwijzingen, 5 HP-waarden, 21 typevelden, 36 zwaktes, 27 resistenties en 272 terugtrekvelden aangevuld of gecorrigeerd. De tien Sample-kaarten zijn gecontroleerd met de scans uit stap 10. Scizor ex vermeldt twee mogelijke voorgangers.
- Op 1.133 kaarten zijn de aanvalsgegevens aangepast. Dit omvat ook de schrijfwijze van schade, energiekosten, namen en de verwijdering van dubbele aanvallen. Een lege lijst bij een aanval geeft aan dat er geen energie nodig is. Bij twee Azurill-kaarten was de gratis aanval ook als Ability opgeslagen.
- Alle Trainers hebben een effecttekst. De 16 ontbrekende teksten zaten in de HeartGold & SoulSilver Trainer Kits. Er zijn 48 Trainer-subtypen toegevoegd. Bij 173 Trainers blijft het subtype leeg. Het gaat vooral om oudere kaarten zonder afzonderlijke aanduiding. De webshop kan daar de hoofdcategorie Trainer tonen.
- Alle energiekaarten zijn ingedeeld als normale of speciale energie. Bij 53 kaarten is dit aangepast. Alle speciale energiekaarten hebben een effecttekst. Oudere speciale Darkness Energy en Metal Energy zijn apart gehouden van basisenergie met dezelfde naam.
- Onterechte Pokémon-velden bij Trainer- en energiekaarten zijn opgeschoond. Fossielen met gedrukte HP en Trainers met een aanval of vermogen zijn behouden. Op 36 BREAK-kaarten en 28 My First Battle-kaarten is geen eigen terugtrekbedrag ingevuld. Een leeg bedrag mag de webshop niet automatisch als gratis weergeven.

De aantallen per veld overlappen. De [vier importbestanden](../data/imports/step11) bevatten per kaart de identiteit, oude en nieuwe waarden en bronverwijzingen. Bij 675 kaarten is een lokale scan met bestandshash gekoppeld. De Sample-scans zijn extern vastgelegd in stap 10. De import controleert de kaartidentiteit en stopt bij een onbekende afwijkende veldwaarde.

## Grenzen van de controle

Voor 20.232 kaarten kon de bestaande bronkoppeling worden vergeleken met [Pokémon TCG Data](https://github.com/PokemonTCG/pokemon-tcg-data/tree/90f27d0e14cefe48ccb2b8922a7a356b2fcf0072/cards/en). Voor 3.712 kaarten ontbrak die koppeling. De automatische controle vond geen ontbrekende verplichte velden volgens de controles in het script. Dit garandeert geen letterlijke overeenkomst van alle teksten met de fysieke kaarten.

De vergelijking van aanvallen en vaardigheden laat 107 kaarten met een verschil zien. Bij 49 gaat het om het aantal vaardigheden, onder andere doordat Ancient Traits apart worden opgeslagen in de tweede bron. Bij 5 verschilt het aantal aanvallen, onder andere door losse delen van Morpeko V-UNION. Bij de overige kaarten verschillen namen, schade of kosten. De Engelse scan kreeg voorrang bij tegenstrijdige gegevens. Controleer deze lijst bij stap 14 voordat een toekomstige import bestaande gegevens vervangt. De lijst betreft alleen de genoemde aanvals- en vaardigheidsvelden. Voorbeelden van andere afwijkingen zijn de vier delen van Mewtwo V-UNION met 310 gedrukte HP tegenover 300 in de tweede bron.

## Controle herhalen

Voer vanaf de hoofdmap de volgende opdrachten uit. De laatste opdracht gebruikt een lokale kopie van bovenstaande bronversie. Zonder bronmap controleert het script alleen de eigen gegevens.

```sh
python -m unittest discover -s tests
python scripts/validate_catalogue.py
python scripts/audit_images.py
python scripts/audit_card_features.py ../pokemon-tcg-data/cards/en --csv vergelijking.csv
```

Alle 30 tests, de cataloguscontrole en de beeldcontrole zijn geslaagd. De openbare export en index zijn vergeleken met de versie na stap 10. Kaart-ID’s, namen, nummers, illustratoren, zeldzaamheden en afbeeldingen bleven gelijk. De afzonderlijke onderzoekslijst bevat nog 3.879 punten, waarvan 3.845 variantafbeeldingen. De 107 vergelijkingsverschillen zijn apart gedocumenteerd.
