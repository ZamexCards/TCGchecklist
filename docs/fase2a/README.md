# Fase 2A · Kaartgegevens en sets

15 december 2026 · [Startversie](https://github.com/ZamexCards/TCGchecklist/commit/5b517cd3525e85ecf2ee1826f62c3b8dab8d2104) · [Setzoeker](https://zamexcards.github.io/TCGchecklist/sets.html)

De acht controles zijn uitgevoerd. De volledige dekking van alle ooit verschenen kaarten en drukken is nog niet aangetoond. Er zijn geen nieuwe verkoopkaarten geactiveerd. De twee aangemelde toekomstige sets staan los van de actieve zoekindex.

## 41 · Nulmeting

[Per set](41-nulmeting.csv) · 203 fysieke sets met 21.516 Engelstalige kaarten en 15 Pocket-sets met 2.480 kaarten. Alle 23.919 Engelse kaart-ID’s uit de [TCGdex-lijst](https://api.tcgdex.net/v2/en/cards) waren aanwezig. De 77 extra lokale records blijven behouden. De kolom zonder zeldzaamheid telt lege velden. Zie stap 47 voor de tekstwaarde None.

## 42 · Namen en nummers

[56 gecontroleerde combinaties](42-controle.csv) · 49 Engelse namen komen overeen met de [eerdere correcties](../../data/imports/step8.json). De zeven Koreaanse namen zijn opnieuw gelezen op de scans van SV4K, SV4M en SV5K. De [weekcontrole](../../scripts/weekly.py) vergelijkt taal, ID, beide namen en beide nummers. Alleen een exacte combinatie met bronvermelding komt in reviewedDifferences terecht. Een verandering aan één kant komt opnieuw in changed. De [eerste automatische hercontrole](https://github.com/ZamexCards/TCGchecklist/actions/runs/49642776103) meldde 49 en 7 beoordeelde verschillen en nul onbeoordeelde.

## 43 · Veertien bronvragen

[Bevindingen met scancontrolesommen](../../data/imports/phase2a-review.json)

- Tien Sample-kaarten hebben lokaal naam, nummer, HP, type, aanvallen en illustrator. De externe detailrecords ontbreken nog. De review bewaart de lokale herkomst en gecontroleerde velden.
- Ancient Mew, Imakuni? en Detective Pikachu SM170 hebben op de gecontroleerde beelden geen leesbare illustratorvermelding. De maker blijft onbekend.
- [My First Battle](https://api.tcgdex.net/v2/en/sets/mfb) vermeldt 48 en somt 34 kaarten op. Ook [CardNomi](https://cardnomi.com/cards/sets/en/mfb) eindigt bij 34. Er is geen bewijs voor 14 extra unieke nummers.

De 14 bronmeldingen blijven zichtbaar. Archivering bij de externe bron en lokale inhoud zijn afzonderlijke controles.

## 44 · Logo’s

[Controle van 231 setvermeldingen](44-logos.csv) · Alle 230 aanwezige bestanden zijn gedecodeerd, gemeten en gehasht. Er zijn 204 verschillende bestanden naar inhoud. De catalogus onderscheidt 221 logo’s, acht verwijzingen naar een hoofdlogo en één setmerk. Bij Sample is geen afzonderlijk logo bevestigd. Het gaat om bestandscontrole, geen visuele identificatie van ieder logo. De twee nieuwe aankondigingen volgen bij stap 48.

## 45 · Nummers en Secret Rares

[218 sets](45-nummers.csv) · [Vergelijking met Pokémon TCG Data](45-bronverschillen.csv) · [Nummers boven het referentietotaal](45-boven-settotaal.csv)

De 23.996 lokale kaartnummers zijn per set uniek als tekst. Van de 2.737 zuiver numerieke nummers boven het referentietotaal zijn sommige promo’s of digitale kaarten. Alleen de zeldzaamheidswaarde Secret Rare telt in stap 47 als zodanig. Voorvoegsels en letters blijven behouden. Bij Aquapolis bestaan 50, 74, 95 en 103 als a- en b-varianten. Sample gebruikt een selectie uit een andere nummerreeks.

De [tweede bron](https://github.com/PokemonTCG/pokemon-tcg-data/tree/90f27d0e14cefe48ccb2b8922a7a356b2fcf0072/cards/en) is via de [setkoppelingen](../02-sets.csv) in omgekeerde richting gecontroleerd. De actuele setlijst was identiek aan de gebruikte bronversie. Van 20.776 regels kloppen 20.654 direct na normalisatie van leestekens, hoofdletters en voorloopnullen. Bij 51 staat de naam elders in de set, 42 wijken op naam af en 29 missen een directe koppeling. Daarvan staan de 28 Unown-vormen in exu en Palkia LV.X onder 30th-c-022 met gedrukt nummer 106/106. Een gelijke naam alleen bewijst geen gelijke druk.

Van de 2.041 externe nummers boven het lokale referentietotaal komen 1.999 direct overeen. 36 volgen de afwijkende nummering van de twee Classic Collections. Vijf verschillen door trainersnamen tussen haakjes. De laatste is Palkia. Er is uit deze vergelijking geen extra unieke Secret Rare bevestigd.

## 46 · Promo’s en bijzondere collecties

[Elf reeksen](46-promos.csv) · [Kandidaten met bronlinks](46-kandidaten.csv) · [250 gecontroleerde koppelingen](46-collecties.csv)

Bij [Pokellector](https://www.pokellector.com/sets) zijn 1.388 genummerde regels vergeleken na normalisatie van reeksvoorvoegsels en voorloopnullen. 1.385 nummers zijn teruggevonden. MEP 125 Tynamo, 126 Wimpod en 127 Riolu staan apart tot uitgave en kaartgegevens bevestigd zijn. MEP 118 en 119 blijven onbevestigd. Museum en 120 zijn aanwezig. Ongenummerde kaarten en exclusieve productuitgaven kunnen in de vergelijkingsbron ontbreken.

Alle zeven W Promo-koppelingen, 218 Jumbo-koppelingen en 25 Radiant Collection-verwijzingen leiden naar een bestaande kaart en, waar opgegeven, de betreffende uitvoering. Dat zijn koppelingen, geen aantallen unieke kaarten.

## 47 · Uitvoeringen en zeldzaamheid

[Per set](47-varianten.csv) · [Zeldzaamheden](47-zeldzaamheid.csv)

Alle 38.045 uitvoeringen hebben een naam en unieke sleutel binnen de kaart. Alle opgegeven variant-ID’s zijn teruggevonden. Er zijn 26.055 catalogusbeelden, 8.425 gewone reverse-weergaven met glanslaag en 3.565 verwijzingen waarvoor een eigen beeld ontbreekt. Die beeldvragen gaan naar fase 2B. De technische controle bewijst niet dat alle fysieke drukvarianten bekend zijn.

604 kaarten hebben de waarde Secret Rare. Bij 579 vermeldingen staat None. Van acht mogelijke aanvullingen uit de tweede bron hadden zes een afwijkende kaartnaam. Bij Rhyhorn 8/12 en Charmeleon 3/12 bevestigt de scan geen afzonderlijk zeldzaamheidssymbool. Er zijn geen waarden geraden.

## 48 · Recente en aangekondigde sets

[Releases en wachtrij](48-releases.csv) · [Aankondigingen met beeldbron](../../data/announced-sets.json) · [Kaarten voor controle](../../data/imports/step14.json)

Delta Reign, 30th Celebration en 30th Classic Collection hebben kaarten en logo’s. De 13 eerdere vermeldingen met alleen setgegevens hebben alle een logo. De wachtrij bevat 2.095 nummers voor die sets en 17 aanvullingen voor Promo A. Alle 2.112 combinaties zijn gecontroleerd op overlap. Voor volledige invoer zijn onder andere kaartkenmerken, beeld en uitgave nog te verifiëren. Bij Shining Revelry geeft het [overzicht](https://www.serebii.net/tcgpocket/sets.shtml) 112 aan en eindigt de [kaartlijst](https://www.serebii.net/tcgpocket/shiningrevelry/) bij 111.

Twee nieuwe vermeldingen met logo en officiële datum zijn zoekbaar via de setpagina. [Legend of the Silver Ocean](https://pokemon.gamespress.com/New-Pokemon-TCG-Pocket-Themed-Booster-Pack-Legend-of-the-Silver-Ocean-) verschijnt op 16 december 2026 voor Pocket. [Flowing Fists](https://press.pokemon.com/en/MEDIA-ALERT-Z-Mega-Evolution-Pokemon-to-Debut-in-New-Pokemon-Trading-C) verschijnt op 6 februari 2027 voor de fysieke TCG. Ze verschijnen niet bij de filter Met kaarten. De gewone catalogus krijgt voorrang zodra dezelfde setnaam of code binnen hetzelfde spel beschikbaar is.

## Testresultaten

61 Python-tests en 18 Node-tests geslaagd, inclusief controle met de gedownloade previewbestanden. Alle 30.836 fysieke kaarten waren terug te vinden via set, nummer en naam in hun taal. In Chromium zijn de twee aankondigingen, Delta Reign, BRS, PFD en de beschikbaarheidsfilter getest. [Publicatierun](https://github.com/ZamexCards/TCGchecklist/actions/runs/49643749897). De productiewebshop is niet gewijzigd.
