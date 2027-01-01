"""Työkalun testit: python3 -m unittest discover tests"""
import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

JUURI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(JUURI / 'tools'))
import cldr  # noqa: E402
import kielipaketti as k  # noqa: E402
import oikoluku  # noqa: E402
import uusi_versio  # noqa: E402

MAARITTEET = {'title': 'Finnish (FI)', 'language_code': 'fi-FI', 'export_version': '2', 'base_version_id': '1'}


def f(otsikko, teksti, lisaosa='XF', versio=10):
    return k.Fraasi(otsikko, lisaosa, versio, '1.0', teksti)


class Testit(unittest.TestCase):
    def setUp(self):
        self.kansio = tempfile.TemporaryDirectory()
        self.addCleanup(self.kansio.cleanup)
        self.polku = Path(self.kansio.name) / 'fi.xml'

    def tarkista(self, *fraasit, englanti=None, **muut):
        k.kirjoita(self.polku, MAARITTEET, fraasit)
        return k.tarkista(self.polku, englanti and {e.otsikko: e for e in englanti}, **muut)

    def test_kirjoitus_ja_luku_sailyttavat_sisallon(self):
        alku = [f('a', 'rivi 1\nrivi 2 <b>&amp;</b> ]]> loppu'), f('b', 'ääkköset "lainaus"')]
        k.kirjoita(self.polku, MAARITTEET, alku)
        self.assertEqual((MAARITTEET, alku), k.lue(self.polku))

    def test_ehja_paketti(self):
        self.assertEqual([], self.tarkista(f('save', 'Tallenna'))[0])

    def test_virheet(self):
        for fraasi in (f('a', ''), f('thread_prefix.1', 'Myydään', ''), f('widget.oma', 'Otsikko', ''),
                       f('a', 'The user has been banned from this forum.'), f('a', 'KÃ¤yttÃ¤jÃ¤')):
            with self.subTest(fraasi=fraasi):
                self.assertEqual(1, len(self.tarkista(fraasi)[0]))

    def test_sama_fraasi_kahdesti(self):
        self.assertEqual(1, len(self.tarkista(f('a', 'yksi'), f('A', 'kaksi'))[0]))

    def test_oletussisalto_sallitaan(self):
        self.assertEqual([], self.tarkista(f('reaction_title.1', 'Tykkää', ''))[0])

    def test_englannin_tunnistus(self):
        for teksti in ('Tallenna muutokset', 'App for Cloudflare', 'Käyttäjä <a href="/the/user/is">linkki</a>'):
            self.assertFalse(k.englantia(teksti), teksti)
        self.assertTrue(k.englantia('Edit posts by anyone when they are deleted'))

    def test_merkit_verrataan_englantiin(self):
        englanti = [f('a', 'Hi {name}, <b>%s</b>')]
        self.assertEqual([], self.tarkista(f('a', 'Hei {name}, <b>%s</b>'), englanti=englanti)[0])
        virheet = self.tarkista(f('a', 'Hei {nimi}, %s'), englanti=englanti)[0]
        self.assertEqual(4, len(virheet), virheet)
        self.assertEqual([], self.tarkista(f('a', 'Hei'), englanti=englanti, poikkeukset={'a'})[0])

    def test_sanaston_rikkominen_on_varoitus(self):
        virheet, varoitukset, _ = self.tarkista(f('a', 'Uusi viestiketju'))
        self.assertEqual(([], 1), (virheet, len(varoitukset)))

    def test_puuttuvat_ja_tuonti(self):
        englanti = {e.otsikko: e for e in (f('a', 'Save'), f('b', 'Hi {name}', versio=20), f('c', 'New'))}
        k.kirjoita(self.polku, MAARITTEET, [f('a', 'Tallenna'), f('b', 'Moi {name}')])
        self.assertEqual([('b', 'muuttunut'), ('c', 'puuttuu')],
                         [(r[0], r[2]) for r in k.puuttuvat(self.polku, englanti)])
        muutetut, hylatyt = k.tuo(self.polku, [('b', 'Hei'), ('c', 'Uusi'), ('x', 'Tuntematon'), ('a', '')], englanti)
        self.assertEqual((['c'], 2), (muutetut, len(hylatyt)))
        k.tuo(self.polku, [('b', 'Hei {name}')], englanti)
        self.assertEqual([], list(k.puuttuvat(self.polku, englanti)))

    def test_sama_englanti_eri_suomennos(self):
        englanti = {e.otsikko: e for e in (f('a', 'Save'), f('b', 'save'), f('c', 'New'), f('d', 'Save', 'Tekija/Osa'))}
        fraasit = [f('a', 'Tallenna'), f('b', 'Säilytä'), f('c', 'Uusi'), f('d', 'Talleta')]
        self.assertEqual({'save': {'tallenna': 'a', 'säilytä': 'b'}}, k.suomennoserot(englanti, fraasit))

    def test_englanti_luetaan_asennuksesta(self):
        juuri = Path(self.kansio.name)
        for polku, otsikko in (('install/data', 'ydin'), ('src/addons/Tekija/Osa/_data', 'osa')):
            (juuri / polku).mkdir(parents=True)
            (juuri / polku / 'phrases.xml').write_text(
                f'<phrases><phrase title="{otsikko}" version_id="1" version_string="1"><![CDATA[x]]></phrase></phrases>')
        self.assertEqual({'ydin': 'XF', 'osa': 'Tekija/Osa'},
                         {o: e.lisaosa for o, e in k.lue_englanti(juuri).items()})

    def test_komentorivi(self):
        k.kirjoita(self.polku, MAARITTEET, [f('a', 'Tallenna')])
        englanti = Path(self.kansio.name) / 'en.xml'
        englanti.write_text('<phrases><phrase title="b" version_id="2" version_string="1"><![CDATA[New]]></phrase></phrases>')
        taulukko = Path(self.kansio.name) / 't.csv'
        yhteiset = ['--paketti', str(self.polku)]
        self.assertEqual(0, k.main([*yhteiset, 'puuttuvat', '--englanti', str(englanti), str(taulukko)]))
        with taulukko.open(encoding='utf-8', newline='') as t:
            rivit = list(csv.reader(t))
        rivit[1][4] = 'Uusi'
        with taulukko.open('w', encoding='utf-8', newline='') as t:
            csv.writer(t).writerows(rivit)
        self.assertEqual(0, k.main([*yhteiset, 'tuo', '--englanti', str(englanti), str(taulukko)]))
        self.assertEqual(['a', 'b'], [x.otsikko for x in k.lue(self.polku)[1]])
        self.assertEqual(0, k.main([*yhteiset, 'tarkista', '--englanti', str(englanti)]))


