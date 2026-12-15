# Stap 37 · Taalversies koppelen

[Kaartgroepen](../data/language-links.json) · [Webshoppreview](https://zamexcards.zameykat.chatgpt.site)

Zoek in het verkoopformulier bijvoorbeeld op BRS 017. Bij Andere taalversies staat de Japanse S9 014. Selecteer de taal en kies daarna de uitvoering die op de eigen verkoopfoto staat. Je kunt in de Japanse catalogus ook SV2a 025 Pikachu invoeren om ピカチュウ te vinden. Gebruik daarvoor de setcode en het nummer van de gekozen taal.

## Dekking op 15 december 2026

4.216 groepen bevatten 10.587 kaartrecords. Er zijn 2.199 groepen met twee talen, 1.879 met drie en 138 met vier. Elk record hoort bij maximaal één groep. De overige kaarten blijven in hun eigen taal zoekbaar.

| Taal | Gekoppelde records |
|---|---:|
| Engels | 2.964 |
| Japans | 3.897 |
| Koreaans | 287 |
| Traditioneel Chinees | 3.434 |
| Vereenvoudigd Chinees | 5 |

## Controle en grenzen

De groepen bevatten fysieke basiskaarten. De kaart-ID, afzonderlijke uitvoering, verkoopfoto, prijs, staat, grading en voorraad blijven per aanbod gescheiden. Pocket valt buiten deze koppeling.

Voor Aziatische kaarten gebruikt het script de gedeelde kaartgegevens van [TCGdex](https://github.com/tcgdex/cards-database/tree/master/data-asia) en de lokale catalogi. Het controleert de kaartkenmerken en de illustrator. De Koreaanse catalogus gebruikt de bij stap 35 gecontroleerde namen en nummercorrecties. Zo komt Koreaans SV4M 065 overeen met Japans SV4M 066.

Engelse Pokémon worden gekoppeld bij een unieke overeenkomst in Pokédex-nummer, illustrator, HP, type, regulatiemarkering, aanvalskosten en zeldzaamheidscategorie. Bij CSMPiC ontbreekt de zeldzaamheid en is de vergelijking beperkt tot de Sun & Moon-reeks zonder Secret Rare en Rainbow Rare. Charizard V uit BRS is handmatig gekoppeld na beeldcontrole. Ook Pikachu 025 uit 151 is visueel vergeleken. De overige koppelingen zijn op gegevens gebaseerd. Herdrukken, afwijkende illustraties en ontbrekende bronvelden vragen aanvullende controle. Een overeenkomst garandeert geen identieke afwerking of marktwaarde.

## Opnieuw opbouwen

Voer vanuit de repository `python scripts/link_languages.py /pad/naar/cards-database/data-asia /pad/naar/dist/cards/languages.json` uit. Het tweede argument is optioneel en schrijft de zoekgegevens voor de preview. Controleer veranderde groepen en voer de tests uit voordat je de nieuwe gegevens publiceert.
