#!/usr/bin/env python3
"""Tulostaa uusimman vakaan XenForo-version, jos kielipaketti on sitä vanhempi.

Lukee XenForon julkisen tiedotesyötteen. Syötteestä käytetään vain versionumeroa.
"""
import re
import sys
import urllib.request
from xml.etree import ElementTree

from kielipaketti import PAKETTI, lue

SYOTE = 'https://xenforo.com/community/forums/announcements/index.rss'
OTSIKKO = re.compile(r'^XenForo (\d+)\.(\d+)\.(\d+)\b(?!\s*(?:alpha|beta|rc|release candidate)).*\breleased\b', re.I)


def versiot(rss):
    """Syötteessä julkaistuiksi ilmoitetut vakaat versiot."""
    otsikot = (o.text or '' for o in ElementTree.fromstring(rss).iter('title'))
    return [tuple(map(int, m.groups())) for m in map(OTSIKKO.match, otsikot) if m]


def paketin_versio(versio_id):
    """Versiotunnus on muotoa abbccde: 2031470 on 2.3.14."""
    n = int(versio_id)
    return n // 1000000, n // 10000 % 100, n // 100 % 100


def main():
    pyynto = urllib.request.Request(SYOTE, headers={'User-Agent': 'kielipaketti-versiotarkistus/1.0'})
    with urllib.request.urlopen(pyynto, timeout=30) as vastaus:
        loydetyt = versiot(vastaus.read())
    if not loydetyt:
        sys.exit('Syötteestä ei löytynyt yhtään versiota. Onko otsikoiden muoto muuttunut?')
    if max(loydetyt) > paketin_versio(lue(PAKETTI)[0]['base_version_id']):
        print('.'.join(map(str, max(loydetyt))))


if __name__ == '__main__':
    main()
