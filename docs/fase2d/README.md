# Fase 2D · Testwinkel

De testomgeving staat los van de domeinnaam, boekhouding en betaalprovider van de winkel. De lokale demo blijft intact. Voor een herhaalbare proef gebruiken we één verkoper per testwinkel en één artikel per bestelling.

69. De eerdere browseropslag biedt geen centrale autorisatie. De afzonderlijke PostgreSQL-API in server/api bevat voorbereidend werk en is hier niet nodig.
70. De preview gebruikt een Worker, D1 voor testwinkels, artikelen en orders en R2 voor verkoopfoto’s. De migratie staat in drizzle. Er worden geen lokale gegevens automatisch gekopieerd.
71. Alleen de door het hostingplatform aangemelde eigenaar kan aanbod beheren en statussen wijzigen. De bestaande demorol geeft geen rechten. Een ingelogde gebruiker met de koperslink kan bestellen en eigen bestellingen zien. Geef de link alleen aan testers.
72. Voeg in de verkopersdemo een actieve kaart toe met foto, prijs en voorraad. Kies Testwinkel openen, meld je aan en maak een testwinkel. Kies Kaarten uit deze browser overzetten. Per winkel zijn tien verschillende lokale artikelen toegestaan, maximaal zes WebP-foto’s per artikel en 1–100 stuks. De oorspronkelijke demo en de kopie hebben daarna ieder hun eigen voorraad. Gebruik uitsluitend testmateriaal.
73. Open de testwinkel op een ander apparaat met hetzelfde account en kies Vernieuwen. Voor een koper gebruik je de koperslink met een ander account. Test losse en graded kaarten afzonderlijk.
74. De server controleert kaart en uitvoering tegen de fysieke catalogus. De prijs staat in centen. Per kaart telt 20 gram, tot en met 300 gram kost testverzending €5,80 en daarboven €7,50. Een bestelsleutel voorkomt dubbel verwerken. Reservering en afboeking gebeuren in één databasebatch.
75. Test Besteld, Klaar voor verzending en Verzonden. Annuleren kan vóór verzending en boekt de voorraad één keer terug. Er volgen geen echte betalingen, e-mails, facturen of zendingen.
76. Bouw na installatie met npm run build. Start Wrangler met dist/server/wrangler.json en een lokale D1-database met de gegenereerde migratie. Gebruik poort 8793. Draai node --test tests/*.mjs voor de catalogus, node tests/order.mjs voor de lokale transacties en python tests/trial.py voor de browserproef met Playwright, Pillow en CHROMIUM. De tests simuleren identiteit alleen lokaal.

## Resultaten op 16 december 2026

[Open de testwinkel](https://zamexcards.zameykat.chatgpt.site/#testwinkel) · versie 40. De gepubliceerde preview laadt de webshop, de kaartcatalogus en de nieuwe testinterface. De drie tabellen zijn aanwezig. Zonder sessie geeft de test-API HTTP 401.

Tien catalogus- en verkooptests geslaagd. Lokaal zijn de verkoper, een tweede browser met hetzelfde testaccount en een aparte koper getest met een Koreaanse PSA 10 en verkoopfoto. Twee gelijktijdige orders op één exemplaar leverden één reservering op. Opnieuw verzenden, een afwijkende prijs, rechten van derden, terugboeken bij annulering en de grens van 300 gram zijn gecontroleerd. De lokale tests simuleren identiteit. Twee echte accounts op de gepubliceerde versie blijven te controleren.

## Voor productie

Laat verkopers eerst goedkeuren. Regel bewaartermijnen, verwijdering van testgegevens, misbruiklimieten, herstelprocedure en toegang met echte winkelaccounts. Koppel de algemene winkelmand, afhalen, retouren, betaalbevestiging, ordermails en boekhouding in de gekozen productieomgeving. Test met echte afzonderlijke accounts voor vrijgave. Deze proef geeft geen toestemming voor een domeinomzetting.
