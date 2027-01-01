# Ohjeet tekoälyagenteille ja ylläpitäjille

Suomenkielinen kielipaketti XenForo 2.3:lle. Repositorio on julkinen. Kirjoita ohjeet, ilmoitukset ja commit-viestit suomeksi.

## Mitä missäkin on

| Polku | Sisältö |
|---|---|
| `language-Finnish-(FI).xml` | Kielipaketti, ainoa julkaistava tiedosto |
| `tools/kielipaketti.py` | `tarkista`, `puuttuvat`, `tuo`, `vertaa`, `erot` |
| `tools/testituonti.php` | Tuonti oikealle testifoorumille ja tuloksen tarkistus |
| `tools/oikoluku.py` | Sanat, joita Voikko ei tunne (luettava lista, ei hyväksymisehto) |
| `tools/cldr.py` | Uusien emojien ja lippujen nimet Unicoden aineistosta |
| `tools/uusi_versio.py` | Onko XenForosta uudempi versio (viikoittainen työnkulku) |
| `tools/poikkeukset.txt` | Fraasit, joiden merkit eroavat englannista tarkoituksella |
| `tests/` | Työkalujen testit |
| `docs/yllapito.md` | Uuden XenForo-version ja julkaisun vaiheet: aloita tästä |
| `docs/tyyliopas.md` | Sanasto ja kirjoitussäännöt |
| `docs/xenforo-resurssi.md` | xenforo.com-sivun tekstit |
| `CHANGELOG.md` | Muutokset. Julkaisun teksti tulee täältä |

## Tarkista ennen commitia

```sh
python3 -m unittest discover tests
python3 tools/kielipaketti.py tarkista --englanti /polku/xenforo
```

Ilman XenForo-asennusta jätä `--englanti` pois. Jos kielipaketti muuttui, aja myös `testituonti.php`.

## Säännöt

- Älä lisää XenForon tai lisäosien englanninkielisiä fraaseja, CSV-työtiedostoja, tunnuksia tai yksittäisen foorumin tietoja.
- Muuta fraaseja komennolla `tuo` tai muokkaamalla vain `CDATA`-osaa. Paikkamerkit ja HTML-tagit pysyvät samoina kuin englannissa.
- Noudata tyylioppaan sanastoa. Suomenna merkitys, älä sanajärjestystä.
- `main`-haaran push ajaa vain tarkistuksen. Tagi `v*` julkaisee paketin kaikille: kysy ylläpitäjältä ensin.
- Tuonnin valinta "Overwrite language" poistaa ensin kaikki kielen fraasit. Älä aja sitä kenenkään tuotantofoorumille ilman lupaa ja varmuuskopiota.
- Kun lisäät työkalun, lisää sille testi ja rivi yllä olevaan taulukkoon.
