# Fase 2F · 16 december 2026

De centrale fysieke catalogus groeide van 35.443 naar 52.190 kaartvermeldingen. De preview had de 15 Engelse M26-kaarten al lokaal. Per taal telt een kaart één keer per set en catalogusnummer. Er zijn 480 fysieke sets. De 2.480 digitale Pocket-kaarten blijven apart.

| Taal | Nieuwe sets centraal | Nieuwe kaarten centraal | Sets nu | Kaarten nu | Zonder beeldadres |
|---|---:|---:|---:|---:|---:|
| Engels | 1 | 15 | 204 | 21.531 | 0 |
| Japans | 47 | 4.254 | 129 | 13.541 | 2.542 |
| Koreaans | 1 | 165 | 7 | 743 | 0 |
| Traditioneel Chinees | 55 | 4.608 | 94 | 8.622 | 5.625 |
| Vereenvoudigd Chinees | 45 | 7.705 | 46 | 7.753 | 171 |

## Bronnen en keuzes

- [Import per set](import.csv) en [centrale controle](../../data/quality-report.json). M26 is opgenomen in de zoekindex, export en beeldopslag. SV5K bevat nu 100 nummers, SV8 138 en S8b 184. Samengestelde kaarten delen soms een scan. De Koreaanse M6a heeft ook 029 en beide helften van 151–152.
- De officiële zoekers van [Japan](https://www.pokemon-card.com/card-search/), [Taiwan](https://asia.pokemon-card.com/tw/card-search/) en [Korea](https://pokemoncard.co.kr/cards) zijn aangevuld met [TCGdex](https://github.com/tcgdex/cards-database). Oudere referenties zonder scan gebruiken het catalogusnummer. Dit kan afwijken van de gedrukte nummering. De verkoper ziet hiervoor een melding.
- [CN Card Supply](https://cncardsupply.com/card-library/simplified-chinese) en Laijika leveren referenties voor vereenvoudigd Chinees. De vier 151C-bronlijsten 旅, 望, 惊 en 聚 zijn samengevoegd op nummer en uitvoering. De 192 nummers hebben overeenkomende namen. Gem Packs gebruiken deel en volgnummer samen, met de noemer per kaart. Twee onzichtbare tekens zijn verwijderd uit de namen bij CSM1aC 136 en CS5bC 126.
- De import vulde 214 bestaande beeldvelden aan. Externe beeldadressen en de details van alle uitvoeringen zijn niet afzonderlijk bevestigd. Het toevoegen van een referentie maakt geen verkoopaanbod aan.

## Open voor vervolg

1. [Nummercontrole](nummercontrole.csv) geeft mogelijke gaten binnen de noemer. Bevestig nummering vóór aanvulling. Voor Taiwan blokkeerde de bron een deel van de detailpagina’s (HTTP 403), met name M1L, M1S, M2, M2a, SV11B en SV11W. Controleer ook geheime kaarten boven de noemer en ongenummerde promo’s.
2. [Bronverschillen](bronverschillen.csv) telt 950 regels uit de eerdere 8.325 zonder gelijke ID en naam. Vereenvoudigd Chinese SV-codes kunnen andere marktversies aanduiden. Geen automatische vertaling of koppeling. Controleer oudere Koreaanse sets, nieuwe releases, specifieke promo’s en alternatieve uitvoeringen tegen onafhankelijke lijsten.
3. [Ontbrekende beeldadressen](beeldvragen.csv) en [Engelse onderzoeksvragen](../../data/research/open.json) staan apart. My First Battle heeft 34 geregistreerde nummers bij een bronwaarde van 48. Bij Sample zijn er tien kaarten met niet-opeenvolgende nummers. Neem geen fictieve nummers op om een totaal te bereiken.
4. De interne zoekcontrole vindt alle 52.190 fysieke ID’s met set, nummer en naam. Er is geen volledige externe dekkingsgarantie. Bestaande taalverbanden zijn behouden. Nieuwe koppelingen, aanvullende logo’s en wekelijkse externe vergelijking blijven open. Praktijkproef, Google en domein volgen later.
