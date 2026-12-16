# ZamexCards · Pokémon-database

**[Fase 2F-B · preview 51 en restlijst](docs/fase2fb/README.md)** · 53.072 fysieke vermeldingen in 495 sets.

**[Fase 2F · centrale import en restlijsten](docs/fase2f/README.md)** · 52.190 fysieke vermeldingen in 480 sets. Praktijkproef, Google en domein zijn uitgesteld.

**16 december 2026** · [Fase 2G tot en met 140 in preview 48](docs/fase2g/README.md#preview-48). Openstaande praktijkproef met echte accounts, taalcontrole 2F en domeinovergang.

**16 december 2026** · [Voorraadmenu, controle van vijf talen en Google-planning](docs/fase2g/voorraad-en-vindbaarheid.md). De taalcollecties zijn nog onvolledig.

**16 december 2026 · [Fase 2G-C2, stappen 125–128](docs/fase2g/README.md#fase-2g-c2--winkelfilters)** – winkellogo, categorieën, zoeken en prijs- en voorraadfilters in de [preview](https://zamexcards.zameykat.chatgpt.site/#losse-kaarten). [Vervolg vanaf 129](VOLGENDE_STAP.md).

**16 december 2026 · [Fase 2G-C1, stappen 121–124](docs/fase2g/README.md#fase-2g-c1--verkoperswinkel)** – verkoperskeuze en winkelweergave in de [preview](https://zamexcards.zameykat.chatgpt.site/#losse-kaarten). [Vervolg vanaf 125](VOLGENDE_STAP.md).

**16 december 2026 · [Fase 2G-B, stappen 111–120](docs/fase2g/README.md)** – zoekvoorstellen, nummering, uitvoeringen en vergelijking per kaart in de [preview](https://zamexcards.zameykat.chatgpt.site/#losse-kaarten). Het centrale aanbod volgt in 2G-D. [Vervolg vanaf 121](VOLGENDE_STAP.md).

**16 december 2026 · [Fase 2G-A, stappen 101–110](docs/fase2g/README.md)** – [Losse kaarten](https://zamexcards.zameykat.chatgpt.site/#losse-kaarten) heeft een zoekbalk, vijf talen en 331 fysieke sets. De beschikbaarheid volgt de lokale demo. [Vervolg vanaf 111](VOLGENDE_STAP.md).

**16 december 2026 · [Fase 2E, stappen 77–80](docs/fase2e/README.md)** – de [eerste beheercontrole](https://github.com/ZamexCards/TCGchecklist/actions/runs/49736883814) is geslaagd. De herstelproef leverde 44 identieke catalogusbestanden op. [Vervolgplanning](VOLGENDE_STAP.md).

**16 december 2026 · [Fase 2D, stappen 69–76](docs/fase2d/README.md)** – [Testwinkel versie 40](https://zamexcards.zameykat.chatgpt.site/#testwinkel) met centrale testvoorraad, verkopersrechten en testorders. De productieomgeving is ongewijzigd. [Vervolg vanaf stap 77](VOLGENDE_STAP.md).

**16 december 2026 · [Fase 2C, stappen 59–68](docs/fase2c/README.md)** levert 4.607 extra kaarten en 106 Chinese beelden voor bestaande kaarten. De preview vindt alle 35.443 fysieke vermeldingen. Er blijven 2.508 beeldvragen en 8.325 Aziatische bronregels buiten de catalogus. [Vervolg vanaf stap 69](VOLGENDE_STAP.md).

**15 december 2026 · [Fase 2B, stappen 49–58](docs/fase2b/README.md)** heeft 1.905 beelden toegevoegd voor 1.672 Engelse kaarten in 36 sets. Er blijven 1.660 beeldvragen over. [Vervolg vanaf stap 59](VOLGENDE_STAP.md).

**15 december 2026 · [Fase 2A, stappen 41–48](docs/fase2a/README.md)** is gecontroleerd. De weekcontrole onderscheidt beoordeelde namen van nieuwe verschillen. Twee aangekondigde sets met logo zijn toegevoegd aan de setpagina. Openstaande bronvragen en de importwachtrij staan in het rapport. [Vervolg vanaf stap 49](VOLGENDE_STAP.md).

Nulmeting op 13 december 2026 van [9bf0de2](https://github.com/ZamexCards/TCGchecklist/commit/9bf0de2041879d143f6904b5856613c2629cefab). De setlijst is van 16 november 2026. Zie [bevindingen](DATABASE_PROBLEMEN.md), [meetgegevens per set](docs/nulmeting-2026-12-13.csv) en [vervolg](VOLGENDE_STAP.md).

Alle 217 setbestanden vergeleken met data/cards-index.json en de set- en serielijsten. 21 series, 23.923 Engelse kaarten en 37.977 uitvoeringen. 15 digitale Pocket-sets met 2.480 kaarten. De overige 202 sets bevatten 21.443 kaarten.

Geen dubbele kaart-ID’s of dubbele combinaties van set-ID en nummer in de index. Per set gelijke aantallen in index en bestand. Elke kaart heeft een ID, naam, nummer, zeldzaamheidsveld en minstens één uitvoering. Geen afwijkende naam, nummer of setkoppeling gevonden bij vergelijking op ID. Alle sets komen voor bij de bijbehorende serienaam. Dit meet interne consistentie. Juistheid tegenover externe bronnen en daadwerkelijke beschikbaarheid van beeldbestanden blijven afzonderlijke controles.

## Werkplan

- [x] 1. Nulmeting van de database
- [x] 2. Series en sets vergelijken met bronlijsten
- [x] 3. Officiële setcodes en zoekaliassen controleren
- [x] 4. Ontbrekende en onjuiste kaartnummers onderzoeken
- [x] 5. Dubbele kaarten en foutieve koppelingen onderzoeken
- [x] 6. Volledigheidsrapport per set opstellen
- [x] 7. Ontbrekende sets en kaarten aanvullen
- [x] 8. Namen, nummers en zeldzaamheid controleren
- [x] 9. Illustratoren aanvullen
- [x] 10. Kaartteksten aanvullen
- [x] 11. Kaartkenmerken controleren per kaarttype
- [x] 12. Releasedatums, logo’s en symbolen controleren
- [x] 13. Uitvoeringen controleren en koppelen
- [x] 14. Hercontrole van de database
- [x] 15. Beeldimport delen 5–7 hervatten en verifiëren
- [x] 16. Basisafbeeldingen aanvullen
- [x] 17. Poké Ball en Master Ball aanvullen
- [x] 18. Speciale holo’s aanvullen
- [x] 19. Promo’s, stempels en Jumbo aanvullen
- [x] 20. Beeldkwaliteit en koppelingen toetsen
- [x] 21. Centrale zoekindex bouwen
- [x] 22. Serie, setnaam en setcode doorzoekbaar maken
- [x] 23. Naam en nummer doorzoekbaar maken
- [x] 24. Alle zeven combinaties en schrijfwijzen ondersteunen
- [x] 25. Zoekresultaten en uitvoeringen tonen
- [x] 26. Zoekkwaliteit en snelheid testen
- [x] 27. Webshop koppelen
- [x] 28. Zoekscherm voor verkopers bouwen
- [x] 29. Kaart en uitvoering selecteren
- [x] 30. Productinformatie automatisch invullen
- [x] 31. Prijs, voorraad, conditie, grading en eigen foto’s verwerken
- [x] 32. Publicatie op de lossekaartenpagina
- [x] 33. Filters, SEO en meerdere verkopers
- [x] 34. Japans toevoegen aan de preview (gedeeltelijke dekking)
- [x] 35. Koreaans toevoegen aan de preview (gedeeltelijke dekking)
- [x] 36. Chinees toevoegen aan de preview (gedeeltelijke dekking)
- [x] 37. Taalversies koppelen (gedeeltelijke dekking)
- [x] 38. Wekelijkse verwerking verbeteren
- [x] 39. Kwaliteitscontrole, waarschuwingen en herstel
- [x] 40. Eindcontrole database, zoekfunctie en webshop

- 14 december 2026 · [Stap 2](docs/02-series.md)

- 14 december 2026 · [Stap 3](docs/03-setcodes.md)

- 14 december 2026 · [Stap 4](docs/04-nummers.md)

- 14 december 2026 · [Stap 5](docs/05-koppelingen.md)

- 14 december 2026 · [Stap 6](docs/06-rapport.md)

- 14 december 2026 · [Stap 7](docs/07-aanvulling.md) · 21 kaarten toegevoegd, 218 sets, 23.944 kaarten online. Open onzekerheden staan in het rapport.

- 14 december 2026 · [Stap 8](docs/08-controle.md) · 365 kaarten bijgewerkt, alle bestaande ID’s behouden.

- 14 december 2026 · [Stap 9](docs/09-illustratoren.md) · Alle 545 vragen onderzocht, 3 open.

- 14 december 2026 · [Stap 10](docs/10-kaartteksten.md) · 111 kaartteksten en 10 HP-waarden aangevuld.

- 14 december 2026 · [Stap 11](docs/11-kenmerken.md) · 23.944 kaarten gecontroleerd, 2.842 gewijzigd.

- 14 december 2026 · [Stap 12](docs/12-sets.md) · 231 sets geregistreerd, waarvan 218 met kaarten. 23 releasedatums gecorrigeerd.

- 14 december 2026 · [Stap 13](docs/13-uitvoeringen.md) · 57 letterkaarten gekoppeld, waarvan 52 nieuw. 23.996 kaarten en 38.045 uitvoeringen.

- 14 december 2026 · [Stap 14](docs/14-hercontrole.md) · 218 actieve sets vergeleken met de openbare export. Aparte import van 2.112 nog te beoordelen nummers.

- 14 december 2026 · [Stap 15](docs/15-beeldimport.md) · 43 beelden voor 40 kaarten gekoppeld. Twee niet-bevestigde Lugia-uitvoeringen blijven open.

- 14 december 2026 · [Stap 16](docs/16-basisbeelden.md) · 17 basisbeelden toegevoegd. Alle 23.996 actieve kaarten hebben een basisbeeld.

- 14 december 2026 · [Stap 17](docs/17-balpatronen.md) · 4 beelden toegevoegd. Alle 303 Poké Ball- en 211 Master Ball-uitvoeringen hebben een beeld.

- 14 december 2026 · [Stap 18](docs/18-holos.md) · 177 beelden in 44 sets toegevoegd. Van de 461 onderzochte vermeldingen blijven er 284 open.

- 14 december 2026 · [Stap 19](docs/19-promos.md) · 25 Jumbo-beelden en 21 gestempelde beelden toegevoegd voor 37 kaarten uit 17 sets.

- 14 december 2026 · [Stap 20](docs/20-beeldcontrole.md) · Umbreon hersteld, 13 onjuiste of onbevestigde koppelingen teruggezet naar referentie. Nog 3.565 open beeldvragen.

- 15 december 2026 · [Stappen 21–23](docs/21-23-zoeken.md) · Centrale zoekindex met 23.996 kaarten en 38.045 uitvoeringen. Zoeken op serie, setnaam, setcode, kaartnaam en nummer beschikbaar in de zoekmodule.

- 15 december 2026 · [Stap 24](docs/24-combinaties.md) · Zeven combinaties en vrije invoer. Vier gecombineerde schrijfwijzen per actieve kaart gecontroleerd.

- 15 december 2026 · [Stappen 25 en 26](docs/25-26-kaartzoeker.md) · [Kaartzoeker](https://zamexcards.github.io/TCGchecklist/zoeken.html) met uitvoering per kaart. Zoekkwaliteit en snelheid gecontroleerd met de actieve catalogus.

- 15 december 2026 · [Stappen 27 en 28](docs/27-28-webshop.md) · De Engelse catalogus is gekoppeld aan [de webshoppreview](https://zamexcards.zameykat.chatgpt.site). Verkoper en beheerder kunnen fysieke kaarten zoeken in artikelbeheer.

- 15 december 2026 · [Stappen 29 en 30](docs/29-30-kaartkeuze.md) · In versie 31 van de webshoppreview kunnen verkopers en beheerders een uitvoering kiezen en de kaartinformatie laten invullen.

- 15 december 2026 · [Stappen 31 en 32](docs/31-32-verkoop.md) · Verkoopgegevens, eigen foto’s en lokale publicatie op [Losse kaarten](https://zamexcards.zameykat.chatgpt.site/#losse-kaarten) in de webshoppreview.

- 15 december 2026 · Aanvulling op stappen 31–32 · Standaardconditie Near Mint, 16 gradingbedrijven, grade 10–1 en een eigen pagina voor [Graded kaarten](https://zamexcards.zameykat.chatgpt.site/#graded-kaarten).

- 15 december 2026 · [Stap 33](docs/33-filters.md) · Filters, aanbieders vergelijken en SEO-voorbereiding in de webshoppreview.
- 15 december 2026 · [Stap 34 gestart](docs/34-japans.md) · 31 Japanse sets met 3.552 kaarten in een aparte proefindex. Nog niet voor verkoop.
- 15 december 2026 · [Stap 34](docs/34-japans.md) · Japans in preview 35. 4.968 kaarten, 39 sets en 6.326 uitvoeringen. Zie [open controles](docs/34-dekking.csv).
- 15 december 2026 · [Stap 36](docs/36-chinees.md) · 4.062 Chinese kaarten en 5.048 uitvoeringen in twee taalkeuzes.
- 15 december 2026 · [Stap 35](docs/35-koreaans.md) · 290 Koreaanse kaarten in drie sets. Nog 92 setvermeldingen zonder kaartregels.
- 15 december 2026 · [Stap 37](docs/37-taalversies.md) · 4.216 groepen met 10.587 gekoppelde kaartrecords in de preview.
- 15 december 2026 · [Stap 38](docs/38-weekupdate.md) · Wekelijkse bronvergelijking voor vijf talen, gecontroleerde Engelse aanvullingen en behoud van handmatige correcties.
- 15 december 2026 · [Stap 39](docs/39-kwaliteit.md) · Controles vóór en na de weekupdate, waarschuwingen in Actions en herstelproef met zoekindex en beeldbestand.
- 15 december 2026 · [Stap 40](docs/40-eindcontrole.md) · 85 tests geslaagd. Alle 30.836 fysieke kaartrecords teruggevonden. De resterende gegevensvragen en productiecontroles staan in het eindrapport.
