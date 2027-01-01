#!/usr/bin/env python3
"""Suomenkielisen XenForo-kielipaketin työkalu. Vaatii vain Python 3.9:n tai uudemman.

  tarkista   tarkistaa kielipaketin; englanninkielisen lähteen kanssa myös merkit ja kattavuuden
  puuttuvat  kirjoittaa kääntämättömät ja vanhentuneet fraasit CSV-tiedostoon
  tuo        vie CSV-tiedoston suomennokset kielipakettiin
  vertaa     kertoo, mitä fraaseja kahden XenForo-version välillä muuttui
  erot       luettelee samat englannin tekstit, jotka on suomennettu eri tavoin

Englanninkielinen lähde on XenForo-asennuksen kansio tai sen phrases.xml-tiedosto
(install/data/phrases.xml, src/addons/*/_data/phrases.xml). XenForon englanninkieliset
fraasit ovat lisensoitua sisältöä: älä lisää niitä tähän repositorioon.
"""
import argparse
import collections
import csv
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

PAKETTI = Path(__file__).resolve().parent.parent / 'language-Finnish-(FI).xml'

# Rivit, joilla ei ole lisäosaa, ovat foorumin omaa sisältöä: etuliitteitä, valikoita ja
# widgetien otsikoita. Tuonti korvaisi niillä muiden foorumien nimet. Sallittuja ovat vain
# XenForon asennuksen oletukset ja ThemeHouse Holidays -lisäosan juhlapäivät.
OLETUSSISALTO = re.compile(
    r'^(reaction_title\.[1-6]|trophy_(title|description)\.[1-9]'
    r'|warning_(title|conv_title|conv_text)\.[1-4]'
    r'|user_field_title\.(skype|facebook|twitter)|editor_dropdown\.xfList'
    r'|thholidays_holiday\.\d+)$')


def oma_sisalto(fraasi):
    """Onko fraasi yksittäisen foorumin omaa sisältöä, jota ei julkaista?"""
    return fraasi.lisaosa == '' and not OLETUSSISALTO.match(fraasi.otsikko)


# Sanat, joita tyyliopas ei salli. Nämä ovat varoituksia, eivät virheitä.
VALTETTAVAT = {
    'viestiketju': 'ketju', 'hälyty': 'ilmoitus', 'suora viesti': 'yksityisviesti',
    'suorat viestit': 'yksityisviestit', 'järjestelmänvalvoj': 'ylläpitäjä',
    'säie': 'ketju', 'säikee': 'ketju', 'vimpain': 'widget',
}
# Englannin sanat, joita suomessa ei ole. Kaksi eri sanaa riittää tunnistukseen.
ENGLANTI = set(
    'the and you your this that with from have has are is was were will would can cannot be been not '
    'for of to in on by or if an all any more when which there please enter select users user thread '
    'threads post posts message messages view show delete edit add new been here their they them own '
    'after before must should could into than then only other these those who what where'.split())
# Tunnistetut nimet ja tekniset rivit, jotka pysyvät englanniksi.
SALLITTU_ENGLANTI = re.compile(
    r'^(cf_|code_language|currency\.|language_code|s9e|con_acc|zone_|account_|skip_to_content$)')

PAIKKA = re.compile(r'\{[A-Za-z0-9_$.]+\}|%(?:\d\$)?[sd]\b')
TAGI = re.compile(r'</?[A-Za-z][A-Za-z0-9]*')
Fraasi = collections.namedtuple('Fraasi', 'otsikko lisaosa versio_id versio teksti')


def lue(polku):
    """Palauttaa kielipaketin juuren määritteet ja fraasit tiedoston järjestyksessä."""
    juuri = ElementTree.parse(polku).getroot()
    return dict(juuri.attrib), [
        Fraasi(p.get('title'), p.get('addon_id', ''), int(p.get('version_id') or 0),
               p.get('version_string', ''), p.text or '') for p in juuri.iter('phrase')]


