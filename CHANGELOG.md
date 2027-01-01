# Muutokset

Julkaisun numero on `v<XenForo-versio>-<järjestysnumero>`.

## v2.3.14-1 (2027-01-01)

Koko paketti on luettu läpi ja korjattu. Noin 10 400 fraasin teksti muuttui.

### Uutta

- Tuki XenForo 2.3.14:lle. Ytimen ja Enhanced Searchin kaikki fraasit ovat suomeksi, mukana 308 aiemmin puuttunutta.
- Emojien, kielten ja valuuttojen nimet tulevat Unicoden CLDR-aineistosta. Esimerkiksi maiden liput olivat aiemmin englanniksi.
- Työkalu `tools/kielipaketti.py` tarkistaa paketin, listaa puuttuvat fraasit ja tuo suomennoksia taulukosta.
- Tyyliopas, sanasto ja ylläpitosuunnitelma.

### Korjattu

- Käyttöehtojen suomennos (`terms_rules_text`) antoi sivustolle yksinoikeuden jäsenten sisältöön. Englanninkielinen teksti antaa ei-yksinomaisen oikeuden. **Tarkista foorumisi käyttöehdot, jos käytät oletustekstiä.**
- Noin 290 ytimen fraasia oli yhä englanniksi.
- Termit ovat yhtenäiset: thread on aina ketju, direct message yksityisviesti, alert ilmoitus ja administrator ylläpitäjä.
- Lyhyt päivämäärä on muotoa 1.1.2027. Aiempi muoto antoi "1. Tammikuu 2027".
- Paikkamerkit ja HTML-tagit vastaavat englantia kaikissa fraaseissa, joiden lähde on tarkistettu.

### Poistettu

- Yksittäisen foorumin omat tekstit: ketjujen etuliitteet, valikoiden kohdat ja widgetien otsikot. Tuonti korvasi niillä muiden foorumien tekstit.
- Sähköpostien alatunniste (`email_footer_html`, `email_footer_text`), joka on XenForossa oletuksena tyhjä.
- XenForo 1:n lisäosien fraasit. Ne löytyvät julkaisusta v2.3.12-1.
- ThemeHouse User Criteria, Donate ja Install & Upgrade, joiden fraasit olivat lähes kokonaan englanniksi. XenForo näyttää ne englanniksi kuten ennenkin.

### Päivittäjälle

**Overwrite language poistaa ensin kaikki kyseisen kielen fraasit**, myös omat muokkauksesi ja suomenkieliset etuliitteiden, valikoiden ja widgetien nimet. Aiempi ohje oli tältä osin väärä. Vie nykyinen kieli talteen ja lue README:n kohta [Päivittäminen](https://github.com/Markus-web/XenForo-Finnish-Translation#päivittäminen) ennen tuontia. Päivämäärän muoto ei muutu ylikirjoituksessa: vaihda se kielen asetuksista.

## v2.3.12-1 (2026-08-28)

- Kielipaketin `base_version_id` päivitetty XenForo 2.3.12:een (2031270).
- Puuttuvia lisäosafraaseja täydennetty (mm. ThemeHouse Holidays, Connected Account Providers).
- Aiemmin englanniksi jääneitä fraaseja suomennettu.
- README, asennusohjeet ja julkaisun tiedostonimi dokumentoitu.

Vanhemmat: [Releases](https://github.com/Markus-web/XenForo-Finnish-Translation/releases).
