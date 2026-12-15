# Fase 2B · Beelden van bijzondere uitvoeringen

15 december 2026 · [Startversie](https://github.com/ZamexCards/TCGchecklist/commit/630f2bc6415122264273fcdd7249cd54d56e1481) · [Import](https://github.com/ZamexCards/TCGchecklist/commit/645a34f6b574b7c0a61319718bfbcc1f5712ae03) · [Publicatiecontrole](https://github.com/ZamexCards/TCGchecklist/actions/runs/49649578317)

**1.905 nieuwe beelden voor 1.672 Engelse kaarten in 36 sets.** Van de 3.565 openstaande beeldvragen is 53,4% opgelost. Voor 1.660 uitvoeringen blijft het basisbeeld een referentie. Dat beeld bewijst de uitvoering niet.

[Per set](49-sets.csv) · [Bronnen en directe beeldlinks](57-beelden.csv) · [Open uitvoeringen per kaart](58-open.csv)

## 49–56 · Selectie en controle

Het overdrachtsbestand specificeerde de fase en de nulmeting. Voor de uitvoering zijn de controles gegroepeerd naar het kenmerk dat op de kaart te verifiëren is.

| Stap | Controle | Resultaat |
|---|---|---|
| 49 | Nulmeting per set, kaart-ID en uitvoeringssleutel | 3.565 vragen voor 2.737 kaarten in 106 sets. De 8.425 gewone reverse-weergaven vallen buiten de zoeklijst. |
| 50 | Engelse setlijsten bij [PennySleeve](https://pennysleeve.app/sets/english) vergelijken met de database | Set, nummer, naam en druk gematcht. Dubbel gebruikte beelden en geleende afbeeldingen uitgesloten bij de automatische selectie per set. |
| 51 | Eerste drukken | 928 scans met een eerste-drukstempel. Tien vragen blijven open, waaronder een afwijkende druk van Dark Dragonite. |
| 52 | Shadowless zonder eerste-drukstempel | 102 scans. De Pikachu met rode wangen heeft een eigen koppeling. |
| 53 | Copyright 1999–2000 | 90 uit Base Set en 40 uit Fossil. Een kandidaat voor Magneton 9 had ander artwork. |
| 54 | Gestempelde EX-kaarten | 711 scans met setlogo. De algemene bronnaam reverse-holo volstond op zichzelf niet. |
| 55 | Speciale holo’s, stempels, promo’s en Jumbo | 16 Cosmos, 17 moderne setstempels en één PokéTour. De bron bewijst bij 64 open Jumbo-vragen het formaat onvoldoende. |
| 56 | Controle op verwisselingen en onvoldoende bewijs | 1.967 kandidaatkoppelingen naar 1.966 bestanden. 62 koppelingen niet overgenomen. Van de overige open vragen is geen unieke passende scan bevestigd. |

De controle combineerde een vergelijking van het artwork met uitsneden van de drukkenmerken, zoals de stempel, het kader of het copyright. Bij de EX-kaarten blijft de bestaande uitvoeringssleutel behouden, ook wanneer de beeldbron de druk anders benoemt. De werkwijze geeft geen garantie dat elders geen aanvullende of betere scans bestaan.

## 57 · Import en zoekindex

De bronbestanden en hun herkomst staan per groep in [37 archieven](../../assets/reviewed-sources/phase2b). De import controleert de SHA-256 van de bron, identiteit en uitvoeringssleutel. De kaarten blijven onder hun bestaande ID vindbaar. In de vergelijking met het startbestand zijn exact 1.905 uitvoeringen van referentie naar eigen beeld gegaan. Namen, nummers, basisbeelden en alle uitvoeringssleutels bleven gelijk. De 38.045 uitvoeringen bestaan nu uit 27.960 gekoppelde catalogusbeelden, 8.425 gewone glanslagen en 1.660 referenties.

Voorbeelden in de checklist zijn [Alakazam 1st Edition](https://zamexcards.github.io/TCGchecklist/assets/sets/base1/1-reviewed-f18c82ea9622.webp), [Espeon met Obsidian Flames-stempel](https://zamexcards.github.io/TCGchecklist/assets/sets/sv03/086-reviewed-0cb6b7982b2a.webp) en [Mewtwo met Brilliant Stars-stempel](https://zamexcards.github.io/TCGchecklist/assets/sets/swsh9/056-reviewed-0cb6b7982b2a.webp).

## 58 · Eindcontrole en overdracht

De restlijst omvat 1.224 kaarten uit 104 sets. De [actuele werklijst](../../data/research/batches.json) verdeelt 1.654 uitvoeringen over 130 groepen van maximaal 25. Zes eerder onderzochte uitvoeringen blijven afzonderlijk vermeld. Groepsnummers kunnen verschuiven. Gebruik voor vervolgonderzoek de kaart-ID en uitvoeringssleutel uit de CSV. De veertien andere bronvragen uit fase 2A staan los van de beelden.

Lokale controles vanuit de hoofdmap met Python, Pillow en Node.js

```bash
python -m unittest discover -s tests
python scripts/validate_catalogue.py
python scripts/quality_gate.py
python scripts/audit_phase2b.py
node --test tests/search*.mjs
```

63 Python-tests en 17 zoektests geslaagd. De databasecontrole omvatte 218 sets, 23.996 Engelse kaarten en 28.422 beeldbestanden. De 28.422 beelden zijn gedecodeerd. De twee liggende beelden en één gedeeld Pocket-beeld uit [stap 20](../20-controle.csv) bleven de enige signalen. Het [controleprogramma](../../scripts/audit_phase2b.py) vergelijkt de import, bronbestanden, zoekindex en export. De productiewebshop en de gebundelde reservekopie in de preview zijn niet gewijzigd.

Na [publicatie](https://github.com/ZamexCards/TCGchecklist/commit/adbea6a3b14963d7439a3b835e05b134a67bdcb5) zijn alle 1.905 nieuwe paden teruggevonden in de openbare zoekindex én de openbare beeldinventaris. Vijf gedownloade beelden uit Base Set, Obsidian Flames, Brilliant Stars, Legend Maker en Neo Destiny kwamen overeen met hun gepubliceerde SHA-256.
