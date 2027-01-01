#!/usr/bin/env python3
"""Etsii kielipaketista sanoja, joita suomen oikoluku ei tunne.

Vaatii Voikon ja sen suomen sanaston (Arch: libvoikko, voikko-fi; Debian: python3-libvoikko, voikko-fi).
Tulos on lista ihmisen luettavaksi: mukana on myös oikeita lainasanoja ja nimiä.

  python3 tools/oikoluku.py
"""
import collections
import re

from kielipaketti import PAKETTI, lue

# Koodi, tagit, paikkamerkit, osoitteet, entiteetit, BB-koodi ja tiedostopolut eivät ole suomea.
OHITA = re.compile(r'<code>.*?</code>|<[^>]+>|\{[^}]*\}|https?://\S+|&#?\w+;|\[[^\]]*\]'
                   r'|\S*[/_\\@]\S*|\S+\.\S+', re.S)
SANA = re.compile(r'[^\W\d_][\w\-]*[^\W\d_]')


def sanat(teksti):
    """Tekstin pienellä alkavat sanat. Isolla alkavat ovat usein nimiä."""
    return [s for s in SANA.findall(OHITA.sub(' ', teksti)) if s[0].islower()]


def main():
    try:
        import libvoikko
    except ImportError:
        raise SystemExit('Python-kirjasto libvoikko puuttuu.')
    voikko = libvoikko.Voikko('fi')
    tuntemattomat = collections.defaultdict(list)
    for f in lue(PAKETTI)[1]:
        for s in sanat(f.teksti):
            if not voikko.spell(s):
                tuntemattomat[s].append(f.otsikko)
    for s, otsikot in sorted(tuntemattomat.items()):
        print(f'{s} ({len(otsikot)}): {otsikot[0]} | {", ".join(voikko.suggest(s)[:2])}')
    print(f'{len(tuntemattomat)} tuntematonta sanaa')


if __name__ == '__main__':
    main()
