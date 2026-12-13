<?php
// Shared helpers for the Pet Insurance Database / Moving Company Lookup counters. Private data lives outside every web root.
function db_private(): string {
    $p = dirname(__DIR__, 3) . '/dbsites_private';
    if (!is_dir($p)) @mkdir($p, 0700, true);
    return $p;
}
function db_secret(): string {
    $f = db_private() . '/counter_secret.txt';
    if (!is_file($f)) @file_put_contents($f, bin2hex(random_bytes(24)), LOCK_EX);
    return (string)@file_get_contents($f);
}
function db_site(): string {
    $h = strtolower(preg_replace('/^www\./', '', (string)($_SERVER['HTTP_HOST'] ?? '')));
    return $h === 'movingcompanylookup.com' ? 'move' : ($h === 'petinsuranceforcats.com' ? 'cat' : ($h === 'lowcostvetnearme.com' ? 'vet' : 'pet'));
}
