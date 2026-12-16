# Pokémoncatalogus en testwinkel · 16 december 2026

De [testwinkel](https://zamexcards.zameykat.chatgpt.site/catalogus) bevat 68.287 fysieke kaartvermeldingen in 630 sets. De 2.480 digitale kaarten blijven apart.

| Taal | Fysiek | Zonder beeldadres |
|---|---:|---:|
| Engels | 21.531 | 0 |
| Japans | 19.027 | 6 |
| Koreaans | 5.175 | 0 |
| Traditioneel Chinees | 13.421 | 13 |
| Vereenvoudigd Chinees | 9.133 | 135 |

## Aanvullingen en open werk

- [Zes sets](sets.csv) met 982 Koreaanse kaarten en hun symbolen. Er zijn 127 afwijkende broncodes. Het aantal werkelijk ontbrekende sets is onbekend door alternatieve codes, herhaalde bronlijsten en regionale verschillen.
- [Acht Japanse scans](beelden.csv) en vijf gecorrigeerde namen. Er ontbreken [154 beeldadressen](ontbrekend.csv). Bereikbaarheid van externe beelden kan veranderen.
- Het Japanse MC-logo is toegevoegd. [76 sets en 24 series](beeldmerken-open.csv) hebben nog geen eigen beeldmerk. De nieuwe Koreaanse Sword & Shield-serie telt mee.
- [712 nieuwe koppelingen](koppelingen.csv) op nummer, soort, HP en illustrator. 23.849 vermeldingen zitten in 8.825 groepen. Een losse vermelding heeft niet altijd een buitenlandse tegenhanger.
- [14 extra Engelse uitvoeringen](uitvoeringen.csv) met apart beeld. [1.609 uitvoeringen en drie illustratoren](onderzoek.csv) zijn nog onbevestigd.

## Automatisch onderhoud en synchronisatie

De [weekcontrole](https://github.com/ZamexCards/TCGchecklist/actions/workflows/update.yml) controleert op maandag om 04.17 UTC vijf bronnen en verwerkt nieuwe Engelse kaarten. Andere talen blijven onder beoordeling. De beeldcontrole neemt per ronde maximaal 100 adressen en 15 hercontroles mee. Alleen vooraf goedgekeurde vervangingen komen in aanmerking voor herstel.

Na tests en bestandscontrole bouwt scripts/shop_release.py een cumulatieve wijziging ten opzichte van shop-base-2q1.gz. Bij ontbrekende basiskaarten, ongeldige koppelingen of meer dan 4,8 MB stopt de publicatie. Maak bij die grens een nieuwe ingebouwde winkelbasis en versiecode. Wijzig de basis nooit los van de winkel.

De winkel controleert bij gebruik maximaal elke vijf minuten de versie, controlewaarde, aantallen en kaartgegevens. Bij fouten volgt na een minuut een nieuwe poging bij het volgende verzoek. De laatst geaccepteerde versie blijft beschikbaar, met de ingebouwde catalogus als reserve. Herlaad een open pagina om de nieuwe versie te zien.

De dagelijkse [beheercontrole](https://github.com/ZamexCards/TCGchecklist/actions/workflows/beheer.yml) vergelijkt de publicatie met GitHub en test de winkelversie en een echte kaartpagina. Bij succes wordt een gecontroleerde kopie van de catalogusgegevens 30 dagen bewaard. Dit archief bevat geen klantgegevens of complete beeldcollectie.
