# Fase 2F · aanvulling na 2F-B · 16 december 2026

De fysieke catalogus groeide van 53.072 naar 56.701 vermeldingen in 522 sets. De 2.480 digitale Pocket-kaarten tellen apart. Een vermelding in een andere taal telt afzonderlijk. De voorraad van verkopers blijft ongewijzigd.

| Taal | Nieuwe sets | Nieuwe kaarten | Totaal sets | Totaal kaarten | Zonder beeldadres |
|---|---:|---:|---:|---:|---:|
| Engels | 0 | 0 | 204 | 21.531 | 0 |
| Japans | 3 | 244 | 137 | 13.968 | 401 |
| Koreaans | 1 | 774 | 12 | 1.985 | 0 |
| Traditioneel Chinees | 22 | 2.415 | 122 | 11.265 | 9 |
| Vereenvoudigd Chinees | 1 | 196 | 47 | 7.952 | 354 |

## Bronnen en zoekfunctie

- [Wijzigingen per set](aanvullingen.csv) omvatten ook 7.836 extra beeldadressen voor bestaande vermeldingen. [Setbeelden](setbeelden.csv) onderscheiden verpakkingen en setsymbolen.
- Engels. Tien Sample-kaarten zijn aan de lokale scans getoetst. My First Battle heeft 34 verschillende nummers en 48 uitvoeringen.
- [Japan](https://www.pokemon-card.com/card-search/) omvat nu ook SVM, SVJL en SVJP en de aanvulling op WCS23. Voor [196 namen](namen.csv) is het soortnummer vergeleken met [PokéAPI](https://github.com/PokeAPI/pokeapi/blob/master/data/v2/csv/pokemon_species_names.csv) en de Engelse naam. Eerdere namen blijven zoekbaar. Neo4 nummer 024 verwijst naar 229.
- [Korea](https://pokemoncard.co.kr/cards/detail/BS2026001001) bevat nu MC met acht ongenummerde vermeldingen.
- [Taiwan](taiwan.csv) is aangevuld met officiële setlijsten, TCGdex en [TT Poke](https://www.tt-poke.com/zh-TW/products/raw-card/tc-sv-p) met Hongkongse kaartbeelden. SH heeft noemer 053. Bij [vier afwijkende namen](bronverschillen.csv) is de bestaande naam behouden.
- [Gem Pack Vol. 7](https://www.pokemon.cn/tcg/product/24281.html) verscheen op 6 november 2026. De [kaartlijst](https://www.tt-poke.com/zh-TW/products/raw-card/sc-cbb7c) bevat 28 groepen van zeven. Zoek bijvoorbeeld op CBB7C 01 01/07.
- 17.927 vermeldingen zijn gekoppeld in 7.060 taalgroepen. Toegevoegde koppelingen vereisen overeenkomst van setcode, nummer, illustrator en HP. Een overeenkomst blijft een aanwijzing en kan nader beeldonderzoek vereisen.

## Grenzen en open werk

De [kwaliteitscontrole](../../data/quality-report.json) en de vergelijking met de website omvatten alle 56.701 fysieke vermeldingen. De wekelijkse controle signaleert nummergaten en ontbrekende beeldadressen. Draai vanuit de repository `python scripts/catalogue_gaps.py` om [nummers](nummers.csv), [uitzonderingen](uitzonderingen.csv) en [ontbrekende beelden](beelden.csv) opnieuw te bepalen.

Geen onverklaarde gaten binnen de gecontroleerde numerieke noemers. Deze controle zegt niets over volledig ontbrekende sets, promo's zonder noemer, samengestelde nummers of extra kaarten boven de noemer. Externe scans zijn niet stuk voor stuk visueel bevestigd. Sommige referenties hebben nog geen kaarttype, HP of illustrator.

Nog te onderzoeken zijn 764 Aziatische beeldadressen, [1.660 Engelse uitvoeringsbeelden](uitvoeringen.csv), drie [illustratorvermeldingen](../../data/research/open.json) en een eigen logo voor Sample. De praktijkproef met accounts, Google en het domein volgen later.
