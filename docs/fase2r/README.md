# Fase 2R – voortgang op 17 december 2026

## A1 – Controle van de 72 broncodes

- [Korea](producten.csv) bevat voor 61 codes de overeenkomstige productpagina, datum en eerste officiële kaart. De 55 producten omvatten zes gedeelde pagina’s. De eerste kaart en de titel zijn per code gecontroleerd. De oorspronkelijke SM4+ blijft gescheiden van REMASTER. Een productvermelding bewijst geen volledige nummerreeks.
- [China](china.csv) bevat de acht broncontroles. De lokale kaarten hebben per set een doorlopende reeks. Alle acht bronlijsten leveren nul individuele kaarten. Zes gelijke aantallen zijn onvoldoende om drukken samen te voegen. De bron noemt voor csm1.5 en csm2.5 elk 151 kaarten. De lokale reeksen omvatten 88 en 99 kaarten. Geen aliassen of extra kaarten toegevoegd.
- [Engelse groepen](../../data/collection-members.json) houden de 25 RC-nummers van Legendary Treasures en de 32 van Generations gescheiden. Voor W zijn de zeven bestaande uitvoeringen gecontroleerd. Jumbo en Oversize leveren 218 uitvoeringen van 210 kaarten op. De bron noemt 160 zonder individuele kaartregels. De selectie is een formaatfilter en geen bevestiging van een volledige checklist.

De oorspronkelijke bronmeldingen blijven zichtbaar. Controleer de Engelse selectie met `python scripts/review_collections.py`. Voor een herstart zijn de Koreaanse bronreeksen en eerste kaartpagina’s vastgelegd in de producttabel. Verwerk alleen ontbrekende sets en bewaar afwijkingen afzonderlijk.

## A2 – Import en open punten

[17 sets](import.csv) voegen 1.507 Koreaanse kaartvermeldingen toe, inclusief ongenummerde energiekaarten. Er zijn 152 extra uitvoeringen apart vastgelegd. Alle 1.659 beelden zijn geopend, gedecodeerd en gecontroleerd op gelijke bestandsinhoud. De afbeeldingen zijn extern gekoppeld. De extra uitvoeringen zijn als referentie geregistreerd.

De [44 resterende Koreaanse codes](restlijst.csv) zijn nog niet geïmporteerd. De bron gaf tijdelijk HTTP 429 en time-outs. Het product en de eerste kaart zijn per code bevestigd. Controleer eerst de hele reeks, want paginanummers komen niet altijd overeen met de nummers op de kaarten.

- Lost Abyss 101, VSTAR Universe 173 en SM2K 014 zijn rechtstreeks op de officiële scans gecontroleerd. De detailpagina’s ontbreken of slaan het nummer over.
- Bij SM3H 013 noemt de pagina 052 als noemer. Op de scan staat 051. Bij SM1S 032 werkt de officiële PNG waar de WebP ontbreekt.
- SM1+ en SM5+ hebben aparte afbeeldingen voor een deel van de kaartnummers. De precieze afwerking blijft ter beoordeling. Het script gebruikt voor de bestandsnaam ‘plus’ en behoudt het plusteken in de kaart-ID.
- [De taalcontrole](talen.csv) vergelijkt alleen aangeleverde kaartregels. De Koreaanse bron van TCGdex bevat slechts 239 regels. Een geslaagde vergelijking bewijst geen volledige dekking. De zeven goedgekeurde Taiwanese overeenkomsten zijn apart gecontroleerd.
- My First Battle heeft 34 verschillende nummers en 48 uitvoeringen. Bij Aquapolis verklaren a/b-nummers de gaten bij 50, 74, 95 en 103. Bij MEP blijven de nummers 118 en 119 nader te onderzoeken. Voor deze twee nummers zijn geen kaarten aangemaakt.

## B – Afbeeldingen

Van de 154 ontbrekende beeldadressen zijn er [vijf hersteld](beelden.csv). De twee Japanse scans staan in het archief. De Taiwanese scans komen rechtstreeks van de officiële kaartpagina’s. De gouden, zilveren en bronzen druk zijn op de afbeelding gecontroleerd. De [resterende 149 vermeldingen](beelden-open.csv) bevatten 109 vereenvoudigd Chinese SV-P-promokaarten waarvoor [TT Poké](https://www.tt-poke.com/zh-TW/products/raw-card/sc-sv-p-promos) naam en nummer geeft, maar geen beeldadres. Een mislukte download bewijst niet dat een scan ontbreekt.

Test met de reguliere weekcontrole en tests/test_phase2r.py. De import is reproduceerbaar met scripts/korea_2r.py en de officiële HTML-pagina’s, lokaal opgeslagen onder het numerieke deel na BS in de URL. De tabel producten.csv bevat de prefix per product.

## B – Dubbele beelden en setcodes

De controle op exacte beeldadressen voor de fysieke catalogus vond [21 gedeelde adressen](gedeelde-beelden.csv). Geen daarvan hoort bij de nieuwe import. Zeventien adressen betreffen meerdere nummers binnen één set. Controleer bij deze groepen eerst of de scan een samengestelde kaart toont.

De overige vier adressen wijzen op [vier paren Japanse setcodes](japan.csv). Voor 321 overlappende nummers zijn 304 namen identiek. Bij 17 verklaart een spatie of het symbool ◇ het verschil. Alleen sm2+ bevat nummer 066, 基本悪エネルギー. Houd die regel apart. Controleer vóór samenvoegen de druk, afwerking, bestaande taalkoppelingen en verwijzingen van verkopers. De telling van 70.063 is het aantal fysieke catalogusvermeldingen. De vier paren zijn daar nog niet uit gefilterd.
