# Ylläpitosuunnitelma

Tavoite: jokaiselle vakaalle XenForo 2.3 -versiolle on täysi suomennos, ja virheet korjataan nopeasti.

## Mitä tuetaan

| Taso | Sisältö | Lupaus |
|---|---|---|
| 1 | XenForo-ydin ja XenForo Enhanced Search | Kaikki fraasit suomeksi, tarkistetaan jokaisessa julkaisussa |
| 2 | Lisäosat, jotka ovat käytössä testifoorumilla | Kaikki fraasit suomeksi, päivitetään julkaisun yhteydessä |
| 3 | Muut XenForo 2 -lisäosat | Mukana se, mikä on käännetty. Täydennetään pyynnöstä |
| - | XenForo 1 | Ei tueta. Vanhat fraasit ovat julkaisussa v2.3.12-1 |

README kertoo, mikä lisäosa kuuluu mihinkin tasoon. XenForo Media Gallery ja Resource Manager puuttuvat, koska niiden englanninkielisiä fraaseja ei ole ollut käytettävissä. Kumpikin voidaan lisätä, kun joku lisenssin omistaja auttaa kääntämisessä.

## Kun uusi XenForo-versio ilmestyy

Työnkulku `uusi-versio.yml` lukee XenForon tiedotteet kerran viikossa ja avaa ilmoituksen, kun paketti on uusinta vakaata versiota vanhempi. GitHub pysäyttää ajastuksen, jos repositoriossa ei ole muutoksia 60 päivään. Silloin sen voi käynnistää uudelleen Actions-välilehdeltä.

Tarvitset XenForo-asennuksen uudesta versiosta ja Python 3.9:n tai uudemman. Korvaa `/polku/xenforo` asennuksen kansiolla.

1. Katso, mitä puuttuu tai on muuttunut:

   ```sh
   python3 tools/kielipaketti.py puuttuvat --englanti /polku/xenforo puuttuvat.csv
   ```

2. Kirjoita suomennokset taulukon sarakkeeseen `suomi`. Noudata [tyyliopasta](tyyliopas.md). Poista rivit, joita et käännä. Jos vanha suomennos on yhä oikein, jätä se riville: tuonti merkitsee sen ajantasaiseksi.
3. Vie suomennokset pakettiin. Työkalu hylkää rivit, joiden paikkamerkit tai tagit eroavat englannista:

   ```sh
   python3 tools/kielipaketti.py tuo --englanti /polku/xenforo puuttuvat.csv
   ```

4. Päivitä kielipaketin alussa oleva `base_version_id`. Arvo on tiedoston `src/XF.php` kohdassa `$versionId`.
5. Tarkista kaikki:

   ```sh
   python3 tools/kielipaketti.py tarkista --englanti /polku/xenforo
   ```

6. Aja tuonti testifoorumilla. Testi tuo paketin XenForon omalla tuonnilla, vertaa jokaista fraasia ja poistaa testikielen. Se suostuu vain paikalliseen foorumiin:

   ```sh
   php tools/testituonti.php /polku/xenforo
   ```

   Aja se samalla käyttäjällä kuin foorumi, tarvittaessa kontissa. Katso sen jälkeen selaimella ainakin etusivu, ketju, viestin kirjoitus, yksityisviestit, rekisteröityminen, tilin asetukset, hallintapaneeli ja yksi sähköposti.
7. Päivitä `CHANGELOG.md` ja README:n versiotiedot.
8. Tee julkaisu.
9. Päivitä XenForon resurssisivu: tekstit ovat tiedostossa [xenforo-resurssi.md](xenforo-resurssi.md).

### Apuna kääntämisessä

| Komento | Milloin |
|---|---|
| `python3 tools/cldr.py --englanti /polku/xenforo emojit.csv` | XenForoon tuli uusia emojeja. Vie tulos komennolla `tuo` |
| `python3 tools/kielipaketti.py erot --englanti /polku/xenforo` | Samalle englannin tekstille on monta suomennosta. Osa on oikein: verbi ja substantiivi voivat erota |
| `python3 tools/oikoluku.py` | Kirjoitusvirheiden etsintä. Vaatii Voikon. Listalla on myös oikeita lainasanoja |

`puuttuvat.csv` sisältää XenForon englanninkielistä tekstiä. Älä lisää sitä repositorioon.

Komento `vertaa` näyttää, mitä kahden version välillä muuttui:

```sh
python3 tools/kielipaketti.py vertaa /polku/vanha /polku/uusi
```

## Julkaisu

Tagi on muotoa `v<XenForo-versio>-<järjestysnumero>`, esimerkiksi `v2.3.14-1`. Korjausjulkaisu samalle XenForo-versiolle kasvattaa järjestysnumeroa. Kun tagi lähetetään GitHubiin, työnkulku `release.yml` tarkistaa paketin ja julkaisee tiedoston `language-Finnish-FI.xml`. Julkaisun teksti tulee `CHANGELOG.md`-tiedoston saman version kohdasta.

## Tavoiteaikataulu

| Milloin | Mitä |
|---|---|
| Uusi vakaa XenForo-versio | Julkaisu kahden viikon kuluessa |
| Ilmoitus rikkinäisestä merkistä tai väärästä merkityksestä | Korjaus seuraavaan korjausjulkaisuun |
| Kolmen kuukauden välein | Lisäosien fraasien tarkistus ja avoimien ilmoitusten läpikäynti |
| XenForo 2.4 | Oma haara ensimmäisestä ladattavasta beetasta alkaen, julkaisu vakaan version jälkeen |

## Seuraavaksi

1. Valmistele XenForo 2.4. XenForon oma yhteisö käyttää sitä jo (24.12.2026), mutta vakaata versiota ei ole vielä julkaistu.
2. Käännä ThemeHouse User Criteria, Donate ja Install & Upgrade, jos joku käyttää niitä ja voi testata.
3. Etsi lisenssin omistaja, joka auttaa Media Galleryn ja Resource Managerin kanssa.
4. Pyydä muilta suomenkielisiltä foorumeilta palautetta termeistä.
