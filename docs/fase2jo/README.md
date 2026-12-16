# ZamexCards · 2J t/m 2O

Stand op 16 december 2026. De [preview](https://zamexcards.zameykat.chatgpt.site/catalogus) bevat 66.514 fysieke kaartvermeldingen in 619 sets. De 2.480 digitale vermeldingen blijven apart. Per taal zijn er 21.531 Engelse, 18.919 Japanse, 3.510 Koreaanse, 13.421 traditioneel Chinese en 9.133 vereenvoudigd Chinese vermeldingen.

## 2J · Kaarten, namen en beeld

- [Twee Koreaanse sets](sets.csv) voegen 351 kaarten toe, inclusief geheime nummers. Zie [Pokémon Korea 151](https://pokemoncard.co.kr/card/551) en [SV3](https://pokemoncard.co.kr/card/558).
- [Naamcorrecties](namen.csv) omvatten onder meer 347 Japanse vermeldingen met een Engelse terugvalnaam. Bij 223 Chinese kaarten zijn gegevens aangevuld.
- Van 102 gemelde problemen zijn [99 adressen vervangen](beelden.csv) en is één bestaande Taiwanese scan gecontroleerd met een hogere bestandsgroottelimiet voor de officiële bron. Twee Japanse adressen gaven HTTP 403, ja:S12a-001 en ja:web1-001. [057/SV-P](https://asia.pokemon-card.com/tw/card-search/detail/9219/) heeft een officiële scan.
- [498 kaarten zonder beeldadres](ontbrekend.csv) staan los van de twee fouten. Bij 309 sets ontbreekt een eigen setlogo. Bij 25 combinaties van taal en serienaam ontbreekt een serielogo. Een symbool is geen garantie voor een volledig woordlogo.

## 2K · Uitvoeringen

De controle vergelijkt alle Engelse uitvoeringen met de onderzoekslijst. 25.525 hebben een catalogusbeeld en 8.425 gebruiken een reverse-effect. [1.630 bijzondere uitvoeringen](uitvoeringen.csv) houden een referentiebeeld tot er passend bewijs is. Er zijn geen nieuwe speciale scans goedgekeurd. De verkoper kan bij meer dan drie uitvoeringen op het label zoeken en moet de eigen kaart fotograferen.

## 2L · Talen

[1.153 koppelingen](taalkoppelingen.csv) zijn toegevoegd op basis van onder meer setcode, nummer, naam, illustrator en HP. Nu zijn 22.543 kaartvermeldingen ondergebracht in 8.787 groepen. De technische controle vond geen dubbele kaart-ID’s, ontbrekende kernvelden of ongeldige koppelingen. Daarmee zijn de vertalingen en alle optionele velden nog niet afzonderlijk inhoudelijk bevestigd. Drie illustratorvragen blijven open.

## 2M · Wekelijks onderhoud

De bestaande wekelijkse taak verwerkt Engelse aanvullingen en zet nieuwe bronsets en herkenbare nieuwe kaartnummers ter beoordeling klaar. Dubbele nummers uit de bron krijgen geen automatische goedkeuring. De 130 niet gekoppelde broncodes zijn geen bewijs dat er 130 sets ontbreken. Controleer eerst afwijkende codes, promo’s en overlap. Zie [onderhoud](../../data/maintenance.json) en [beheer](../fase2e/README.md). De nieuwe controles zijn lokaal uitgevoerd. De eerstvolgende geplande run moet nog plaatsvinden.

## 2N · Webshop

De verkoper kiest een kaart en uitvoering. De server leest kaartgegevens uit de eigen catalogus. De kaartpagina filtert beschikbare artikelen op losse of graded kaarten. Het afgeschermde beheer toont de dekking per taal, serie en set, met een zoekveld en filter voor open punten. De GitHub-rapporten hebben de toegangsrechten van de repository. Nieuwe gegevens in GitHub vereisen ook een bijgewerkte preview voor de ingepakte catalogus.

## 2O · Testen en latere overgang

33 lokale webshoptests geslaagd, inclusief proefaanbod met Near Mint en PSA 10, toegangscontrole, voorraad, gescheiden verkopers en sitemap. Geen echte bestelling of betaling. De preview houdt noindex. Op een lokaal gesimuleerd HTTPS-domein geeft de sitemap een index met twee deelbestanden van maximaal 40.000 adressen. Er is geen domein overgezet of aanmelding bij Google gedaan.

Voor een latere overstap eerst de open beeld- en bronvragen beoordelen, de accounts en checkout in de beoogde omgeving testen en de oude URL’s en redirects controleren. Pas na aparte toestemming de productieomgeving en CATALOGUE_ORIGIN instellen, canonieke adressen en robots.txt opnieuw controleren en de sitemap aanbieden.
