<?php
/**
 * Tuo kielipaketin testifoorumille XenForon omalla tuonnilla, tarkistaa tuloksen ja poistaa testikielen.
 *
 *   php tools/testituonti.php /polku/xenforo ["/polku/language-Finnish-(FI).xml"]
 *
 * Tarkistaa, että jokainen fraasi tallentuu samanlaisena ja että XenForo löytää sen näytettäväksi.
 * Toimii vain foorumilla, jonka osoite on paikallinen. Poistaa vain itse luomansa kielen.
 */
if (PHP_SAPI !== 'cli' || $argc < 2) {
    exit("Käyttö: php testituonti.php /polku/xenforo [paketti.xml]\n");
}
$paketti = realpath($argv[2] ?? dirname(__DIR__) . '/language-Finnish-(FI).xml');
$juuri = realpath($argv[1]);
if (!$paketti || !$juuri || !is_file("$juuri/src/XF.php")) {
    fwrite(STDERR, "XenForoa tai kielipakettia ei löytynyt.\n");
    exit(2);
}
chdir($juuri);
require 'src/XF.php';
XF::start($juuri);
$app = XF::setupApp('XF\Cli\App');
$db = $app->db();

$isanta = (string) parse_url($app->options()->boardUrl, PHP_URL_HOST);
if (!preg_match('/^(localhost|127\.0\.0\.1|.+\.(localhost|test))$/', $isanta)) {
    fwrite(STDERR, "Foorumin osoite $isanta ei ole paikallinen. Testiä ei ajettu.\n");
    exit(2);
}

$kielet = fn() => $db->fetchPairs('SELECT language_id, COUNT(*) FROM xf_phrase GROUP BY language_id');
$alussa = $kielet();
$virheet = 0;
$virhe = function (string $teksti) use (&$virheet) {
    if ($virheet++ < 10) {
        echo "VIRHE $teksti\n";
    }
};
$kieli = null;
try {
    $xml = XF\Util\Xml::openFile($paketti);
    $tuonti = $app->service('XF:Language\Import');
    if (!$tuonti->isValidXml($xml, $viesti)) {
        throw new RuntimeException("XenForo ei hyväksy tiedostoa: $viesti");
    }
    $kieli = $tuonti->importFromXml($xml);
    $id = $kieli->language_id;
    $rivit = $db->fetchPairs('SELECT title, phrase_text FROM xf_phrase WHERE language_id = ?', $id);
    foreach ($xml->phrase as $fraasi) {
        $otsikko = (string) $fraasi['title'];
        if (($rivit[$otsikko] ?? null) !== (string) $fraasi) {
            $virhe("$otsikko: tallentui erilaisena");
        }
    }
    echo count($rivit), ' / ', count($xml->phrase), " fraasia tuotu\n";

    // XenForo kokoaa fraasit taustatyönä. Sama tulos ilman kaikkien kielten uudelleenrakennusta:
    $db->query('INSERT INTO xf_phrase_compiled (language_id, title, phrase_text)
        SELECT language_id, title, phrase_text FROM xf_phrase WHERE language_id = ?
        ON DUPLICATE KEY UPDATE phrase_text = VALUES(phrase_text)', $id);
    // Ilman tätä XenForo ei vielä tunne uutta kieltä ja näyttää oletuskielen.
    $app->container()['language.cache'] = $app->repository('XF:Language')->rebuildLanguageCache();
    $nayta = $app->language($id);
    if ($nayta->getId() !== $id) {
        throw new RuntimeException('XenForo ei ottanut testikieltä käyttöön');
    }
    $naytetty = 0;
    foreach ($rivit as $otsikko => $teksti) {
        if (str_contains($teksti, '{')) {
            continue;
        }
        $naytetty++;
        if ((string) $nayta->phrase($otsikko)->render('raw') !== $teksti) {
            $virhe("$otsikko: näkyy erilaisena");
        }
    }
    echo "$naytetty fraasia näytetty\n";
    echo 'Esimerkit: ', $nayta->phrase('x_bytes', ['size' => 5])->render('raw'), ' | ',
        $nayta->date(strtotime('2027-01-01 12:00'), 'absolute'), ' | ', $nayta->dateTime(time() - 90000), "\n";
} catch (Throwable $e) {
    $virhe($e->getMessage());
} finally {
    if ($kieli && $kieli->exists()) {
        $id = $kieli->language_id;
        $kieli->delete();
        $db->delete('xf_phrase_compiled', 'language_id = ?', $id);
        $app->repository('XF:Language')->rebuildLanguageCache();
    }
}
if ($kielet() != $alussa) {
    $virhe('testifoorumin kielet eivät palautuneet ennalleen');
}
echo "$virheet virhettä\n";
exit($virheet ? 1 : 0);