def lue_englanti(polku):
    """Lukee englanninkieliset fraasit tiedostosta tai XenForo-asennuksen kansiosta."""
    polku = Path(polku)
    if polku.is_file():
        tiedostot = [(None, polku)]
    else:
        tiedostot = [(None, polku / 'install/data/phrases.xml')]
        tiedostot += [('/'.join(t.parts[len((polku / 'src/addons').parts):-2]), t)
                      for t in sorted((polku / 'src/addons').glob('**/_data/phrases.xml'))]
        tiedostot = [(a, t) for a, t in tiedostot if t.is_file()]
    if not tiedostot:
        raise SystemExit(f'Englanninkielisiä fraaseja ei löytynyt: {polku}')
    tulos = {}
    for lisaosa, tiedosto in tiedostot:
        for f in lue(tiedosto)[1]:
            tulos[f.otsikko] = f._replace(lisaosa=lisaosa or f.lisaosa or 'XF')
    return tulos


def kirjoita(polku, maaritteet, fraasit):
    """Kirjoittaa paketin XenForon oman viennin muodossa, yksi fraasi kerrallaan."""
    def arvo(s):
        return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                .replace('"', '&quot;'))
    rivit = ['<?xml version="1.0" encoding="utf-8"?>',
             '<language ' + ' '.join(f'{k}="{arvo(v)}"' for k, v in maaritteet.items()) + '>']
    for f in fraasit:
        teksti = f.teksti.replace(']]>', ']]]]><![CDATA[>')
        rivit.append(f'<phrase title="{arvo(f.otsikko)}" addon_id="{arvo(f.lisaosa)}" '
                     f'version_id="{f.versio_id}" version_string="{arvo(f.versio)}">'
                     f'<![CDATA[{teksti}]]></phrase>')
    Path(polku).write_text('\n'.join(rivit + ['</language>', '']), encoding='utf-8', newline='\n')


def englantia(teksti):
    """Arvioi, onko teksti jäänyt englanniksi."""
    puhdas = re.sub(r'<code>.*?</code>|<[^>]+>|\{[^}]*\}|\[[^\]]*\]|\S+/\S*|&\w+;|"[^"]*"', ' ', teksti, flags=re.S)
    sanat = re.findall(r"[a-zåäö']+", puhdas.lower())
    osumat = [s for s in sanat if s in ENGLANTI]
    return len(set(osumat)) >= 2 and len(osumat) * 5 >= len(sanat)


def merkkierot(englanti, suomi):
    """Palauttaa luettelon paikkamerkkien ja HTML-tagien eroista."""
    erot = []
    for lauseke in (PAIKKA, TAGI):
        a = collections.Counter(x.lower() if lauseke is TAGI else x for x in lauseke.findall(englanti))
        b = collections.Counter(x.lower() if lauseke is TAGI else x for x in lauseke.findall(suomi))
        erot += [f'puuttuu {x}' for x in (a - b)] + [f'ylimääräinen {x}' for x in (b - a)]
    return erot


def lue_poikkeukset(polku):
    """Fraasit, joiden merkit eroavat englannista tarkoituksella."""
    if not polku.is_file():
        return set()
    return {r.split('#')[0].strip() for r in polku.read_text(encoding='utf-8').splitlines()} - {''}


