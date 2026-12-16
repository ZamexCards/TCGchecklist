# Fase 2F-U tot en met 2F-Z

Op 16 december 2026 staan 65.632 fysieke kaartvermeldingen in 611 sets in de catalogus. Daarvan zijn 21.531 Engels, 18.919 Japans, 2.642 Koreaans, 13.421 traditioneel Chinees en 9.119 vereenvoudigd Chinees. Een taalversie telt afzonderlijk. De 2.480 digitale kaarten vallen buiten deze telling. Voorraad bepaalt welke sets de koper ziet.

## U · Koreaans

[Zes uitbreidingen](sets.csv) voegen 657 kaarten toe. Per kaart staan de officiële Koreaanse bron, naam, het gedrukte nummer en beeldadres in de catalogus. De preview gebruikt de officiële setsymbolen. De nummercontrole vindt voor deze sets geen onderbrekingen tot de gedrukte noemer. Dit geeft geen uitsluitsel over aanvullende zeldzame uitvoeringen of de bereikbaarheid van alle beelden.

## V · Chinees

[SV-P](https://www.tt-poke.com/zh-TW/products/raw-card/sc-sv-p-promos) bevat 487 genummerde promotiekaarten met een vereenvoudigd Chinese naam. De datum komt van de [actie voor Pikachu](https://www.pokemon.cn/tcg/event/15751.html). De reeks blijft open. Vermeldingen zonder eenduidig gedrukt nummer zijn uitgesloten. Voor 370 kaarten kon een beeld worden opgehaald. Er is geen afzonderlijk promologo toegevoegd.

Bij CSV10.5C en CSV10.6C kregen 175 bestaande kaarten een [beeldadres](beelden.csv) van GD Games. De controle vergeleek set, nummer en Engelse referentienaam en opende de bestanden. Er zijn steekproeven gedaan op de scans. Niet elk beeld is handmatig beoordeeld.

## W · Japans

De [Japanse VS-scans](https://jp.pokellector.com/Pokemon-VS-Expansion/) leverden 35 ontbrekende beelden en [correcties van namen](namen.csv) op. [873 vermeldingen](referenties.csv) hebben nog een Engelse referentienaam. Andere Japanse namen kunnen eveneens controle nodig hebben.

## X · Engelse uitvoeringen

De [Worlds 2010 Top Sixteen-scan](uitvoeringen.csv) hoort bij HGSS18. De afmetingen zijn 200 bij 279 pixels. Alleen de vastgelegde SHA-256 van dit bestand mag één pixel afwijken van de ondergrens. De scan is uitsluitend gekoppeld aan deze uitvoering. Het [onderzoeksregister](../../data/research/open.json) bevat nog 1.638 uitvoeringsbeelden en drie illustratorvragen. Gewone reverse holo’s behouden de glanslaag.

## Y · Kaarttekst

[18.354 bestaande kaarten](effecten.csv) kregen samen 18.175 aanvalsteksten, 4.166 aanvullingen met eigenschappen en 3.593 losse effectteksten. De vergelijking gebruikt taal, kaart-ID, naam en waar beschikbaar HP, typen en illustrator. Aanvallen moeten bij dezelfde positie en naam passen. De verkoper krijgt een bewerkbare beschrijving tot 600 tekens. De uitgebreidere gegevens blijven beschikbaar in de kaartcatalogus.

## Z · Wekelijks beheer

De [wekelijkse controle](../../scripts/maintenance.py) telt per Aziatische taal dubbele ID’s, referentienamen, kaarten met effecten en ontbrekende illustratoren en zeldzaamheden. Niet alle velden zijn van toepassing op elke kaart. De beheerpagina gebruikt het [controlerapport](../../data/maintenance.json). De bronvergelijking vraagt nog beoordeling van 137 setcodes. Codes kunnen ook alternatieve indelingen of lege bronnen zijn.

[1.002 kaartvermeldingen](ontbrekend.csv) missen een beeldadres. Daarvan zijn 74 Japans, 14 traditioneel Chinees en 914 vereenvoudigd Chinees. Bestaande adressen met een tijdelijke fout blijven afzonderlijk in de wachtrij. De wekelijkse steekproef controleert maximaal 100 adressen en 15 eerdere fouten. Deze tellingen garanderen geen volledige dekking.

Praktijktesten met kopers en verkopers, domeinkoppeling en Google-activering blijven voor de laatste fase.