class UusiVersio(unittest.TestCase):
    def test_vain_vakaat_julkaisut(self):
        otsikot = ('XenForo 2.3.14 and Add-ons Released (Includes Security Fixes)', 'Welcome to XenForo 2.4',
                   'XenForo 2.3.11 &amp; Add-ons Released', 'XenForo 2.4.0 Beta 1 Released',
                   'Security updates for XenForo (2.2.0 to 2.3.12)')
        rss = '<rss>' + ''.join(f'<item><title>{o}</title></item>' for o in otsikot) + '</rss>'
        self.assertEqual([(2, 3, 14), (2, 3, 11)], uusi_versio.versiot(rss))

    def test_versiotunnus(self):
        self.assertEqual((2, 3, 14), uusi_versio.paketin_versio('2031470'))


class Cldr(unittest.TestCase):
    def test_nimet(self):
        fraasit = {'emoji.grin': 'Grinning face', 'emoji.flag_fi': 'Flag: Finland', 'emoji.x': 'Unknown',
                   'emoji.man': 'Man: beard: light'}
        tulos = cldr.suomenna(fraasit, {'1': 'grinning face', '2': 'man: beard: light'},
                              {'1': 'virnistävä naama', '2': 'mies: parta: vaalea'}, {'FI': 'Suomi'})
        self.assertEqual({'emoji.grin': 'Virnistävä naama', 'emoji.flag_fi': 'Lippu: Suomi',
                          'emoji.man': 'Mies: parta, vaalea'}, tulos)


class Oikoluku(unittest.TestCase):
    def test_vain_suomen_sanat(self):
        self.assertEqual(['ja', 'ääkköset'],
                         oikoluku.sanat('<b class="iso">Hei</b> {name} ja ääkköset https://a.fi/x <code>php</code> src/XF.php'))


class Testituonti(unittest.TestCase):
    @unittest.skipUnless(shutil.which('php'), 'php puuttuu')
    def test_syntaksi_ja_puuttuva_xenforo(self):
        tiedosto = str(JUURI / 'tools/testituonti.php')
        self.assertEqual(0, subprocess.run(['php', '-l', tiedosto], capture_output=True).returncode)
        self.assertEqual(2, subprocess.run(['php', tiedosto, str(JUURI)], capture_output=True).returncode)


if __name__ == '__main__':
    unittest.main()
