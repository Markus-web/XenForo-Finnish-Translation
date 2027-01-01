# Osallistuminen

Kiitos avusta. Pienikin korjaus auttaa kaikkia suomenkielisiä XenForo-foorumeita.

## Ilmoita virheestä

[Avaa ilmoitus](https://github.com/Markus-web/XenForo-Finnish-Translation/issues/new/choose). Kerro XenForo-versio, missä teksti näkyy, nykyinen teksti ja ehdotuksesi. Fraasin tunnus (title) nopeuttaa korjausta, mutta se ei ole pakollinen. Voit kirjoittaa suomeksi tai englanniksi.

## Korjaa itse

1. Lue [tyyliopas](docs/tyyliopas.md). Siinä ovat sanasto ja säännöt merkeistä.
2. Muokkaa tiedostoa `language-Finnish-(FI).xml`. Muuta vain `<![CDATA[...]]>`-osan sisältöä.
3. Aja tarkistus. Se vaatii vain Python 3.9:n tai uudemman:

   ```sh
   python3 tools/kielipaketti.py tarkista
   ```

   Jos sinulla on XenForo-asennus, lisää `--englanti /polku/xenforo`. Silloin työkalu vertaa myös paikkamerkit ja tagit englantiin.
4. Lähetä pull request. Yksi aihe kerrallaan, esimerkiksi yksi lisäosa.

Suuremman määrän fraaseja käännät helpoimmin taulukkona: katso [ylläpitosuunnitelma](docs/yllapito.md). Työkalut ja säännöt ovat koottuna tiedostossa [AGENTS.md](AGENTS.md).

## Mitä ei oteta mukaan

- XenForon tai lisäosien englanninkielisiä fraasitiedostoja. Ne ovat lisensoitua sisältöä.
- Yksittäisen foorumin omia tekstejä: ketjujen etuliitteitä, valikoiden kohtia ja widgetien otsikoita. Tuonti korvaisi niillä muiden foorumien tekstit.
- XenForo 1:n lisäosien fraaseja.