def tarkista(polku, englanti=None, poikkeukset=frozenset()):
    """Palauttaa (virheet, varoitukset, tiedot)."""
    virheet, varoitukset, tiedot = [], [], []
    data = Path(polku).read_bytes()
    if data.startswith(b'\xef\xbb\xbf'):
        virheet.append('tiedoston alussa on BOM')
    if b'\r' in data:
        virheet.append('tiedostossa on CR-rivinvaihtoja')
    try:
        data.decode('utf-8')
        maaritteet, fraasit = lue(polku)
    except (UnicodeDecodeError, ElementTree.ParseError) as virhe:
        return virheet + [f'tiedostoa ei voi lukea: {virhe}'], varoitukset, tiedot
    if maaritteet.get('language_code') != 'fi-FI' or maaritteet.get('export_version') != '2':
        virheet.append('language_code tai export_version on väärä')
    tiedot.append(f'{len(fraasit)} fraasia, pohjaversio {maaritteet.get("base_version_id")}')
    for otsikko, maara in collections.Counter(f.otsikko.lower() for f in fraasit).items():
        if maara > 1:
            virheet.append(f'{otsikko}: sama fraasi {maara} kertaa')
    for f in fraasit:
        if oma_sisalto(f):
            virheet.append(f'{f.otsikko}: yksittäisen foorumin omaa sisältöä')
        if not f.teksti.strip():
            virheet.append(f'{f.otsikko}: tyhjä fraasi')
        if '\ufffd' in f.teksti or re.search(r'Ã[¤¶…„–]', f.teksti):
            virheet.append(f'{f.otsikko}: rikkinäinen merkistö')
        if englantia(f.teksti) and not SALLITTU_ENGLANTI.match(f.otsikko) and f.otsikko not in poikkeukset:
            virheet.append(f'{f.otsikko}: näyttää englannilta: {f.teksti[:60]!r}')
        for sana, parempi in VALTETTAVAT.items():
            if sana in f.teksti.lower():
                varoitukset.append(f'{f.otsikko}: "{sana}", käytä "{parempi}"')
    if englanti:
        oma = {f.otsikko: f for f in fraasit}
        lisaosat = collections.defaultdict(lambda: [0, 0])
        for otsikko, e in englanti.items():
            if not e.teksti.strip():
                continue
            s = oma.get(otsikko)
            lisaosat[e.lisaosa][1] += 1
            if s is None:
                continue
            lisaosat[e.lisaosa][0] += 1
            if otsikko not in poikkeukset:
                virheet += [f'{otsikko}: {ero}' for ero in merkkierot(e.teksti, s.teksti)]
            if s.versio_id < e.versio_id:
                varoitukset.append(f'{otsikko}: englanti muuttunut versiossa {e.versio}')
            if s.teksti != s.teksti.strip() and e.teksti == e.teksti.strip():
                virheet.append(f'{otsikko}: ylimääräinen välilyönti alussa tai lopussa')
        for lisaosa, (on, kaikki) in sorted(lisaosat.items()):
            tiedot.append(f'{lisaosa}: {on}/{kaikki} ({100 * on / kaikki:.1f} %)')
    return virheet, varoitukset, tiedot


def suomennoserot(englanti, fraasit, lisaosat=('XF', 'XFES')):
    """Palauttaa {englanti: {suomennos: esimerkkifraasi}}, kun samalle tekstille on monta suomennosta."""
    tulos = collections.defaultdict(dict)
    for f in fraasit:
        e = englanti.get(f.otsikko)
        if e and e.lisaosa in lisaosat:
            tulos[e.teksti.strip().lower()].setdefault(f.teksti.strip().lower(), f.otsikko)
    return {e: s for e, s in sorted(tulos.items()) if len(s) > 1}


def puuttuvat(polku, englanti, lisaosa=None):
    """Palauttaa CSV-rivit fraaseista, jotka puuttuvat tai joiden englanti on muuttunut."""
    oma = {f.otsikko: f for f in lue(polku)[1]}
    for otsikko, e in sorted(englanti.items()):
        if lisaosa and e.lisaosa != lisaosa:
            continue
        s = oma.get(otsikko)
        syy = ('puuttuu' if s is None else 'muuttunut' if s.versio_id < e.versio_id
               else 'englantia' if englantia(s.teksti) else None)
        if syy and e.teksti.strip():
            yield [otsikko, e.lisaosa, syy, e.teksti, s.teksti if s else '']


