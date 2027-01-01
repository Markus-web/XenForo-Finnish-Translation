# Käännösten tyyliopas

Tämä opas pitää suomennoksen yhtenäisenä. Jos fraasi ja opas ovat ristiriidassa, korjaa fraasi.

## Periaatteet

1. Käännä merkitys, älä sanoja. Lue fraasi niin kuin näkisit sen sivulla.
2. Käytä yleiskieltä ja lyhyitä lauseita. Painikkeet ja valikot ovat lyhyitä.
3. Puhuttele lukijaa muodossa "sinä": "Voit muokata viestiäsi".
4. Painike on käskymuodossa: "Tallenna", "Lähetä vastaus", "Poista". Otsikko ja valikon kohta on substantiivi: "Asetukset", "Seuratut ketjut".
5. Vain ensimmäinen sana alkaa isolla: "Uusi viesti", ei "Uusi Viesti".
6. Yhdyssanat kirjoitetaan yhteen: "käyttäjäryhmä", "sähköpostiosoite". Vierasnimen ja suomen sanan välissä on yhdysmerkki: "XenForo-lisenssi", "HTML-koodi", "URL-osoite".
7. Taivuta fraasi niin, että se toimii millä tahansa arvolla. `{name}`-merkkiin ei voi liittää päätettä, joten käytä kiertoa: "Käyttäjän {name} viesti" eikä "{name}:n viesti".
8. Käännä vain teksti. Tuotenimet (XenForo, Cloudflare, Stripe) ja koodi jätetään ennalleen.
9. Ei emojeja eikä ylimääräisiä välilyöntejä.

## Mitä ei saa muuttaa

- Paikkamerkit: `{username}`, `{count}`, `{link}`. Sama määrä ja sama kirjoitusasu kuin englannissa.
- Muotoilumerkit: `%s`, `%d`, `%1$s`.
- HTML-tagit ja niiden määritteet, BB-koodit, rivinvaihdot.
- Koodiarvot, tiedostopolut ja osoitteet.

## Sanasto

| Englanti | Suomi | Huomaa |
|---|---|---|
| thread | ketju | ei "viestiketju", "aihe", "säie" eikä "keskustelu" |
| discussion | keskustelu | yleisnimi, kun englanti sanoo discussion |
| post | viesti | verbi: julkaista, lähettää |
| reply | vastaus, vastata | |
| direct message, conversation | yksityisviesti | ei "suora viesti" |
| profile post | profiiliviesti | |
| forum | foorumi | |
| board | foorumi, sivusto | |
| node | solmu | hallintapaneelissa |
| category | kategoria | |
| member | jäsen | |
| user | käyttäjä | |
| username | käyttäjätunnus | |
| user title | arvonimi | |
| user group | käyttäjäryhmä | |
| staff | henkilökunta | |
| administrator | ylläpitäjä | ei "järjestelmänvalvoja" |
| super administrator | pääylläpitäjä | |
| moderator | moderaattori | |
| super moderator | ylimoderaattori | |
| admin control panel | hallintapaneeli | |
| inline moderation | joukkomoderointi | |
| approval queue | hyväksyntäjono | |
| alert | ilmoitus | ei "hälytys" |
| notice | tiedote | erotetaan ilmoituksesta (alert) |
| report (verb, noun) | ilmiantaa, ilmianto | sisällön ilmiantaminen |
| warning | varoitus | |
| ban | porttikielto | |
| ignore | sivuuttaa | käyttäjän sivuuttaminen |
| follow, watch | seurata | |
| reaction | reaktio | |
| reaction score | reaktiopisteet | |
| trophy | palkinto | |
| bookmark | kirjanmerkki | |
| featured (content) | nostettu, nosto | sisällön nostaminen esiin |
| sticky, stick | kiinnitetty, kiinnittää | |
| soft delete | poistaa (palautettavissa) | |
| hard delete, permanently delete | poistaa pysyvästi | |
| undelete | palauttaa | |
| attachment | liite | |
| thumbnail | pikkukuva | |
| prefix | etuliite | |
| tag | tunniste | ei HTML-tagi |
| poll | kysely | |
| option | asetus | kyselyssä: vaihtoehto |
| permission | käyttöoikeus | |
| user group promotion | ylennys | |
| user upgrade, account upgrade | päivitys, tilin päivitys | maksullinen; eri asia kuin promotion |
| upgrade (software) | päivitys | |
| add-on | lisäosa | |
| style | tyyli | |
| style property | tyylin ominaisuus | |
| template | malli | |
| phrase | fraasi | ei "lause" |
| widget | widget | |
| criteria | ehdot | |
| cron entry | ajastettu tehtävä | |
| callback | takaisinkutsu | |
| token | tunnus | API ja kirjautuminen |
| two-step verification | kaksivaiheinen vahvistus | |
| passkey | pääsyavain | |
| log in, log out, sign up | kirjaudu sisään, kirjaudu ulos, rekisteröidy | |
| submit | lähetä | |
| prune | siivota, poistaa vanhat | |
| rebuild | rakentaa uudelleen | |
| label (bookmark) | merkintä | |
| ID | ID, tunnus | "käyttäjän ID", koska käyttäjätunnus on username |
| last activity | viimeksi paikalla | |
| what's new | uutta | |
| API scope | käyttöoikeusalue | |
| parent (node, style, language) | ylä-, ylätaso | yläsolmu, ylätyyli, yläkieli |
| spam cleaner | roskapostinpuhdistin | |
| user title ladder | arvonimiportaat | |
| sitemap | sivustokartta | |
| overlay | päällekkäisikkuna | |
| rich text editor | rikastekstieditori | |
| activity summary | toimintayhteenveto | |
| unapprove | perua hyväksyntä | |
| bounce (email) | palautus | |
| flood check | viestien vähimmäisväli | |
| discourage | lannistaa | |
| position (ad, widget) | sijainti | ei "tehtävä" |

## Päivämäärät ja luvut

Päivämäärä on muotoa 31.12.2026 ja kellonaika muotoa 14.30 tai 14:30 foorumin asetuksen mukaan. Desimaalierotin on pilkku ja tuhannet erotetaan välilyönnillä. Yksiköt: kt, Mt, Gt.

## Emojit

Emojien nimet tulevat Unicoden CLDR-aineiston suomenkielisistä nimistä. Älä muuta niitä yksitellen, ellei nimi puutu aineistosta.
