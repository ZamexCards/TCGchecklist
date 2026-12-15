# Stap 39 · Kwaliteitscontrole, waarschuwingen en herstel

[Laatste controles](https://github.com/ZamexCards/TCGchecklist/actions/workflows/update.yml) · [Kwaliteitsrapport](../data/quality-report.json) · [Bronverschillen](../data/weekly-review.json) · [Beeldcontrole](../data/image_audit.md) · [Open gegevensvragen](../data/research/open.json)

## Waar staan de meldingen?

Open de betreffende uitvoering van Update Pokemon checklist data en kijk in de samenvatting en de meldingen van GitHub Actions. De waarschuwingen vragen aandacht maar blokkeren een verder geldige update niet. Er gaan geen afzonderlijke berichten naar verkopers of klanten. Het gepubliceerde rapport hoort bij de laatste geslaagde verwerking. Bij een afgebroken controle staat de fout bij de mislukte stap.

## Wat wordt gecontroleerd?

De workflow legt voor de weekupdate de kaart-ID’s, namen, nummers, spellen, uitvoeringssleutels, aanwezigheid van basisbeelden en taalgroepen vast in de tijdelijke map van de runner. Na verwerking controleert hij daarop opnieuw. Nieuwe kaarten en uitvoeringen mogen erbij. Als een bestaande kaart of uitvoering verdwijnt, een kaart van identiteit verandert of een koppeling zonder controle wijzigt, stopt de publicatie. Een goedgekeurde correctie wordt vooraf afzonderlijk in de bronbestanden verwerkt. De vergelijking geldt binnen de run en is geen controle van oudere wijzigingen op main.

Controle op dubbele kaartnummers geldt binnen dezelfde set en taal. Voorloopnullen tellen bij het vergelijken niet mee. Digitale Pocket-kaarten mogen niet in de fysieke taalgroepen. De Engelse beeldcontrole vergelijkt bestandsgrootte en SHA-256 met het beeldregister. Bij de Aziatische kaarten wordt de aanwezigheid van een beeldpad gecontroleerd. De externe bestanden worden daarbij niet opnieuw gedownload.

## Wat kan automatisch worden hersteld?

- Een ontbrekende, onleesbare of achterhaalde Engelse zoekindex wordt opnieuw opgebouwd uit de gevalideerde kaart-, set- en beeldgegevens.
- Een ontbrekend of beschadigd geregistreerd beeld wordt alleen teruggezet uit de huidige Git-versie of de directe voorganger als zowel het aantal bytes als de SHA-256 overeenkomt met het register. De vervanging gebeurt via een tijdelijk bestand.
- De lijst recovered in het kwaliteitsrapport bevat de tijdens die run herstelde paden. Een echte inhoudelijke wijziging wordt niet uit een anderstalige kaart afgeleid.

## Als een controle stopt

1. Controleer het genoemde kaart-ID of pad bij de eerste fout in Actions. Vergelijk met de laatst geslaagde versie van dat specifieke bestand. Bij een tijdelijk onbereikbare bron kan dezelfde workflow opnieuw worden gestart.
2. Bij een ontbrekend origineel zoek je in de Git-geschiedenis naar de juiste versie. Controleer de SHA-256 tegen data/image-assets.json. Pas het register niet aan om een verkeerde afbeelding te accepteren.
3. Bij een inhoudelijk conflict controleer je de gedrukte naam, set, nummer en uitvoering. Behoud handmatige correcties en controleer ook de gekoppelde marktversies. Herstel alleen de betrokken gegevens in een aparte wijziging.
4. Start de workflow opnieuw en controleer zowel update als deploy. Een publicatiefout ná de databasecommit is iets anders dan een mislukte kwaliteitscontrole. Controleer in dat geval welke commit GitHub Pages werkelijk aanbiedt.

## Lokaal testen

Voer vanuit de repository met Python 3.12 en Pillow de volgende opdrachten uit. De eerste controle leest alleen. Gebruik voor een herstelproef een afzonderlijke kopie met Git-geschiedenis.

```bash
python scripts/quality_gate.py
python -m unittest discover -s tests -p test_quality_gate.py
```

In de herstelkopie gebruikt de eerste stap `python scripts/quality_gate.py --start --repair --baseline /tmp/quality-start.json`. Na verwerking van de actuele exports en de beeldaudit volgt `python scripts/quality_gate.py --repair --baseline /tmp/quality-start.json`. Laat daarna ook `python scripts/validate_catalogue.py` en de volledige tests draaien.

## Herstelproef van 15 december 2026

In een aparte kopie zijn de Engelse zoekindex en het lokale kaartbeeld swsh9-017 bewust beschadigd. Het script herbouwde de index en herstelde de afbeelding uit Git. Beide bestanden kwamen byte voor byte overeen met de intacte versie. De tests controleren ook dat het script een verkeerde hash, verdwenen kaart of uitvoering, dubbel nummer, ongeldige koppeling en Pocket-kaart in een fysieke taalgroep weigert.

In de intacte database was geen automatisch herstel nodig. Van de 56 naam- of nummerverschillen waren er 49 Engels en 7 Koreaans. Ze blijven ter controle staan, omdat ook handmatige verbeteringen zo’n verschil kunnen verklaren. Bij de overige 14 gegevensvragen gaat het om 10 kaartdetails voor Sample, 3 illustratoren en 1 telling voor My First Battle. Er ontbreekt een logo voor Sample (sp). De 2.614 ontbrekende beeldpaden zijn verdeeld over 2.566 traditioneel Chinese en 48 vereenvoudigd Chinese kaarten.

[Uitvoering 49564450966](https://github.com/ZamexCards/TCGchecklist/actions/runs/49564450966) is geslaagd, inclusief 59 tests en de publicatie op GitHub Pages. Het gepubliceerde kwaliteitsrapport kwam overeen met de lokale controle.
