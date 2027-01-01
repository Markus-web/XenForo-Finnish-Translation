# XenForo suomeksi | XenForo Finnish Translation

[![Uusin julkaisu](https://img.shields.io/github/v/release/Markus-web/XenForo-Finnish-Translation?label=julkaisu)](https://github.com/Markus-web/XenForo-Finnish-Translation/releases/latest)
[![Tarkistus](https://github.com/Markus-web/XenForo-Finnish-Translation/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Markus-web/XenForo-Finnish-Translation/actions/workflows/validate.yml)
[![Lataukset](https://img.shields.io/github/downloads/Markus-web/XenForo-Finnish-Translation/total?label=lataukset)](https://github.com/Markus-web/XenForo-Finnish-Translation/releases)

Suomenkielinen kielipaketti [XenForo](https://xenforo.com/)-foorumille. Julkinen sivusto, sähköpostit ja hallintapaneeli toimivat suomeksi. Mukana on myös yli 30 lisäosan suomennos.

*Finnish language pack for XenForo 2.3, covering the core, Enhanced Search and more than 30 add-ons. Issues in English are welcome.*

| | |
|---|---|
| XenForo | **2.3.14** (`base_version_id` 2031470) |
| Ydin ja Enhanced Search | kaikki fraasit suomeksi |
| Fraaseja yhteensä | noin 16 100 |
| Kieli | Finnish (FI), `fi-FI` |
| Lisenssi | [MIT](LICENSE) |

**[Lataa uusin julkaisu](https://github.com/Markus-web/XenForo-Finnish-Translation/releases/latest)** (tiedosto `language-Finnish-FI.xml`) · [Muutokset](CHANGELOG.md) · [Ilmoita virheestä](https://github.com/Markus-web/XenForo-Finnish-Translation/issues/new/choose)

## Asennus

1. Lataa `language-Finnish-FI.xml` [uusimmasta julkaisusta](https://github.com/Markus-web/XenForo-Finnish-Translation/releases/latest).
2. Avaa hallintapaneelissa **Appearance > Languages > Import**.
3. Valitse tiedosto ja tuo se uutena kielenä (**Child of: No parent**).
4. Luo omille muokkauksillesi alakieli: **Add language**, ylätasoksi **Finnish (FI)**. Anna nimeksi esimerkiksi "Suomi" ja valitse samat päivämäärän ja lukujen asetukset.
5. Aseta alakieli foorumin oletuskieleksi.

Alakieli kannattaa, koska pakettia päivitettäessä kaikki sen omat fraasit korvataan. Alakielessä tekemäsi muokkaukset säilyvät.

Jos XenForosi on vanhempi kuin 2.3.14, tuonti varoittaa versiosta. Voit jatkaa: ylimääräisistä fraaseista ei ole haittaa.

## Päivittäminen

> **Overwrite language poistaa ensin kaikki kyseisen kielen fraasit.** Omat muokkaukset sekä suomenkieliset etuliitteiden, valikoiden ja widgetien nimet häviävät, jos ne on tehty suoraan kieleen Finnish (FI).

1. Vie nykyinen kieli talteen: **Languages > Finnish (FI) > Export**.
2. Jos olet muokannut kieltä Finnish (FI) suoraan, siirrä muokkaukset ensin alakieleen.
3. **Languages > Import**: valitse uusi tiedosto, **Overwrite language** ja **Finnish (FI)**.
4. Odota, että XenForo on rakentanut mallit uudelleen.

Ylikirjoitus ei muuta kielen päivämäärän muotoa. Suositus on `j.n.Y`, lyhyt muoto `j.n.Y` ja lyhyt tuore muoto `j.n.`.

## Mukana olevat lisäosat

Fraasit näkyvät vain, jos lisäosa on asennettu. Nämä on tarkistettu sarakkeen versiota vasten, ja kaikki niiden fraasit ovat suomeksi:

| Lisäosa | Tekijä | Versio |
|---|---|---|
| Ads Manager Lite | Siropu | 1.5.4 |
| Chat | Siropu | 2.5.14 |
| UI.X | ThemeHouse | 2.3.0 PL 3 |
| Holidays | ThemeHouse | 2.2.0 |
| App for Cloudflare | DigitalPoint | 1.10.1 |
| Known Bots | Hampel | 6.3.3 |
| Media Sites | s9e | 2.19.3 |
| Alert Improvements | Xon | 2.14.6 |
| Attachment Improvements | Xon | 2.7.2 |
| Email Queuing Enhancements | Xon | 2.4.4 |
| Search Improvements | Xon | 2.19.1 |
| Standard Library | Xon | 1.24.14 |
| User Mentions Improvements | Xon | 2.10.6 |
| Word Count Search | Xon | 2.13.0 |
| Moderator Panel | Andrew | 2.0.9 |
| Add-on Update Notifier | MaZ | 1.1.8 PL 1 |
| Change Content Owner or Date | TickTackk | 2.0.18 |
| Direct Message Button | BassMan | 1.5.0 |
| What's New Tweak | MrJinx | 2.2.2 PL 1 |
| Auto close | AndyB | 1.9 |
| Auto close by prefix | AndyB | 1.3 |
| Calendar | AndyB | 6.2 |
| Direct message search plus | AndyB | 1.8 |
| Email log | AndyB | 2.6 |
| Forum statistics plus | AndyB | 1.7 |
| History | AndyB | 2.7 |
| Inactive members | AndyB | 2.7 |
| Link manager | AndyB | 1.3 |
| Members recently online | AndyB | 3.1 |
| Most posts | AndyB | 2.2 |
| Trader | AndyB | 3.1 |
| Weekly newsletter | AndyB | 2.8 |

Mukana on myös suomennoksia, joita ei ole tarkistettu uusinta versiota vasten: ThemeHouse Connected Account Providers ja Username Color, Xonin User Activity sekä AndyB:n Logo email, Change date ja Version check.

XenForo Media Gallery ja Resource Manager puuttuvat vielä. Jos sinulla on niihin lisenssi ja voit auttaa, [avaa ilmoitus](https://github.com/Markus-web/XenForo-Finnish-Translation/issues/new/choose).

## Vianmääritys

| Oire | Ratkaisu |
|---|---|
| `Please upload a valid language XML file` | Nosta PHP:n `upload_max_filesize` ja `post_max_size` vähintään arvoon 5M ja käynnistä PHP uudelleen. |
| Osa tekstistä on englanniksi | Tarkista, että käyttäjän kieli on suomi. Odota, että mallien uudelleenrakennus valmistuu. Lisäosa voi myös puuttua paketista. |
| Omat muokkaukset hävisivät päivityksessä | Tuo talteen viemäsi kieli uutena kielenä ja siirrä muokkaukset alakieleen. |
| Päivämäärä on muotoa "1. Tammikuu 2027" | Vaihda kielen asetuksista lyhyeksi muodoksi `j.n.Y`. |

## Tekijätieto alatunnisteessa

Paketti lisää alatunnisteeseen linkin paketin tekijään (fraasi `extra_copyright`). Saat poistaa sen. Tyhjennä fraasi alakielessä: **Languages > Phrases**, hae `extra_copyright`.

## Osallistuminen

Korjaukset ovat tervetulleita. Aloita tiedostosta [CONTRIBUTING.md](CONTRIBUTING.md).

- [Tyyliopas ja sanasto](docs/tyyliopas.md)
- [Ylläpitosuunnitelma ja ohje uuden XenForo-version kääntämiseen](docs/yllapito.md)

Emojien, kielten ja valuuttojen nimet perustuvat Unicoden CLDR-aineistoon ([lisenssi](docs/unicode-lisenssi.txt)). XenForo on XenForo Ltd:n tavaramerkki. Tämä ei ole XenForon virallinen julkaisu.

## Käyttäjät

- [AvantClub.fi](https://www.avantclub.fi/)

Käytätkö pakettia? Lisää foorumisi listalle ilmoituksella tai pull requestilla.
