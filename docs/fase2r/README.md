# Fase 2R – voortgang op 17 december 2026

## A1 – Controle van de 72 broncodes

- [Korea](producten.csv) bevat voor 61 codes de overeenkomstige productpagina, datum en eerste officiële kaart. De 55 producten omvatten zes gedeelde pagina’s. De eerste kaart en de titel zijn per code gecontroleerd. De oorspronkelijke SM4+ blijft gescheiden van REMASTER. Een productvermelding bewijst geen volledige nummerreeks.
- [China](china.csv) bevat de acht broncontroles. De lokale kaarten hebben per set een doorlopende reeks. Alle acht bronlijsten leveren nul individuele kaarten. Zes gelijke aantallen zijn onvoldoende om drukken samen te voegen. De bron noemt voor csm1.5 en csm2.5 elk 151 kaarten. De lokale reeksen omvatten 88 en 99 kaarten. Geen aliassen of extra kaarten toegevoegd.
- [Engelse groepen](../../data/collection-members.json) houden de 25 RC-nummers van Legendary Treasures en de 32 van Generations gescheiden. Voor W zijn de zeven bestaande uitvoeringen gecontroleerd. Jumbo en Oversize leveren 218 uitvoeringen van 210 kaarten op. De bron noemt 160 zonder individuele kaartregels. De selectie is een formaatfilter en geen bevestiging van een volledige checklist.

De oorspronkelijke bronmeldingen blijven zichtbaar. Controleer de Engelse selectie met `python scripts/review_collections.py`. Voor een herstart zijn de Koreaanse bronreeksen en eerste kaartpagina’s vastgelegd in de producttabel. Verwerk alleen ontbrekende sets en bewaar afwijkingen afzonderlijk.
