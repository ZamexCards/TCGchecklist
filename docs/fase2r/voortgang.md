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
