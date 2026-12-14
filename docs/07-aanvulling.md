# Stap 7 · Engelse sets en ontbrekende kaarten

14 december 2026 · [MEP-import](https://github.com/ZamexCards/TCGchecklist/commit/8f6962398c97cd4dfcdd79815abb022a6cb73965) · [Aanvullingen](https://github.com/ZamexCards/TCGchecklist/commit/86b8057d13177d444280610c7abf1268fef82d61) · [Gegenereerde database](https://github.com/ZamexCards/TCGchecklist/commit/82bd48ce6a5276e69d1c36a62a1d53970038e2cb)

| Reeks | Voor | Na | Controle |
|---|---:|---:|---|
| MEP | 112 | 119 | [111–117](04-nummers.md) met Engelstalige details, nog zonder scan |
| Unbroken Bonds | 234 | 238 | 182a, 182b, 189a en 195a met visueel gecontroleerde scans |
| Sample | 0 | 10 | Nummering uit 093, tien demonstratiekaarten uit New York, augustus 2002 |
| Alle sets | 23.923 | 23.944 | 218 sets, 37.998 uitvoeringen |

De 346 eerdere records in MEP en Unbroken Bonds zijn ongewijzigd teruggevonden in de nieuwe export. Alle kaart-ID’s in de [MEP-lijst](https://api.tcgdex.net/v2/en/sets/mep) en [Unbroken Bonds](https://api.tcgdex.net/v2/en/sets/sm10) zijn aanwezig. De tweede lijst heeft 235 kaarten inclusief 195a. De drie overige lettervarianten staan in [Pokémon TCG Data](https://github.com/PokemonTCG/pokemon-tcg-data/blob/90f27d0e14cefe48ccb2b8922a7a356b2fcf0072/cards/en/sm10.json). De scans zijn gearchiveerd met bron en hash.

[Sample](https://api.tcgdex.net/v2/en/sets/sp) heeft bij TCGdex alleen groepsgegevens. De tien namen en nummers komen van [PkmnList](https://pkmnlist.com/e-card/e-reader-sample-cards/) en [Hey Cool Binder](https://heycoolbinder.com/set/ecardp). De Engelstalige prototypes hebben eigen teksten en nummers. Geen informatie van Expedition overgenomen. Controleer in stappen 8–13 de ontbrekende kenmerken, waaronder HP, illustrator en aanvallen. Gebruik sp als intern ID. Het is geen bevestigde officiële afkorting.

## Bestaande groepen

[Verwijzingen](../data/special-collections.json) naar bestaande records voorkomen dubbele voorraad. De drie groepslijsten van TCGdex geven zelf geen individuele kaarten terug. Gebruik voor uitvoeringen steeds het paar cardId en variantKey.

- [W Promotional](https://bulbapedia.bulbagarden.net/wiki/W_Promotional_cards_%28TCG%29) omvat zeven overeenkomende stempeluitvoeringen.
- Radiant Collection omvat RC1 tot en met RC25 binnen Legendary Treasures (bw11). De RC-nummers van Generations blijven apart.
- 218 Jumbo-uitvoeringen bij 210 kaart-ID’s. Alle 147 Engelse kaartlinks uit de geraadpleegde [Dexli-pagina](https://dexli.st/finishes/jumbo) zijn na normalisatie teruggevonden. De 160 in de lege [TCGdex-groepslijst](https://api.tcgdex.net/v2/en/sets/jumbo) zijn niet individueel vergelijkbaar. Volledigheid van alle ooit uitgegeven Jumbo’s blijft onzeker.

## Resterende aandachtspunten

[My First Battle](https://api.tcgdex.net/v2/en/sets/mfb) geeft 48 als totaal en noemt 34 kaarten. Alle 34 staan lokaal. Ook [Ninepockets](https://www.ninepockets.app/sets/my-first-battle/) vermeldt 34. Geen betrouwbare kaartidentiteiten voor 35–48 gevonden. Behoud de waarschuwing.

De imports draaien vóór het genereren van de export. De aanvullende tests controleren de identiteit en de groepskoppelingen. Lokaal zijn 21 tests geslaagd en 25.947 afbeeldingsbestanden gevalideerd. Er ontbreken 17 basisafbeeldingen. De 17 vallen ook onder het onderzoek naar uitvoeringen. Tel deze aantallen niet bij elkaar op. De groepslijst is een momentopname voor latere zoekintegratie.

[Publicatie geslaagd](https://github.com/ZamexCards/TCGchecklist/actions/runs/49230284140). De openbare setbestanden, 23.944 ID’s in de index en de gzip-export en de hashes van alle vier nieuwe scans zijn gecontroleerd.
