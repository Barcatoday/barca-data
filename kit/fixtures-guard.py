#!/usr/bin/env python3
"""Guard: keep content.json "fixtures" to genuinely upcoming matches.

Rule (standing, runs on every refresh and inside publish.sh):
  * a fixture whose kickoff (Mecca time from `mecca`/`cairo`, Arabic date) is more
    than 3 hours in the past is stale and is dropped from `fixtures`;
  * a fixture that already has a matching entry in `results` (same teams, same
    competition or same date) is dropped from `fixtures` even if the date text is
    ambiguous;
  * nothing is ever invented: no result is created here, the fixture is only
    removed from the upcoming set;
  * if no fixture is left, the site shows "لم يُعلن موعد المباراة القادمة بعد"
    instead of a finished match (app.js: fxNext()/fxNoNext()).

Usage: python3 kit/fixtures-guard.py [siteDir]
"""
import json
import re
import sys
import time
import datetime as dt

MN = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو',
      'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
GRACE_SECONDS = 3 * 3600


def kickoff_ms(fx):
    """Kickoff as epoch ms, from the Arabic date plus the Mecca time, or None."""
    m = re.search(r'(\d{1,2})\s+(\S+)', str(fx.get('date', '')))
    if not m:
        return None
    day = int(m.group(1))
    try:
        month = MN.index(m.group(2))
    except ValueError:
        return None
    t = str(fx.get('mecca') or '').strip()
    tm = re.match(r'^(\d{1,2}):(\d{2})$', t)
    if not tm:
        return None
    hh, mi = int(tm.group(1)), int(tm.group(2))
    if not (1 <= day <= 31 and hh <= 23 and mi <= 59):
        return None
    now = dt.datetime.now(dt.timezone.utc)
    year = now.year
    for y in (year, year + 1):
        try:
            local = dt.datetime(y, month + 1, day, hh, mi, tzinfo=dt.timezone(dt.timedelta(hours=3)))
        except ValueError:
            return None
        ts = local.timestamp() * 1000
        if ts >= now.timestamp() * 1000 - 30 * 86400 * 1000:
            return int(ts)
    return None


def has_result(fx, results):
    for r in results:
        if r.get('home') == fx.get('home') and r.get('away') == fx.get('away'):
            if r.get('comp') == fx.get('comp') or r.get('date') == fx.get('date'):
                return True
    return False


def main():
    site = sys.argv[1] if len(sys.argv) > 1 else '.'
    path = site.rstrip('/') + '/content.json'
    data = json.load(open(path, encoding='utf-8'))
    fixtures = data.get('fixtures') or []
    results = data.get('results') or []
    keep, dropped = [], []
    now = time.time() * 1000
    for fx in fixtures:
        k = kickoff_ms(fx)
        reason = None
        if has_result(fx, results):
            reason = 'already in results'
        elif k is not None and k < now - GRACE_SECONDS * 1000:
            reason = 'kickoff passed %s' % dt.datetime.utcfromtimestamp(k / 1000).strftime('%Y-%m-%d %H:%M UTC')
        if reason:
            dropped.append((fx.get('home'), fx.get('away'), fx.get('date'), reason))
        else:
            keep.append(fx)

    if not dropped:
        print('fixtures-guard: %d fixture(s), all upcoming, nothing to drop' % len(fixtures))
        return 0

    data['fixtures'] = keep
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')
    for home, away, date, reason in dropped:
        print('fixtures-guard: dropped %s - %s (%s) — %s' % (home, away, date, reason))
    print('fixtures-guard: %d kept, %d dropped' % (len(keep), len(dropped)))
    if not keep:
        print('fixtures-guard: no upcoming fixture left; the site will say the next match is not announced yet')
    return 0


if __name__ == '__main__':
    sys.exit(main())
