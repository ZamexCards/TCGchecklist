# Fase 2P · Pokémoncatalogus

Stand 16 december 2026. De [preview](https://zamexcards.zameykat.chatgpt.site/catalogus) bevat 67.305 fysieke kaartvermeldingen in 624 sets. De 2.480 digitale vermeldingen blijven apart. De catalogus is nog onvolledig.

| Taal | Fysiek | Zonder beeldadres | Sets zonder logo of symbool | Series zonder logo |
|---|---:|---:|---:|---:|
| Engels | 21.531 | 0 | 1 | 2 |
| Japans | 19.027 | 14 | 13 | 10 |
| Koreaans | 4.193 | 0 | 0 | 2 |
| Traditioneel Chinees | 13.421 | 13 | 9 | 4 |
| Vereenvoudigd Chinees | 9.133 | 135 | 54 | 5 |

## 2P-A en B · Bronnen en sets

De [130 broncodes](broncodes.csv) zijn ieder in de TCGdex-setbron opgevraagd. Twee sets konden worden toegevoegd via aanvullende bronnen. Bij 45 codes herhaalt de bron dezelfde naam en telling van 101 zonder kaartlijst. Bij acht codes is een andere schrijfwijze mogelijk. Bij 68 andere codes ontbreekt een kaartlijst. Bij zeven codes staan alle 829 kaartnummers en namen al in traditioneel Chinees. Deze zijn niet dubbel geïmporteerd. De technische broncontrole blijft de 128 afwijkende codes signaleren, waaronder die zeven. Die 128 zijn geen telling van ontbrekende sets.

De [vijf toevoegingen](sets.csv) leveren 791 kaarten op. Naast PCG10 en SV4a zijn drie andere Koreaanse sets buiten de oorspronkelijke lijst gevonden. De Japanse nummering en namen komen van [Carditto](https://carditto.app/ja/cardsets/PCG10) met afbeeldingen via [World Champions Pack](https://tcgsinglesdb.com/pokemon-japan/world-champions-pack). De vier Koreaanse sets zijn per kaart vergeleken met Pokémon Korea. Aanvullende [taalkoppelingen](taalkoppelingen.csv) vergelijken onder meer nummer, soort, illustrator en HP. Nu zijn er 23.135 gekoppelde vermeldingen in 8.823 groepen.

## 2P-C en D · Beeldmerken

[237 toevoegingen](logo.csv) bestaan uit 107 Japanse setbeelden, 126 Taiwanese setmarkeringen en vier Koreaanse setsymbolen. De afbeeldingen zijn opgenomen in de preview. De twee Engelse series POP en Miscellaneous gebruiken het bestaande bijpassende beeld. De beheertelling behandelt ook een setsymbool als beschikbaar beeld. Zie [77 sets en 23 series zonder eigen beeld](beeldmerken-open.csv). Voor 41 Chinese beeldadressen gaf de geraadpleegde bron geen bruikbaar bestand. De overige ontbrekende codes zijn niet op basis van een naamgelijkenis ingevuld.

## 2P-E en F · Kaartbeelden

[446 bestandscontroles](beelden.csv) omvatten 108 nieuwe Japanse scans, 336 aangevulde beeldadressen en twee vervangingen. De eerder onbereikbare beelden van Paras en Ivysaur zijn vervangen. De beelden voor [Gem Pack 4](https://portaltcg.co.uk/collections/gem-pack-vol-4) en [Gem Pack 7](https://portaltcg.co.uk/collections/gem-pack-vol-7) zijn op nummer gekoppeld, met een naamcontrole tegen de lijsten van [CardCosmos](https://cardcosmos.de/en/pages/kartenliste/chinesisch-vereinfacht-gem-pack-vol-7). De 323 toegevoegde Gem Pack-bestanden zijn gedecodeerd, op exacte beeldduplicaten gecontroleerd en steekproefsgewijs bekeken. De externe beeldadressen blijven afhankelijk van de aanbieder.

Er ontbreken [162 beeldadressen](ontbrekend.csv). Bij CSVL2C zijn de acht gevonden gouden energiekaarten 132–139 al opgenomen. De gezochte kaarten hebben geen nummer. Verder ontbreken onder meer 109 Chinese SV-P-promokaarten. De volledige verzameling van ruim 67.000 externe en lokale beelden is niet opnieuw gedownload.

## 2P-G en H · Uitvoeringen en illustratoren

Alle 1.630 Engelse onderzoeksvragen zijn vergeleken met een beperkte selectie productlijsten. [Zeven gestempelde uitvoeringen](uitvoeringen.csv) zijn visueel gecontroleerd en met bronbestand opgenomen. De [1.623 open uitvoeringen](uitvoeringen-open.csv) bevatten ook onbevestigde suggesties die op naam of nummer kunnen overeenkomen met een andere druk. Niet alle regels zijn individueel visueel onderzocht. Gewone reverse holo’s blijven een glanseffect gebruiken.

De bronnen [SM170](https://api.tcgdex.net/v2/en/cards/smp-SM170), [Imakuni?](https://api.tcgdex.net/v2/en/cards/g1-63) en [Ancient Mew](https://api.tcgdex.net/v2/en/cards/miscp-001) geven geen bevestigde illustrator voor die specifieke druk. Een andere druk of filmcredit is onvoldoende bewijs. De vragen blijven open.

## 2P-I · Recente uitgaven

De vijf TCGdex-kaartlijsten zijn opnieuw opgehaald. De controle is aangevuld met [Delta Reign](https://www.pokemon.com/us/news/the-pokemon-tcg-mega-evolution-delta-reign-expansion-is-available-now), [Japans M7](https://www.pokemon-card.com/ex/m7/index.html) en [Taiwanees M7](https://asia.pokemon-card.com/tw/archives/13741/). Deze staan al in de catalogus. [Koreaans M7](https://pokemoncard.co.kr/card/1004) is aangekondigd voor 23 december 2026 en [超群划空](https://www.pokemon.cn/tcg/product/24995.html) voor 15 januari 2027. Beide vallen na de peildatum. Deze vergelijking garandeert geen volledige dekking van alle regionale producten, speciale decks en promo’s.

## 2P-J · Controle

De webshopvergelijking controleert de kaartbestanden en de Engelse reservekopie. De controle op dubbele kaart-ID’s, ontbrekende kernvelden, vertalingsgroepen en de Engelse uitvoeringen gaf geen verschillen. Extra controletests staan in [test_phase2p.py](../../tests/test_phase2p.py). De live webshop, het domein en Google-indexering zijn ongemoeid gelaten.
