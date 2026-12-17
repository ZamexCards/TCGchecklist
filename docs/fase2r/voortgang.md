# Cataloguscontrole 2R – 17 december 2026

## C – Beeldmerken

Alle 93 open setcodes en 25 series zijn bij een bron gecontroleerd. De 17 officiële Koreaanse setsymbolen zijn als originele PNG gearchiveerd en gekoppeld. Tien bestanden hebben transparantie. Zeven originele symbolen zijn 40 × 23 pixels en behouden hun achtergrond. De overige 76 sets en 25 series houden de bestaande terugvalweergave. Een ontbrekend bestand bij TCGdex sluit andere bronnen niet uit. Zie [beeldmerken.csv](beeldmerken.csv).

## D – Kaartgegevens en taal

[Controle per kaart](kaartcontrole.csv) omvat 1.776 Koreaanse kaarten in 20 sets. Voor 1.441 zijn typen en voor 1.437 aanvalsnamen uit de officiële kaartpagina overgenomen. Speciale vaardigheden en toelichtingen zijn niet als aanval opgenomen. Bij de oorspronkelijke 269 waren dit alle 222 kaarten met HP. De kolom boven het gedrukte totaal is een controlesignaal en bepaalt geen zeldzaamheid.

925 nieuwe koppelingen met Japan op gelijke setcode, nummer, illustrator, HP, type en soortnaam met overeenkomstig achtervoegsel via [PokéAPI](https://github.com/PokeAPI/pokeapi/blob/master/data/v2/csv/pokemon_species_names.csv). 619 kaarten hebben zo ook een Engelse kaart in hun groep. De Engelse soortnaam is geen vertaling van de gehele kaart. De 3 [onbevestigde makers](../broncontrole-127.md) blijven open. Geen geschatte vertalingen of automatische toewijzing aan andere drukken.

## E – Uitvoeringsbeelden

[197 afzonderlijke beelden](uitvoeringen.csv) met controlesom voor 115 Mirror-uitvoeringen (S9a 45, S10a 49 en SMP2 21) en 82 parallelle drukken (SM1+ 44 en SM5+ 38). Deze hebben nu een apart beeld bij de bestaande verkoopsleutel. Parallel houdt zijn neutrale benaming.

[Engelse controlelijst](engelse-drukken.csv) bevat 1.609 unieke uitvoeringssleutels binnen 1.200 kaarten. Alle sleutels, labels en referentiestatussen gecontroleerd tegen de catalogus. Geen volledige visuele verificatie van de 1.609 drukken. De reguliere scan en een digitaal effect bewijzen geen specifieke stempel of afwerking.

## F – Weekupdate en herstel

Bij het maken van een nieuwe winkelversie blokkeert verlies van een eerder afzonderlijk toegewezen uitvoeringsbeeld de update. De dagelijkse beheercontrole maakt de kopie van GitHub vóór de controles van de websites. Ook bij netwerkuitval kan de kopie daardoor beschikbaar blijven. De herstelproef schrijft in een lege tijdelijke map en controleert alle 169 bestanden byte voor byte, kaarttotalen, taalgroepen en het winkelpakket. Lokaal geslaagd. Dubbele archiefnamen, onveilige paden en foutieve controlesommen worden geweigerd. De kopie omvat catalogusdata, geen externe media, bestellingen of verkopersfoto’s. De bestaande bewaartermijn is 30 dagen.

## G – Winkelkoppeling

925 Engelse zoeknamen toegevoegd aan Koreaanse kaartgegevens, met behoud van de oorspronkelijke Koreaanse kaartnaam. Het volledige winkelpakket door de decoder gehaald en alle gewijzigde kaart- en uitvoeringspaden gecontroleerd. De gewijzigde testwinkel ondersteunt de 1.975 eerder afgewezen paden. De server controleert bij bezoek na twee minuten op updates en probeert na een fout na 30 seconden opnieuw. Bestaande tabbladen behouden hun momentopname tot herladen. Verkopersfoto’s, prijzen, bestellingen en voorraad blijven afzonderlijk opgeslagen.

## H – Eindcontrole

De [weekupdate](https://github.com/ZamexCards/TCGchecklist/actions/runs/50006062297) is geslaagd. De 650 sets bevatten 70.063 unieke fysieke kaart-ID’s. De 2.480 digitale Pocket-kaarten blijven apart. Er zijn 8.900 taalgroepen met 24.849 kaart-ID’s en 45.214 vermeldingen zonder taalkoppeling. Dit zijn catalogusregels, geen telling van unieke illustraties of verschillende ontwerpen.

| Taal | Fysieke vermeldingen |
|---|---:|
| Engels | 21.531 |
| Japans | 19.027 |
| Koreaans | 6.951 |
| Traditioneel Chinees | 13.421 |
| Vereenvoudigd Chinees | 9.133 |

In de [nummercontrole](nummerranges.csv) zijn geen dubbele zuiver numerieke nummers binnen een set aangetroffen. 13 sets hebben onderbrekingen tussen minimum en maximum. Letters, ongenummerde kaarten en promotionele nummering kunnen verschillen verklaren. Zie ook de vier bestaande [Japanse setparen](japan.csv). 149 kaartvermeldingen missen nog een beeldadres.

23 lokale catalogus- en beheertests en 39 winkeltests geslaagd, plus twee extra tests op afbeeldingsbronnen en herstel bij een bronstoring. In een lokale mobiele browser is S9a 001 via Oddish gevonden, als Mirror geselecteerd en bij de juiste set aangeboden. Een tweede lokale proef doorliep een graded aanbieding, bestelling en statuswijziging. Geen echte bestelling geplaatst.

De eerste beheercontrole liep tijdens de publicatie en faalde. In de vergelijking kreeg de checklist nog de oude versie terwijl de winkel al de nieuwe gegevens had. De beheercontrole probeert voortaan alleen de mislukte adressen opnieuw, ook bij vertraging van de checklist. Zie [actuele beheercontroles](https://github.com/ZamexCards/TCGchecklist/actions/workflows/beheer.yml).

### Open brononderzoek

De [26 productverwijzingen](beeldkandidaten.csv) uit een aanvullende steekproef van 339 overeenkomende Engelse uitvoeringssleutels zijn onderzoekskandidaten. Een productnummer kan bij verschillende kaarten terugkomen en is geen bewijs voor een scan. De eerdere referentiestatus blijft staan. Controleer daarnaast de open beeldmerken, 3 makers, ontbrekende kaartbeelden, nummerreeksen en taalkoppelingen. Deze ronde betreft de catalogus en de testwinkel. Het webshopdomein en de Google-instellingen blijven ongewijzigd.
