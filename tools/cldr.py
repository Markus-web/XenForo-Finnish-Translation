#!/usr/bin/env python3
"""Hakee emojien ja lippujen suomenkieliset nimet Unicoden CLDR-aineistosta.

Kirjoittaa CSV-tiedoston, jonka voi viedä pakettiin komennolla kielipaketti.py tuo.
Mukana ovat vain emojit, joiden nimi puuttuu paketista tai joiden englanti on muuttunut.

  python3 tools/cldr.py --englanti /polku/xenforo emojit.csv
  python3 tools/kielipaketti.py tuo --englanti /polku/xenforo emojit.csv
"""
import argparse
import csv
import html
import json
import re
import urllib.request

from kielipaketti import PAKETTI, lue_englanti, puuttuvat

LAHDE = 'https://raw.githubusercontent.com/unicode-org/cldr-json/main/cldr-json/'


def hae(polku):
    with urllib.request.urlopen(LAHDE + polku, timeout=60) as vastaus:
        return json.load(vastaus)


def emojien_nimet(kieli):
    """Emoji ja sen nimi annetulla kielellä."""
    nimet = {}
    for polku, avain in ((f'cldr-annotations-full/annotations/{kieli}/annotations.json', 'annotations'),
                         (f'cldr-annotations-derived-full/annotationsDerived/{kieli}/annotations.json',
                          'annotationsDerived')):
        nimet.update({e: t['tts'][0] for e, t in hae(polku)[avain]['annotations'].items() if 'tts' in t})
    return nimet


def maiden_nimet(kieli):
    return hae(f'cldr-localenames-full/main/{kieli}/territories.json')['main'][kieli][
        'localeDisplayNames']['territories']


def pelkista(nimi):
    """XenForon ja CLDR:n englanninkieliset nimet samaan muotoon."""
    return re.sub(r'[“”"]', '', html.unescape(nimi).lower().replace('’', "'")).strip()


def suomenna(fraasit, englanti, suomi, maat):
    """Palauttaa suomennokset fraaseille, sanakirja {otsikko: englanti}."""
    emojit = {}
    for emoji, nimi in englanti.items():
        emojit.setdefault(pelkista(nimi), emoji)
    tulos = {}
    for otsikko, teksti in fraasit.items():
        lippu = re.fullmatch(r'emoji\.flag_([a-z]{2})', otsikko)
        if lippu and lippu[1].upper() in maat:
            nimi = 'lippu: ' + maat[lippu[1].upper()]
        else:
            nimi = suomi.get(emojit.get(pelkista(teksti)))
        if nimi:
            # Kaksi kaksoispistettä samassa nimessä on vaikealukuinen.
            nimi = re.sub(r'^(mies|nainen): ([^:]+): ', r'\1: \2, ', nimi)
            tulos[otsikko] = nimi[0].upper() + nimi[1:]
    return tulos


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--englanti', required=True, help='XenForo-asennuksen kansio tai phrases.xml')
    p.add_argument('csv')
    o = p.parse_args()
    rivit = [r for r in puuttuvat(PAKETTI, lue_englanti(o.englanti)) if r[0].startswith('emoji.')]
    tulos = suomenna({r[0]: r[3] for r in rivit}, emojien_nimet('en'), emojien_nimet('fi'),
                     maiden_nimet('fi')) if rivit else {}
    with open(o.csv, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f).writerows([['title', 'addon_id', 'syy', 'englanti', 'suomi'],
                                 *([*r[:4], tulos.get(r[0], r[4])] for r in rivit)])
    print(f'{len(rivit)} emojia puuttuu tai on muuttunut, {len(tulos)} nimeä löytyi: {o.csv}')


if __name__ == '__main__':
    main()
