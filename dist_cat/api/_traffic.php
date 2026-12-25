<?php
// Traffic summary (counts only, no visitor details) for all database sites that share this hosting account.
function db_source_name(string $ref): string {
    if ($ref === '') return 'direct';
    foreach (['google' => 'google', 'bing' => 'bing', 'duckduckgo' => 'duckduckgo', 'yahoo' => 'yahoo', 'facebook' => 'facebook', 'instagram' => 'instagram',
              'chatgpt' => 'ai assistants', 'openai' => 'ai assistants', 'perplexity' => 'ai assistants', 'claude' => 'ai assistants', 'brave' => 'brave', 'ecosia' => 'ecosia'] as $needle => $name)
        if (preg_match('/(^|\.)' . $needle . '\./', $ref)) return $name;
    return 'other sites';
}
function db_traffic_summary(): array {
    @set_time_limit(120);
    $SE = '/(^|\.)(google|bing|duckduckgo|yahoo|ecosia|brave|startpage|yandex|baidu|kagi|perplexity|chatgpt|openai)\./';
    $out = ['generated' => gmdate('c'), 'timezone' => 'America/Denver', 'sites' => []];
    $d7 = (new DateTime('now', new DateTimeZone('America/Denver')))->modify('-6 days')->format('Y-m-d');
    foreach (['move' => 'movingcompanylookup.com', 'pet' => 'petinsurancedatabase.com', 'cat' => 'petinsuranceforcats.com', 'vet' => 'lowcostvetnearme.com'] as $key => $host) {
        $days = []; $pages = []; $refs = []; $src = []; $others = []; $mix = []; $refpages = [];
        foreach (['hits', 'hits_people'] as $sub) {
            foreach (glob(db_private() . "/$sub/$key/*.log") ?: [] as $f) {
                $d = basename($f, '.log'); if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $d)) continue;
                $seen = [];
                foreach (file($f, FILE_IGNORE_NEW_LINES) ?: [] as $line) {
                    $x = explode("\t", $line); if (count($x) < 5) continue;
                    if ($sub === 'hits_people' && $d >= $d7) {   // counts only: which browsers and hours, to spot programs that pass as people
                        $bk = ($x[5] ?? 'other') . ' ' . ($x[4] === 'm' ? 'phone' : 'desktop'); $mix[$d]['browsers'][$bk] = ($mix[$d]['browsers'][$bk] ?? 0) + 1;
                        $hk = substr($x[0], 0, 2); $mix[$d]['hours'][$hk] = ($mix[$d]['hours'][$hk] ?? 0) + 1;
                    }
                    // A desktop Chrome on Linux that "scrolls" is, on these sites, almost always a program (seen Dec 15-17, 2026: 171 of 173 such visits,
                    // at all hours, one page each). Counted separately, not as people. Chromebooks are logged as ChromeOS from Dec 17, 2026 and still count as people.
                    if ($sub === 'hits_people' && ($x[5] ?? '') === 'Chrome Linux' && $x[4] === 'd') { $days[$d]['lx'] = ($days[$d]['lx'] ?? 0) + 1; continue; }
                    $p = $sub === 'hits' ? '' : 'p';
                    $days[$d][$p . 'v'] = ($days[$d][$p . 'v'] ?? 0) + 1; $days[$d][$p . 'u'][$x[1]] = 1;
                    if ($x[3] !== '' && preg_match($SE, $x[3])) $days[$d][$p . 's'] = ($days[$d][$p . 's'] ?? 0) + 1;
                    if ($sub === 'hits' && $d >= $d7) { $pages[$x[2]] = ($pages[$x[2]] ?? 0) + 1; if ($x[3] !== '') $refs[$x[3]] = ($refs[$x[3]] ?? 0) + 1; }
                    // counts only: which page each outside (non-search) referral landed on, with the hour, to work out why a site sends visitors
                    if ($sub === 'hits_people' && $d >= $d7 && $x[3] !== '' && !preg_match($SE, $x[3])) { $rk = $x[3] . ' -> ' . $x[2] . ' @ ' . $d . ' ' . substr($x[0], 0, 2) . 'h ' . ($x[5] ?? ''); $refpages[$rk] = ($refpages[$rk] ?? 0) + 1; }
                    if ($sub === 'hits_people' && !isset($seen[$x[1]])) {
                        $seen[$x[1]] = 1; $s = db_source_name($x[3]); $src[$d][$s] = ($src[$d][$s] ?? 0) + 1;
                        if ($s === 'other sites') $others[$x[3]] = ($others[$x[3]] ?? 0) + 1;
                    }
                }
            }
        }
        // outbound clicks (k = affiliate key when the link is a paid link)
        $clicks = []; $chosts = []; $ckeys = []; $cpages = []; $lkeys = []; $lpages = [];
        foreach (glob(db_private() . "/clicks/$key/*.log") ?: [] as $f) {
            $d = basename($f, '.log'); if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $d)) continue;
            foreach (file($f, FILE_IGNORE_NEW_LINES) ?: [] as $line) {
                $x = explode("\t", $line); if (count($x) < 4) continue;
                $clicks[$d]['all'] = ($clicks[$d]['all'] ?? 0) + 1; $chosts[$x[3]] = ($chosts[$x[3]] ?? 0) + 1;
                if (($x[4] ?? '') !== '') { $clicks[$d]['paid'] = ($clicks[$d]['paid'] ?? 0) + 1; $ckeys[$x[4]] = ($ckeys[$x[4]] ?? 0) + 1; $cpages[$x[2]] = ($cpages[$x[2]] ?? 0) + 1; }
            }
        }
        // income-form submissions (counts only)
        foreach (glob(db_private() . "/leads/$key/*.log") ?: [] as $f) {
            $d = basename($f, '.log'); if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $d)) continue;
            foreach (file($f, FILE_IGNORE_NEW_LINES) ?: [] as $line) {
                $x = explode("\t", $line); if (count($x) < 4) continue;
                $clicks[$d]['forms'] = ($clicks[$d]['forms'] ?? 0) + 1; $lkeys[$x[3]] = ($lkeys[$x[3]] ?? 0) + 1; $lpages[$x[2]] = ($lpages[$x[2]] ?? 0) + 1;
            }
        }
        foreach ($clicks as $d => $_) if (!isset($days[$d])) $days[$d] = [];
        ksort($days); ksort($src); ksort($clicks); $daily = []; $tv = $tu = $tpv = $tpu = 0;
        foreach ($days as $d => $x) {
            $u = count($x['u'] ?? []); $pu = count($x['pu'] ?? []);
            $tv += $x['v'] ?? 0; $tu += $u; $tpv += $x['pv'] ?? 0; $tpu += $pu;
            $daily[] = ['date' => $d, 'views' => $x['v'] ?? 0, 'visitors' => $u, 'search_visits' => $x['s'] ?? 0,
                'people_views' => $x['pv'] ?? 0, 'people_visitors' => $pu, 'people_search_visits' => $x['ps'] ?? 0, 'people_linux_programs' => $x['lx'] ?? 0,
                'clicks_out' => $clicks[$d]['all'] ?? 0, 'clicks_paid' => $clicks[$d]['paid'] ?? 0, 'forms' => $clicks[$d]['forms'] ?? 0];
        }
        arsort($pages); arsort($refs); arsort($others); arsort($chosts); arsort($ckeys); arsort($cpages); arsort($lkeys); arsort($lpages); $tot = [];
        foreach ($src as $x) foreach ($x as $k => $v) $tot[$k] = ($tot[$k] ?? 0) + $v;
        arsort($tot);
        $out['sites'][$host] = ['daily' => $daily, 'top_pages_7d' => array_slice($pages, 0, 25, true), 'top_referrers_7d' => array_slice($refs, 0, 25, true),
            'people_mix_7d' => $mix, 'people_referral_pages_7d' => array_slice($refpages, 0, 40, true),
            'people_sources' => ['since_launch' => $tot, 'daily' => $src, 'other_sites' => array_slice($others, 0, 20, true)],
            'clicks' => ['by_day' => $clicks, 'top_hosts' => array_slice($chosts, 0, 15, true), 'paid_by_partner' => $ckeys, 'paid_by_page' => array_slice($cpages, 0, 15, true), 'forms_by_partner' => $lkeys, 'forms_by_page' => array_slice($lpages, 0, 15, true)]];
    }
    return $out;
}
