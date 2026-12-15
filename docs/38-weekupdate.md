# Stap 38 · Wekelijkse verwerking

[GitHub Actions](https://github.com/ZamexCards/TCGchecklist/actions/workflows/update.yml) · [Weekrapport](../data/weekly-review.json) · [Beeldcontrole](../data/image_audit.md)

De geplande start blijft maandag om 04.17 UTC, dus 05.17 uur in de Nederlandse winter en 06.17 uur in de zomer. De werkelijke start kan later vallen. Via Run workflow op main is dezelfde verwerking handmatig te starten.

## Werkwijze

1. Vergelijk de setlijsten en kaartlijsten van TCGdex voor Engels, Japans, Koreaans en beide Chinese taalvarianten met de lokale catalogi. Een ontbrekende niet-Engelse bron krijgt een waarschuwing. Bij een onbruikbare Engelse bron, dubbele Engelse ID’s of minder dan 90% overlap met de bestaande Engelse set- of kaart-ID’s stopt de verwerking vóór publicatie.
2. Haal details op voor nieuwe Engelse kaart-ID’s, ook in oudere sets en promoreeksen. Controleer set, nummer, naam, druk en basisafbeelding. Bij conflicten blijft de hele aanvulling van die set in behandeling. Probeer ontbrekende logo’s opnieuw als er een bronlink is.
3. Bewaar bestaande kaarten en hun handmatige correcties. Nieuwe of afwijkende Aziatische records zijn controlepunten. Neem ze pas over na controle van de taal, het gedrukte nummer en de uitvoering. De wekelijkse verwerking vervangt geen bestaande prijsgegevens of uitvoeringen op basis van een gewijzigde bron.
4. Bouw bij toevoegingen de catalogus, zoekindex en onderzoekslijsten opnieuw op. Een geplande run zonder toevoegingen slaat dit over. Bij een handmatige start of push worden de gecontroleerde imports opnieuw verwerkt. Controleer voor publicatie de taalkoppelingen, zoekindex, export en beeldbestanden.
5. Publiceer alleen bij wijzigingen. Als main tijdens de controle is veranderd, weigert de normale Git-push de verouderde versie. Start de workflow dan opnieuw vanaf de nieuwe main.

## Rapport lezen

De aantallen per taal zijn de stand vóór verwerking. Onder unmatched staan bron-ID’s zonder lokaal record. Dit zijn geen automatisch goedgekeurde kaarten. Onder localOnly staan lokale kaarten die de bron niet noemt. Onder changed staan naam- of nummerverschillen. De velden added, logos, deferred, unavailable en missingLogos tonen toevoegingen, nieuwe logo’s, uitgestelde sets, onbereikbare talen en resterende logogaten. Bij een afgebroken run blijft het vorige gepubliceerde rapport staan. Gebruik de uitvoeringsdatum in Actions om de laatste geslaagde controle te bepalen.

De [taalkoppelingen](37-taalversies.md) worden gecontroleerd. Een nieuwe koppeling of vervanging van de gebundelde gegevens in de webshoppreview blijft een aparte publicatie. Het wekelijkse proces werkt de GitHub-database bij en plaatst geen verkoopadvertenties.

## Controle van 15 december 2026

De vorige geplande verwerking strandde op de gecontroleerde aanvallen van base4-21. De nieuwe verwerking laat bestaande records tijdens de bronimport intact. De regels die inhoudelijke conflicten tegenhouden blijven actief. De proefrun met vijf bronlijsten vond geen nieuwe Engelse kaart-ID’s. De 77 alleen lokaal aanwezige records zijn behouden. De beeldcontrole telde 23.996 lokale basisbeelden en 217 lokale logo’s bij 218 sets. Voor Sample (sp) ontbrak een logo in de bron. De Engelse telling bevat ook de digitale Pocket-catalogus, die buiten de fysieke kaartzoeker blijft.

[GitHub Actions-run 49562375386](https://github.com/ZamexCards/TCGchecklist/actions/runs/49562375386) is uitgevoerd na de push. De 55 tests, de controles op de export, de index en de taalversies en de publicatie op GitHub Pages zijn geslaagd. De geplande start op maandag is ongewijzigd.
