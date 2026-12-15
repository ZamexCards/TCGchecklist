# Stappen 21–23 · Pokémon-kaarten zoeken

De [index](https://zamexcards.github.io/TCGchecklist/data/search-index.json) hoort bij de [zoekmodule](https://zamexcards.github.io/TCGchecklist/search/catalogue.mjs). De module is bedoeld voor de webshop. Het verkoopformulier volgt later in het stappenplan.

## 21 · Index

De import van beoordeelde afbeeldingen bouwt de index direct na de catalogusexport. Handmatig kan dit met `python scripts/build_search_index.py`. De index bevat de 218 actieve sets, 23.996 kaarten en 38.045 uitvoeringen. De 13 sets zonder actieve kaartgegevens en de nog niet beoordeelde nummers uit stap 14 vallen buiten de zoekresultaten.

Gebruik een kaart-ID en de bijbehorende uitvoeringssleutel samen. De uitvoeringssleutel is op zichzelf niet uniek. Per kaart bevat `variants` voor elke sleutel een lijst met het label, de weergavemodus en het eventuele afwijkende beeldpad. Bij `catalogue_image` zonder afwijkend pad geldt het basisbeeld. Bij `reference_only` is dat alleen een referentie. Bij `reverse_overlay` is de glans een effect. Gebruik `set.path` ten opzichte van de catalogusroot om de volledige kaartgegevens op te halen.

## 22 · Set en serie

Standaard zoekt de module in de 21.516 fysieke kaarten. Kies `game: 'pokemon-tcg-pocket'` voor de 2.480 digitale kaarten of `game: 'all'` voor beide. Een exacte code of setnaam gaat voor een gedeeltelijke setnaam. Bij gedeelde codes blijven alle passende sets beschikbaar. De officiële code krijgt voorrang. Een serie accepteert de naam of de serie-ID.

| Invoer in het setveld | Uitkomst |
|---|---|
| BRS | Brilliant Stars en de bijbehorende Trainer Gallery |
| Brilliant Stars | Alleen de hoofdset |
| BRS:TG | Alleen de Trainer Gallery |
| PFD of PAF | Paldean Fates, met PAF als officiële code |
| 30C | Beide gelijk gecodeerde jubileumsets |

## 23 · Naam en nummer

De naamzoeker accepteert delen van een naam en zet volledige overeenkomsten bovenaan. Hoofdletters, accenten en leestekens hebben doorgaans geen invloed. De geslachtstekens van Nidoran blijven onderscheidend. Nummers blijven als tekst bewaard. Bij vergelijking mogen voorloopnullen weg. Een noemer na een schuine streep wordt getoetst aan het gedrukte setaantal.

Voer dit voorbeeld uit in een JavaScript-module of browserconsole.

```js
const {loadCatalogue} = await import('https://zamexcards.github.io/TCGchecklist/search/catalogue.mjs')
const db = await loadCatalogue()
db.findSets({series: 'Sword & Shield'})
db.findCards({set: 'BRS', number: '017/172'}) // Charizard V
db.findCards({set: 'PFD', number: '234/091'}) // Charizard ex
db.findCards({set: 'BRS', number: 'TG01'}) // Flareon
db.findCards({name: 'Mr Mime'})
```

Draai `python -m unittest discover -s tests` en na generatie `node --test tests/search.test.mjs`. De zoektests doorlopen alle setnamen, codes, aliassen en serienamen en controleren of elk oorspronkelijk nummer de bijbehorende kaart terugvindt.
