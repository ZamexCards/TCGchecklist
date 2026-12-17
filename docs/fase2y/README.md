# Controle van de open punten · 17 december 2026

De fysieke catalogus bevat 85.540 kaartregels in 999 sets. De kaartnummers en de uitvoeringen zijn ongewijzigd.

## Beelden in het setmenu

Voor de resterende 79 sets bevat [beelden.csv](beelden.csv) de bron, de identiteit en de SHA-256 van het gekozen voorbeeld. 75 afbeeldingen tonen een kaart uit de betreffende set. Vier afbeeldingen tonen één product uit de Chinese productgroep (CSEC, CSFC4, CSVE1C1 en CSVE2C1). De verpakking vertegenwoordigt bij die laatste twee de eerste helft van de groep. De voorbeelden zijn geen officiële setlogo’s.

Het menu gebruikt het bestaande beeldveld. De herkomst staat in shop-art.json onder artKind en artSourceId. Het rapport catalogue-followup.json houdt de sets met een voorbeeld apart bij onder setArtExamples. Bij vervanging door een eigen setlogo moeten ook het type en de voorbeeldverwijzing worden bijgewerkt.

## Bronnen die nog geen uitsluitsel geven

- **CSVL2C** — [52Poké](https://wiki.52poke.com/wiki/游历专题包（TCG）) onderscheidt acht ongenummerde basisenergieën. Bij [TT Poke](https://www.tt-poke.com/zh-TW/products/raw-card/sc-csvl2c) ontbreken de acht beelden. De [Chinese gegevensverzameling](https://github.com/duanxr/PTCG-CHS-Datasets) bevat voor dit product 139 kaarten. De scans 132–139 blijven uitsluitend bij de genummerde kaarten.
- **Illustratoren** — [Ancient Mew](https://bulbapedia.bulbagarden.net/wiki/Ancient_Mew_%282nd_Movie_promo%29), [Imakuni?](https://bulbapedia.bulbagarden.net/wiki/Imakuni%3F_%28Generations_63%29) en [Detective Pikachu SM170](https://bulbapedia.bulbagarden.net/wiki/Detective_Pikachu_%28Detective_Pikachu_10%29) blijven zonder bevestigde naam. Ook TCGdex bevat voor deze drie kaart-ID’s geen vermelding.
- **M7a** — [Dexli](https://dexli.st/sets/japan/m7a) en [Bill’s Archive](https://billsarchive.com/mega-x-mega-parade.html) tonen alleen de voorlopige nummers 208, 214, 217 en 218. De volledige lijst en de verschijningsdatum zijn niet bevestigd.

## Dagelijkse controle

Het bestaande [beheerrapport](https://github.com/ZamexCards/TCGchecklist/actions/workflows/beheer.yml) vergelijkt de M7a-links op Dexli, de acht beeldvelden op TT Poke en drie illustratorvelden op TCGdex met de bovenstaande situatie. Het vermeldt mogelijke wijzigingen en onbereikbare bronnen afzonderlijk. Dit is een signaal voor handmatige beoordeling. Er worden geen onbevestigde kaarten, afbeeldingen of namen geïmporteerd.
