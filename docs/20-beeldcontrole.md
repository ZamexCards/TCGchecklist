# Stap 20 · Beeldkwaliteit en koppelingen

[Correcties](https://github.com/ZamexCards/TCGchecklist/commit/01100ca90c606b1bc0f7f55e7ab289e4921f6408) · [Signalen na correctie](20-controle.csv) · [Controleprogramma](../scripts/audit_step20.py)

## Wat is hersteld?

Bij [Umbreon 10/90 uit Undaunted](https://pennysleeve.app/sets/english/undaunted/10) stond een verpakking van My Hero Academia bij de Cracked Ice-uitvoering. De vervangende scan toont Umbreon, 10/90, Moonlight Fang, Quick Blow en het hoekige glanspatroon.

De eerste controle vond 13 groepen identieke beelden bij verschillende kaart-ID’s. Na visuele beoordeling zijn 13 koppelingen uit 12 groepen teruggezet naar een basisbeeld als referentie. De uitvoeringen blijven bestaan en hebben een open zoekvraag. De blokkering geldt alleen voor de [specifieke combinatie van kaart, uitvoering en bestandsinhoud](../data/imports/rejected-image-links.json). Een latere juiste scan kan dus wel worden toegevoegd.

| Kaart | Reden |
|---|---|
| Scizor 32 en H21, Aquapolis | Beide Jumbo-koppelingen verwezen naar 7/12. |
| Psychic Energy 107 | De scan toont Water Energy 106. |
| Toedscruel ex 022 | De Gym Challenge-scan toont Rayquaza. |
| Poliwrath 21 | De twee scans tonen Politoed 7. |
| Mamoswine 5 | De scan toont Nidoking. |
| Tropical Tidal Wave 36 | Drie Worlds 2010-beelden zijn gekoppeld aan HGSS18. Het nummer 36 kon niet worden bevestigd. |
| Treecko 16 | De scan toont Torchic 17. |
| Tyranitar ex 066 | De scan toont Toedscruel ex 022. |
| Fire Energy 002 | De scan toont 010. |

## Controle na correctie

Voer vanuit de projectmap `python scripts/audit_step20.py` uit met Pillow. Het programma opent de 26.517 actieve bestanden inclusief setbeelden, controleert afmetingen, bytes en SHA-256 en vergelijkt de basisbeelden met de kaartindex. Het vergelijkt ook de uitvoeringssleutels, beeldpaden en weergavemodus met de volledige export en de open zoeklijst. De aparte import van stap 14 is niet inbegrepen.

De controle markeert kaarten kleiner dan 200 × 280 pixels of buiten de breedte-hoogteverhouding 0,66 tot 0,78. De twee liggende scans van Suicune & Entei LEGEND 94 en 95 tonen de twee helften van de kaart met de tekst ‘Not Tournament Legal’. De gedeelde afbeelding van Old Amber bij A1-218 en A1a-063 hoort bij twee digitale Pocket-vermeldingen. Dezelfde illustratie levert op zichzelf geen bewijs voor een verkeerde koppeling. Beide vermeldingen zijn behouden.

Alle 23.996 kaarten hebben een basisbeeld. Van 38.045 uitvoeringen hebben 26.055 een catalogusbeeld en 8.425 een gewone reverse-glanslaag. Bij 3.565 ontbreekt nog een afzonderlijk beeld. Bij de kwaliteitscontrole zijn afwijkingen visueel bekeken. Er is geen volledige visuele verificatie van elk afzonderlijk kaartnummer en elke stempel uitgevoerd.
