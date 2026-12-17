<?php
// Cookie-free visit counter (same design as AltMountain and the shelter sites). Stores the page, referring site, device type,
// browser family and a daily anonymous visitor code. No IP address or cookie is stored; the code is a one-way hash that changes daily.
// e=0: page loaded (total, includes programs). e=1: the visitor scrolled, clicked, touched or typed -> separate "people" log.
// o: an outbound link was clicked -> clicks log (k = affiliate key, when the link is an affiliate link), so sent leads can be
// compared with what each affiliate network reports.
require __DIR__ . '/_lib.php';
header('Cache-Control: no-store'); header('X-Robots-Tag: noindex');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(204); exit; }
$ua = $_SERVER['HTTP_USER_AGENT'] ?? '';
if ($ua === '' || preg_match('/bot|crawl|spider|slurp|preview|headless|lighthouse|monitor|curl|wget|python|scrapy|facebookexternalhit|bingpreview/i', $ua)) { http_response_code(204); exit; }
$in = json_decode(substr((string)file_get_contents('php://input'), 0, 2000), true);
if (!is_array($in)) { http_response_code(204); exit; }
$site = db_site();
$path = substr(preg_replace('/[^\w\/.\-%~]/', '', parse_url((string)($in['p'] ?? '/'), PHP_URL_PATH) ?: '/'), 0, 200);
$ref = preg_replace('/^www\./', '', strtolower((string)parse_url((string)($in['r'] ?? ''), PHP_URL_HOST)));
if ($ref === strtolower(preg_replace('/^www\./', '', (string)($_SERVER['HTTP_HOST'] ?? '')))) $ref = '';
$ref = substr(preg_replace('/[^a-z0-9.\-]/', '', $ref), 0, 80);
$dev = ((int)($in['w'] ?? 0)) > 0 && ((int)$in['w']) < 760 ? 'm' : 'd';
$tz = new DateTimeZone('America/Denver');
$day = (new DateTime('now', $tz))->format('Y-m-d');
$t = (new DateTime('now', $tz))->format('H:i:s');
$vid = substr(hash('sha256', $day . '|' . db_secret() . '|' . ($_SERVER['REMOTE_ADDR'] ?? '') . '|' . $ua), 0, 12);
$os = preg_match('/Windows/', $ua) ? 'Windows' : (preg_match('/iPhone|iPad/', $ua) ? 'iOS' : (preg_match('/Android/', $ua) ? 'Android' : (preg_match('/Macintosh/', $ua) ? 'Mac' : (preg_match('/CrOS/', $ua) ? 'ChromeOS' : (preg_match('/Linux|X11/', $ua) ? 'Linux' : 'other')))));
$br = preg_match('/Edg\//', $ua) ? 'Edge' : (preg_match('/Firefox\//', $ua) ? 'Firefox' : (preg_match('/Chrome\//', $ua) ? 'Chrome' : (preg_match('/Safari\//', $ua) ? 'Safari' : 'other')));
if (!empty($in['f'])) {   // an income form was submitted (f = the form's partner key). Only the fact of the submit is logged, never what was typed.
    $k = substr(preg_replace('/[^a-z0-9_\-]/', '', strtolower((string)$in['f'])), 0, 40);
    $dir = db_private() . "/leads/$site";
    if (!is_dir($dir)) @mkdir($dir, 0700, true);
    file_put_contents("$dir/$day.log", "$t\t$vid\t$path\t$k\n", FILE_APPEND | LOCK_EX);
    http_response_code(204); exit;
}
if (!empty($in['o'])) {
    $host = substr(preg_replace('/[^a-z0-9.\-]/', '', strtolower((string)parse_url((string)$in['o'], PHP_URL_HOST))), 0, 80);
    $k = substr(preg_replace('/[^a-z0-9_\-]/', '', strtolower((string)($in['k'] ?? ''))), 0, 40);
    $dir = db_private() . "/clicks/$site";
    if (!is_dir($dir)) @mkdir($dir, 0700, true);
    file_put_contents("$dir/$day.log", "$t\t$vid\t$path\t$host\t$k\n", FILE_APPEND | LOCK_EX);
    http_response_code(204); exit;
}
$sub = empty($in['e']) ? 'hits' : 'hits_people';
$dir = db_private() . "/$sub/$site";
if (!is_dir($dir)) @mkdir($dir, 0700, true);
file_put_contents("$dir/$day.log", "$t\t$vid\t$path\t$ref\t$dev\t$br $os\n", FILE_APPEND | LOCK_EX);
http_response_code(204);
