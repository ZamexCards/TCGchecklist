# ZamexCards · Controle van 127 broncodes en drie illustratoren

16 december 2026 · [Gecontroleerde databaseversie](https://github.com/ZamexCards/TCGchecklist/tree/f4cbbe023dcebad966fe30ef8e47c0d8d364aeb4/data)

De weekcontrole vergelijkt codes per taal. Een afwijking kan verwijzen naar een bestaande kaart, een lege bronlijst of een nog toe te voegen set. Dit rapport laat de catalogus en de telling intact.

| Groep | Meldingen | Advies |
|---|---:|---|
| Herhaalde CS-gegevens | 45 | Apart volgen tot de bron echte kaartlijsten biedt |
| Taiwan in de vereenvoudigd Chinese bron | 7 | Als verklaard tonen zolang de exacte vergelijking slaagt |
| Chinese CSM-codes | 8 | Zes waarschijnlijke alternatieve codes en twee conflicten controleren |
| Engelse verzamelgroepen | 3 | Bestaande kaarten met filters ontsluiten |
| Koreaans | 64 | Officiële producten gevonden. Controleer iedere druk vóór import |

## Drie afzonderlijke drukken

| Kaart en eigen scan | Bevinding | Registratieadvies |
|---|---|---|
| [Detective Pikachu SM170](https://zamexcards.github.io/TCGchecklist/assets/sets/smp/SM170.png) | [De drukvergelijking](https://bulbapedia.bulbagarden.net/wiki/Detective_Pikachu_(SM_Promo_170)) onderscheidt de filmillustratie op nummer 10 van de onbekende maker van de promo. | Geen studiocredit overnemen |
| [Imakuni? 63/83](https://zamexcards.github.io/TCGchecklist/assets/sets/g1/63.webp) | [De galerij](https://bulbapedia.bulbagarden.net/wiki/Imakuni%3F_(Generations_63)) noemt Takumi Akabane bij de oudere ongenummerde promo. De maker van de Generations-druk is onbekend. | Geen fotograaf uit de eerdere druk invullen |
| [Ancient Mew](https://zamexcards.github.io/TCGchecklist/assets/sets/miscp/001.png) | [De kaarthistorie](https://bulbapedia.bulbagarden.net/wiki/Ancient_Mew_(The_Power_of_One_promo)) geeft geen bevestigde illustrator. | Naam leeg laten |

Gebruik voor alle drie de status **Gecontroleerd, maker onbekend**. Bewaar bron, druk en controledatum apart van het naamveld. Heropen zodra de bron een naam toevoegt. Zo blijft zoeken op illustrator zuiver.

## 45 vermeldingen met dezelfde voorlopige gegevens

De [TCGdex-bronbestanden](https://github.com/tcgdex/cards-database/tree/master/data-asia/S) bevatten voor 15 codes dezelfde voorlopige gegevens voor drie talen. Ze gebruiken dezelfde naam per taal, 101 als aantal en een opmerking dat de gegevens nog moeten worden ingevuld. De bron-ID CS4 staat in CS4.5.ts. Maak geen sets aan op basis van deze waarden. Heropen per taal en code wanneer naam, aantal of kaartlijst verandert.

| Japans | Koreaans | Traditioneel Chinees |
|---|---|---|
| ja:CS1.5 | ko:CS1.5 | zh-tw:CS1.5 |
| ja:CS1a | ko:CS1a | zh-tw:CS1a |
| ja:CS1b | ko:CS1b | zh-tw:CS1b |
| ja:CS2.5 | ko:CS2.5 | zh-tw:CS2.5 |
| ja:CS2a | ko:CS2a | zh-tw:CS2a |
| ja:CS2b | ko:CS2b | zh-tw:CS2b |
| ja:CS3.5 | ko:CS3.5 | zh-tw:CS3.5 |
| ja:CS3D | ko:CS3D | zh-tw:CS3D |
| ja:CS3a | ko:CS3a | zh-tw:CS3a |
| ja:CS3b | ko:CS3b | zh-tw:CS3b |
| ja:CS4 | ko:CS4 | zh-tw:CS4 |
| ja:CS4Da | ko:CS4Da | zh-tw:CS4Da |
| ja:CS4a | ko:CS4a | zh-tw:CS4a |
| ja:CS4b | ko:CS4b | zh-tw:CS4b |
| ja:CSA | ko:CSA | zh-tw:CSA |

## 15 Chinese codes

Bij zeven codes komen kaart-ID zonder taalvoorvoegsel, naam en nummer voor alle 829 aangeleverde regels overeen met Taiwan. De automatische vergelijking bestaat al. Laat deze codes herkenbaar in de bronhistorie en tel ze alleen als open wanneer de vergelijking afwijkt.

| Bron | Bestaande set | Exact overeenkomende regels |
|---|---|---:|
| zh-cn:SV10 | zh-tw:SV10 | 98 |
| zh-cn:SV7 | zh-tw:SV7 | 132 |
| zh-cn:SV7a | zh-tw:SV7a | 64 |
| zh-cn:SV8 | zh-tw:SV8 | 106 |
| zh-cn:SV8a | zh-tw:SV8a | 237 |
| zh-cn:SV9 | zh-tw:SV9 | 100 |
| zh-cn:SV9a | zh-tw:SV9a | 92 |

Voor de acht andere codes is het bronaantal vergeleken met alle lokale kaartvermeldingen inclusief geheime nummers. De bron levert geen individuele kaarten voor deze codes. Een gelijke telling ondersteunt een mogelijke koppeling, maar bewijst de identiteit niet.

| Bron | Mogelijke lokale code | Bronaantal | Lokaal totaal | Advies |
|---|---|---:|---:|---|
| [zh-cn:csm1a](https://api.tcgdex.net/v2/zh-cn/sets/csm1a) | zh-cn:CSM1aC | 211 | 211 | Controleer druk en nummering |
| [zh-cn:csm1b](https://api.tcgdex.net/v2/zh-cn/sets/csm1b) | zh-cn:CSM1bC | 204 | 204 | Controleer druk en nummering |
| [zh-cn:csm1c](https://api.tcgdex.net/v2/zh-cn/sets/csm1c) | zh-cn:CSM1cC | 212 | 212 | Controleer druk en nummering |
| [zh-cn:csm1.5](https://api.tcgdex.net/v2/zh-cn/sets/csm1.5) | zh-cn:CSM1.5C | 151 | 88 | Conflict, gescheiden houden |
| [zh-cn:csm2c](https://api.tcgdex.net/v2/zh-cn/sets/csm2c) | zh-cn:CSM2cC | 192 | 192 | Controleer druk en nummering |
| [zh-cn:csm2a](https://api.tcgdex.net/v2/zh-cn/sets/csm2a) | zh-cn:CSM2aC | 194 | 194 | Controleer druk en nummering |
| [zh-cn:csm2b](https://api.tcgdex.net/v2/zh-cn/sets/csm2b) | zh-cn:CSM2bC | 193 | 193 | Controleer druk en nummering |
| [zh-cn:csm2.5](https://api.tcgdex.net/v2/zh-cn/sets/csm2.5) | zh-cn:CSM2.5C | 151 | 99 | Conflict, gescheiden houden |

## Drie Engelse verzamelgroepen

- **rc** omvat twee mogelijke groepen. Legendary Treasures heeft RC1–RC25 en Generations RC1–RC32. Laat de gebruiker de hoofdset kiezen om dubbele nummers uit elkaar te houden.
- **wp** komt overeen met [zeven bekende W-promokaarten](https://tcgpromos.com/sets/wp). De uitvoeringen staan al als wotc of w-promo bij base2-60, base3-50, base4-63, base5-19, base5-32, gym1-54 en gym2-37. Ze hebben nog geen afzonderlijk bevestigd beeld. Koppel alleen deze zeven uitvoeringen aan de groep.
- **jumbo** levert bij zoeken naar Jumbo of Oversize in de uitvoeringsnaam 218 treffers bij 210 kaart-ID’s. Maak een formaatfilter. Controleer volledigheid met een afzonderlijke checklist.

## 64 Koreaanse producten

Elke link verwijst naar Pokémon Korea. Zes paren delen een productpagina. De productmatch geeft een aanknopingspunt voor onderzoek. Controleer vervolgens de kaartnummers, taal, afbeelding, uitvoering en eventuele uitzonderingen per kaart. Behoud de oorspronkelijke code voor vergelijking met de bron.

Begin bij S9a, S10D, S10P en S10a. Deze sluiten aan op de al opgenomen S9. Controleer S11 apart vanwege de afwijkende bronnaam.

| Code | Naam uit bron | Productpagina | Productdatum |
|---|---|---|---|
| SM1S | 썬 컬렉션 | [썬 컬렉션 / 문 컬렉션](https://pokemoncard.co.kr/card/99) | 2017-02-09 |
| SM1M | 문 컬렉션 | [썬 컬렉션 / 문 컬렉션](https://pokemoncard.co.kr/card/99) | 2017-02-09 |
| SM1+ | 썬&문 | [썬&문](https://pokemoncard.co.kr/card/103) | 2017-03-24 |
| SM2K | 알로라의 햇빛 | [알로라의 햇빛 / 알로라의 달빛](https://pokemoncard.co.kr/card/106) | 2017-04-20 |
| SM2L | 알로라의 달빛 | [알로라의 햇빛 / 알로라의 달빛](https://pokemoncard.co.kr/card/106) | 2017-04-20 |
| SM3H | 어둠을 밝힌 무지개 | [어둠을 밝힌 무지개 / 빛을 삼킨 어둠](https://pokemoncard.co.kr/card/112) | 2017-07-07 |
| SM3N | 빛을 삼킨 어둠 | [어둠을 밝힌 무지개 / 빛을 삼킨 어둠](https://pokemoncard.co.kr/card/112) | 2017-07-07 |
| SM4A | 초차원의 침략자 | [각성의 용사 / 초차원의 침략자](https://pokemoncard.co.kr/card/116) | 2017-10-13 |
| SM4S | 각성의 용사 | [각성의 용사 / 초차원의 침략자](https://pokemoncard.co.kr/card/116) | 2017-10-13 |
| SM3p | 빛나는 전설 | [빛나는 전설](https://pokemoncard.co.kr/card/118) | 2017-11-09 |
| SM4+ | GX 배틀부스트 | [GX 배틀부스트](https://pokemoncard.co.kr/card/120) | 2017-12-13 |
| SM5M | 울트라문 | [울트라썬 / 울트라문](https://pokemoncard.co.kr/card/124) | 2018-01-17 |
| SM5S | 울트라썬 | [울트라썬 / 울트라문](https://pokemoncard.co.kr/card/124) | 2018-01-17 |
| SM5+ | 울트라포스 | [울트라포스](https://pokemoncard.co.kr/card/128) | 2018-03-08 |
| SM6 | 금단의 빛 | [금단의 빛](https://pokemoncard.co.kr/card/130) | 2018-04-06 |
| SM6a | 드래곤스톰 | [드래곤스톰](https://pokemoncard.co.kr/card/132) | 2018-06-01 |
| SM6b | 챔피언로드 | [챔피언로드](https://pokemoncard.co.kr/card/137) | 2018-07-02 |
| SM7 | 창공의 카리스마 | [창공의 카리스마](https://pokemoncard.co.kr/card/140) | 2018-07-24 |
| SM7b | 페어리라이즈 | [페어리라이즈](https://pokemoncard.co.kr/card/144) | 2018-09-19 |
| SM8 | 버스트임팩트 | [버스트임팩트](https://pokemoncard.co.kr/card/149) | 2018-10-16 |
| SM7a | 플라스마 스파크 | [플라스마 스파크](https://pokemoncard.co.kr/card/152) | 2018-11-15 |
| SM8a | 다크오더 | [다크오더](https://pokemoncard.co.kr/card/155) | 2018-12-13 |
| SM9 | 태그볼트 | [태그볼트](https://pokemoncard.co.kr/card/156) | 2019-01-16 |
| SM8b | GX 울트라샤이니 ULTIMATE | [GX 울트라샤이니](https://pokemoncard.co.kr/card/163) | 2019-02-28 |
| SM9a | 나이트유니슨 | [나이트유니슨](https://pokemoncard.co.kr/card/166) | 2019-03-20 |
| SM9b | 풀메탈월 | [풀메탈월](https://pokemoncard.co.kr/card/169) | 2019-04-12 |
| SMP2 | 명탐정 피카츄 | [명탐정 피카츄](https://pokemoncard.co.kr/card/178) | 2019-04-26 |
| SM10 | 더블블레이즈 | [더블블레이즈](https://pokemoncard.co.kr/card/180) | 2019-05-10 |
| SM10a | GG엔드 | [GG엔드](https://pokemoncard.co.kr/card/198) | 2019-06-12 |
| SM10b | 스카이레전드 | [스카이레전드](https://pokemoncard.co.kr/card/203) | 2019-07-10 |
| SM11 | 미라클트윈 | [미라클트윈](https://pokemoncard.co.kr/card/211) | 2019-08-07 |
| SM11a | 리믹스바우트 | [리믹스바우트](https://pokemoncard.co.kr/card/224) | 2019-09-10 |
| SM11b | 드림리그 | [드림리그](https://pokemoncard.co.kr/card/257) | 2019-10-11 |
| SM12 | 얼터제네시스 | [얼터제네시스](https://pokemoncard.co.kr/card/261) | 2019-11-14 |
| SM12a | TAG TEAM GX 태그올스타즈 | [TAG TEAM GX 태그올스타즈](https://pokemoncard.co.kr/card/271) | 2019-12-06 |
| S1H | 실드 | [소드 / 실드](https://pokemoncard.co.kr/card/286) | 2020-02-07 |
| S1W | 소드 | [소드 / 실드](https://pokemoncard.co.kr/card/286) | 2020-02-07 |
| S1a | VMAX라이징 | [VMAX라이징](https://pokemoncard.co.kr/card/291) | 2020-03-26 |
| S2 | 반역크래시 | [반역크래시](https://pokemoncard.co.kr/card/297) | 2020-04-16 |
| S2a | 폭염워커 | [폭염워커](https://pokemoncard.co.kr/card/313) | 2020-06-16 |
| S3 | 무한존 | [무한존](https://pokemoncard.co.kr/card/317) | 2020-07-22 |
| S3a | 전설의 고동 | [전설의 고동](https://pokemoncard.co.kr/card/320) | 2020-09-16 |
| S4 | 앙천의 볼트태클 | [앙천의 볼트태클](https://pokemoncard.co.kr/card/333) | 2020-10-21 |
| S4a | 샤이니스타V | [샤이니스타 V](https://pokemoncard.co.kr/card/343) | 2020-12-18 |
| S5R | 연격마스터 | [연격마스터](https://pokemoncard.co.kr/card/349) | 2021-02-24 |
| S5I | 일격마스터 | [일격마스터](https://pokemoncard.co.kr/card/350) | 2021-02-24 |
| S5a | 쌍벽의 파이터 | [쌍벽의 파이터](https://pokemoncard.co.kr/card/360) | 2021-04-21 |
| S6K | 칠흑의 가이스트 | [칠흑의 가이스트](https://pokemoncard.co.kr/card/364) | 2021-06-04 |
| S6H | 백은의 랜스 | [백은의 랜스](https://pokemoncard.co.kr/card/365) | 2021-06-04 |
| S6a | 이브이 히어로즈 | [이브이 히어로즈](https://pokemoncard.co.kr/card/376) | 2021-08-11 |
| S7R | 창공의스트림 | [창공스트림](https://pokemoncard.co.kr/card/379) | 2021-09-08 |
| S7D | 마천퍼펙트 | [마천퍼펙트](https://pokemoncard.co.kr/card/380) | 2021-09-08 |
| S8a | 25th Anniversary | [25th ANNIVERSARY COLLECTION](https://pokemoncard.co.kr/card/387) | 2021-10-22 |
| S8 | 퓨전아츠 | [퓨전아츠](https://pokemoncard.co.kr/card/392) | 2021-12-01 |
| S8b | VMAX 클라이맥스 | [VMAX 클라이맥스](https://pokemoncard.co.kr/card/401) | 2022-01-26 |
| S9a | 배틀리전 | [배틀리전](https://pokemoncard.co.kr/card/417) | 2022-04-27 |
| S10P | 스페이스저글러 | [스페이스 저글러](https://pokemoncard.co.kr/card/429) | 2022-05-20 |
| S10D | 타임게이저 | [타임게이저](https://pokemoncard.co.kr/card/430) | 2022-05-20 |
| S10b | Pokémon GO | [Pokémon GO](https://pokemoncard.co.kr/card/439) | 2022-06-17 |
| S10a | 다크판타스마 | [다크판타스마](https://pokemoncard.co.kr/card/447) | 2022-07-22 |
| S11 | 트리플렛비트 | [로스트어비스](https://pokemoncard.co.kr/card/468) | 2022-09-02 |
| S11a | 백열의 아르카나 | [백열의 아르카나](https://pokemoncard.co.kr/card/479) | 2022-10-14 |
| S12 | 패러다임트리거 | [패러다임트리거](https://pokemoncard.co.kr/card/499) | 2022-11-30 |
| S12a | VSTAR 유니버스 | [VSTAR 유니버스](https://pokemoncard.co.kr/card/506) | 2023-01-13 |

Let bij S11 op de naam 로스트어비스 (Lost Abyss). De bron noemt 트리플렛비트. Controleer ook de afwijkende productnamen bij S7R en SM8b. Neem geen Japanse releasedatum over voor Korea.

## Voorstel voor het beheer

Bewaar de ruwe 127 signalen voor controle. Toon daarnaast per taal de categorie, het bewijs, de datum en de volgende actie. Een bevestigde uitzondering moet vanzelf opnieuw opengaan als de aangeleverde gegevens veranderen. Controleer na iedere import op dubbele kaart-ID’s, verdwenen uitvoeringen en verschillen tussen zoeken, verkoop en beheer.