def tuo(polku, rivit, englanti):
    """Vie suomennokset pakettiin. Palauttaa (muutetut, hylätyt)."""
    maaritteet, fraasit = lue(polku)
    oma = {f.otsikko: f for f in fraasit}
    muutetut, hylatyt = [], []
    for otsikko, teksti in rivit:
        e = englanti.get(otsikko)
        if not teksti:
            continue
        if e is None:
            hylatyt.append(f'{otsikko}: ei englanninkielisessä lähteessä')
            continue
        erot = merkkierot(e.teksti, teksti)
        if erot:
            hylatyt.append(f'{otsikko}: {", ".join(erot)}')
            continue
        uusi = Fraasi(otsikko, e.lisaosa, e.versio_id, e.versio, teksti)
        if oma.get(otsikko) != uusi:
            oma[otsikko] = uusi
            muutetut.append(otsikko)
    if muutetut:
        kirjoita(polku, maaritteet, sorted(oma.values(), key=lambda f: f.otsikko.upper()))
    return muutetut, hylatyt


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--paketti', default=PAKETTI, help='kielipaketin XML-tiedosto')
    ali = p.add_subparsers(dest='komento', required=True)
    a = ali.add_parser('tarkista')
    a.add_argument('--englanti', help='XenForo-asennuksen kansio tai phrases.xml')
    a.add_argument('--varoitukset', action='store_true', help='näytä kaikki varoitukset')
    a = ali.add_parser('puuttuvat')
    a.add_argument('--englanti', required=True)
    a.add_argument('--lisaosa', help='vain tämä addon_id, esimerkiksi XF')
    a.add_argument('csv')
    a = ali.add_parser('tuo')
    a.add_argument('--englanti', required=True)
    a.add_argument('csv', help='sarakkeet: title, addon_id, syy, englanti, suomi')
    a = ali.add_parser('vertaa')
    a.add_argument('vanha')
    a.add_argument('uusi')
    a = ali.add_parser('erot')
    a.add_argument('--englanti', required=True)
    o = p.parse_args(argv)

    if o.komento == 'tarkista':
        poikkeukset = lue_poikkeukset(Path(__file__).with_name('poikkeukset.txt'))
        virheet, varoitukset, tiedot = tarkista(
            o.paketti, lue_englanti(o.englanti) if o.englanti else None, poikkeukset)
        print('\n'.join(tiedot))
        for v in varoitukset if o.varoitukset else []:
            print('VAROITUS', v)
        for v in virheet:
            print('VIRHE', v)
        print(f'{len(virheet)} virhettä, {len(varoitukset)} varoitusta')
        return 1 if virheet else 0
    if o.komento == 'puuttuvat':
        rivit = list(puuttuvat(o.paketti, lue_englanti(o.englanti), o.lisaosa))
        with open(o.csv, 'w', encoding='utf-8', newline='') as f:
            csv.writer(f).writerows([['title', 'addon_id', 'syy', 'englanti', 'suomi'], *rivit])
        print(f'{len(rivit)} fraasia: {o.csv}')
        return 0
    if o.komento == 'tuo':
        with open(o.csv, encoding='utf-8', newline='') as f:
            rivit = [(r['title'], r['suomi']) for r in csv.DictReader(f)]
        muutetut, hylatyt = tuo(o.paketti, rivit, lue_englanti(o.englanti))
        for h in hylatyt:
            print('HYLÄTTY', h)
        print(f'{len(muutetut)} muutettu, {len(hylatyt)} hylätty')
        return 1 if hylatyt else 0
    if o.komento == 'erot':
        erot = suomennoserot(lue_englanti(o.englanti), lue(o.paketti)[1])
        for e, suomennokset in erot.items():
            print(f'{e[:60]!r}:', ' / '.join(f'{s[:45]} ({t})' for s, t in suomennokset.items()))
        print(f'{len(erot)} tekstiä, joilla on monta suomennosta')
        return 0
    vanha, uusi = lue_englanti(o.vanha), lue_englanti(o.uusi)
    for nimi, joukko in (('UUSI', uusi.keys() - vanha.keys()), ('POISTETTU', vanha.keys() - uusi.keys()),
                         ('MUUTETTU', {k for k in uusi.keys() & vanha.keys() if uusi[k].teksti != vanha[k].teksti})):
        for k in sorted(joukko):
            print(nimi, k)
        print(f'{nimi}: {len(joukko)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
