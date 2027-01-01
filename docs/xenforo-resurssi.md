# XenForon resurssisivun tekstit

Sivu: https://xenforo.com/community/resources/xenforo-finnish-translation.6049/

Päivitä tekstit jokaisen julkaisun yhteydessä. Sivusto on englanninkielinen.

## Perustiedot

- **Title:** XenForo Finnish Translation
- **Tag line:** Finnish (fi-FI) language pack for XenForo 2.3, Enhanced Search and 32 add-ons
- **Version:** 2.3.14-1
- **External download URL:** https://github.com/Markus-web/XenForo-Finnish-Translation/releases/latest
- **Compatible XF 2.x versions:** 2.3
- **License:** MIT License
- **Visible branding:** Yes, but removable without payment
- **Additional information URL:** https://github.com/Markus-web/XenForo-Finnish-Translation
- **Alternative support URL:** https://github.com/Markus-web/XenForo-Finnish-Translation/issues

Kuvaus, FAQ ja perustiedot päivitettiin 1.1.2027. Versionumero vaihtuu vain lomakkeella **Post an update**.

Vaihda editori BB-kooditilaan (`[ ]`) ennen liittämistä. Vaihda FAQ-kentän editori takaisin tavalliseen tilaan ennen tallennusta: BB-kooditilassa FAQ:n muutos ei tallentunut. Tarkista sivu tallennuksen jälkeen.

## Kuvaus (Overview)

```bbcode
[B]Finnish language pack for XenForo 2.3.[/B] It covers the public forum, emails and the admin control panel.

[HEADING=2]What is included[/HEADING]
[LIST]
[*]XenForo 2.3.14 core: every phrase in Finnish
[*]XenForo Enhanced Search 2.3.14: every phrase in Finnish
[*]32 add-ons, listed below
[*]About 16,100 phrases in total
[/LIST]
Media Gallery and Resource Manager are not included yet. If you have a license and can help, please get in touch.

[HEADING=2]Installation[/HEADING]
[LIST=1]
[*]Download [ICODE]language-Finnish-FI.xml[/ICODE] from the [URL='https://github.com/Markus-web/XenForo-Finnish-Translation/releases/latest']latest release[/URL].
[*]Go to [B]Appearance > Languages > Import[/B] and import it as a new language with no parent.
[*]Add a child language under Finnish (FI) for your own changes, and make that child your default language.
[/LIST]
The child language keeps your changes safe when you update the pack.

[HEADING=2]Updating[/HEADING]
[B]Important:[/B] "Overwrite language" first deletes every phrase in the language you overwrite, including your own edits. Export your current language before you update, and keep your own changes in a child language.

[HEADING=2]Included add-ons[/HEADING]
[LIST]
[*][B]AndyB:[/B] Auto close, Auto close by prefix, Calendar, Direct message search plus, Email log, Forum statistics plus, History, Inactive members, Link manager, Members recently online, Most posts, Trader, Weekly newsletter
[*][B]Xon:[/B] Alert Improvements, Attachment Improvements, Email Queuing Enhancements, Search Improvements, Standard Library, User Mentions Improvements, Word Count Search
[*][B]Siropu:[/B] Ads Manager Lite, Chat
[*][B]ThemeHouse:[/B] UI.X, Holidays
[*][B]Others:[/B] App for Cloudflare (DigitalPoint), Known Bots (Hampel), Media Sites (s9e), Moderator Panel (Andrew), Add-on Update Notifier (MaZ), Change Content Owner or Date (TickTackk), Direct Message Button (BassMan), What's New Tweak (MrJinx)
[/LIST]
The checked version of each add-on is in the [URL='https://github.com/Markus-web/XenForo-Finnish-Translation#mukana-olevat-lisäosat']full list on GitHub[/URL].

[HEADING=2]License and footer credit[/HEADING]
The pack is free and MIT licensed. It adds a small credit link to the footer. To remove it, empty the phrase [ICODE]extra_copyright[/ICODE] in your child language.

[HEADING=2]Support[/HEADING]
Report a wrong or missing translation on [URL='https://github.com/Markus-web/XenForo-Finnish-Translation/issues/new/choose']GitHub[/URL] or in the discussion thread, in Finnish or English.

[HEADING=2]Suomeksi[/HEADING]
Suomenkielinen kielipaketti XenForo 2.3:lle: julkinen sivusto, sähköpostit ja hallintapaneeli. Ohjeet, sanasto ja virheilmoitukset löytyvät [URL='https://github.com/Markus-web/XenForo-Finnish-Translation']GitHubista[/URL].
```

## FAQ

```bbcode
[B]I get "Please upload a valid language XML file".[/B]
The file is about 2.9 MB. Set [ICODE]upload_max_filesize[/ICODE] and [ICODE]post_max_size[/ICODE] in PHP to at least 5M, restart PHP and try again.

[B]Some text is still in English.[/B]
Check that the user's language is Finnish and that the template rebuild has finished. The add-on may also be missing from the pack. You can request it on [URL='https://github.com/Markus-web/XenForo-Finnish-Translation/issues/new/choose']GitHub[/URL].

[B]My own changes disappeared after an update.[/B]
"Overwrite language" deletes every phrase in that language first. Import the copy you exported as a new language, and move your changes to a child language under Finnish (FI).

[B]Can I use the pack with an older XenForo 2.3 version?[/B]
Yes. The import shows a version warning, and you can continue. Extra phrases do no harm.

[B]Dates look too long.[/B]
Overwriting does not change the date format. In the language options, set the date format and the short date format to [ICODE]j.n.Y[/ICODE].

[B]How do I remove the footer credit?[/B]
Empty the phrase [ICODE]extra_copyright[/ICODE] in your child language.

[HEADING=2]Suomeksi[/HEADING]
Jos tuonti antaa virheen "Please upload a valid language XML file", nosta PHP:n [ICODE]upload_max_filesize[/ICODE] ja [ICODE]post_max_size[/ICODE] vähintään arvoon 5M ja käynnistä PHP uudelleen. Muut ohjeet ovat suomeksi [URL='https://github.com/Markus-web/XenForo-Finnish-Translation#vianmääritys']GitHubissa[/URL].
```

## Päivitysviesti (Post an update)

**Title:** 2.3.14: the whole translation reviewed

```bbcode
This release supports XenForo 2.3.14. The whole pack was read through, and about 10,400 phrases changed.

[B]Please check your terms page.[/B] The old Finnish default terms ([ICODE]terms_rules_text[/ICODE]) gave the site an exclusive license to members' content. The English original says non-exclusive. This is now fixed.

[B]Changes[/B]
[LIST]
[*]All core and Enhanced Search phrases are in Finnish, including 308 that were missing and about 290 that were still in English
[*]Consistent terms across the forum and the admin control panel
[*]Emoji, language and currency names now come from Unicode CLDR
[*]Correct short date format
[*]Removed XenForo 1 add-on phrases, and site-specific prefixes, navigation items and widget titles that could overwrite your own
[/LIST]

[B]Before you update:[/B] "Overwrite language" first deletes every phrase in that language, including your own edits. Export your language first. Overwriting does not change the date format, so set it in the language options.

[URL='https://github.com/Markus-web/XenForo-Finnish-Translation/releases/tag/v2.3.14-1']Download and full changelog[/URL]
```
