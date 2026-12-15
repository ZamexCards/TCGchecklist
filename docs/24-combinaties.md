# Stap 24 · Kaarten zoeken met vrije invoer

Gebruik [de zoekmodule](../search/catalogue.mjs) met dezelfde index als [stappen 21–23](21-23-zoeken.md).

```js
const {loadCatalogue} = await import('https://zamexcards.github.io/TCGchecklist/search/catalogue.mjs')
const db = await loadCatalogue()
db.search('Charizard V BRS 017/172')
db.findCards({query:'234 Charizard ex', set:'PFD'})
db.findCards({set:'BRS', number:'TG01', name:'Flareon'})
```

| Velden | Vrije invoer |
|---|---|
| Set | BRS |
| Nummer | 017 |
| Naam | Charizard V |
| Set en nummer | BRS 017 |
| Set en naam | Charizard V BRS |
| Naam en nummer | 017 Charizard V |
| Alle drie | Brilliant Stars 017 Charizard V |

Vrije invoer ondersteunt onder meer een hekje, een schuine streep met het gedrukte setaantal, een komma, spaties en een streepje tussen setcode en nummer. Het programma controleert mogelijke interpretaties tegen de kaarten en ontdubbelt op kaart-ID. Bij dubbelzinnige termen kunnen meerdere kaarten passen. Gebruik aparte velden om een betekenis af te dwingen, bijvoorbeeld bij setnaam 151 tegenover kaartnummer 151, of bij MEW als setcode en Mew als kaartnaam. Een los getal wordt als nummer gelezen. Lege vrije invoer geeft geen treffers. Digitale kaarten vereisen een expliciete gamekeuze.

Voer na generatie van de index `node --test tests/search*.mjs` uit. De tests controleren de zeven combinaties in alle volgordes voor een voorbeeld en vier gecombineerde vormen voor iedere actieve kaart. De laatste controle meet of de juiste kaart voorkomt in de resultaten. Er kunnen ook andere geldige treffers zijn.
