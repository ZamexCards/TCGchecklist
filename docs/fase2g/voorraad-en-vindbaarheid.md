# Voorraad, taalcontrole en Google · 16 december 2026

## Voorraad in de preview

Het klantenmenu voor losse kaarten toont alleen sets met minstens één actieve, geprijsde losse kaart op voorraad binnen de selectie. De laatste beschikbare kaart bepaalt wanneer een set verdwijnt. De laatste zichtbare set bepaalt hetzelfde voor de serie. De catalogus voor verkopers blijft beschikbaar. Getest op desktop, mobiel en met een nieuw Koreaans aanbod.

In preview 48 ook toegepast op centraal gepubliceerde artikelen. Controleer publicatie, laatste verkoop, reservering, annulering, herbevoorrading en deactivering vanuit twee browsers. Ververs ook caches, aantallen en verkopersfilters.

## Taalcontrole en restlijst voor 2F

Momentopname van de fysieke sets in de preview, inclusief het lokale supplement M26. Een gevuld beeldveld zegt niets over de bereikbaarheid of juistheid van het beeld.

| Taal | Sets | Kaarten | Laatste setdatum | Zonder beeldveld |
|---|---:|---:|---|---:|
| Engels | 204 | 21531 | 2026-11-06 | 0 |
| Japans | 82 | 9287 | 2026-05-22 | 0 |
| Koreaans | 6 | 578 | 2024-05-24 | 0 |
| Traditioneel Chinees | 39 | 4014 | 2025-05-02 | 2475 |
| Vereenvoudigd Chinees | 1 | 48 | 2023-04-15 | 33 |

Geen dubbele kaart-ID’s per taal, lege sets of ontbrekende namen en nummers gevonden. Controleer de aantallen tegen de bron voor My First Battle (34/48), Sample (10/93), SV8 (105/106), SV5K (46/71) en S8b (181/184) in traditioneel Chinees voor de laatste drie. Tel afwijkende nummering, varianten en geheime kaarten apart.

1. Vergelijk elke taal met de officiële releaselijst. Controleer ook promo's, decks en bijzondere sets. Begin met [Japan](https://www.pokemon-card.com/products/index.html), [Korea](https://pokemoncard.co.kr/main), [Taiwan](https://asia.pokemon-card.com/tw/card-search/) en [China](https://campaign-30th.pokemon.cn/products/).
2. Importeer [M26](../../data/imports/mcdonalds-2026-en.json) centraal. Verifieer Delta Reign en latere Engelse promo's per nummer en uitvoering.
3. Voeg bij de weekcontrole per taal een vergelijking met onafhankelijke bronlijsten toe. Rapporteer nieuwe setcodes, ontbrekende nummers, verschillen en onbereikbare bronnen afzonderlijk. Een geslaagde interne controle bewijst geen volledige dekking.

## Google vóór de domeinovergang

De preview houdt noindex. De helper lib/catalogue-seo.mjs in de websitebron bereidt URL’s, paginagegevens, gestructureerde gegevens en een sitemap voor. De server levert inmiddels catalogus- en artikelpagina’s uit de centrale gegevens. Controleer de domeinconfiguratie en activeer de sitemap bij livegang. Deze functies zijn nog niet actief voor Google.

- Maak voor iedere serie, set, kaart en ieder openbaar artikel een vaste HTTPS-pagina op het definitieve domein. Gebruik stabiele ID’s en echte HTML-links vanaf de catalogus, met kruimelpad en paginering. Vermijd hashlinks als enige route.
- Scheid het voorraadmenu van een blijvende catalogus met eigen informatie, kaartlijsten en links naar actueel aanbod. Houd waardevolle setpagina’s bij nul voorraad bereikbaar. Publiceer geen lege zoekresultaten of duplicaten van filtercombinaties.
- Lever titel, beschrijving, H1, canonical, afbeeldingsomschrijving en inhoud in de HTML. Toon op kaartpagina’s ook taal, nummer, variant, conditie en eventuele grading. Geef ieder artikel een eigen link vanaf de verkoper en vanaf Nieuw binnen.
- Gebruik Product en Offer met echte foto, verkoopprijs, EUR, openbare verkopersnaam en actuele beschikbaarheid. Houd verkochte artikelen waar zinvol beschikbaar met OutOfStock. Sluit privégegevens, concepten, beheer en verwijderde items uit.
- Werk XML-sitemaps en pagina’s bij na publicatie en voorraadwijzigingen. Controleer domein, redirects, robots en verwijder noindex alleen op openbare productiepagina’s. Verifieer Google Search Console, dien de sitemap in en test alle paginatypen met URL-inspectie en Rich Results Test. Controleer daarna indexering, fouten en klikken.

[Google over winkelstructuur](https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure) · [Productgegevens](https://developers.google.com/search/docs/appearance/structured-data/product)
