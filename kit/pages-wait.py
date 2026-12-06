#!/usr/bin/env python3
"""Space GitHub Pages builds: wait until the previous build is finished and at
least `gap` seconds old, so two pushes never fire two builds at once.
Usage: python3 kit/pages-wait.py <tokenFile> [gapSeconds]
Never blocks a publish on its own failure: on API trouble it prints a warning
and returns."""
import sys, time, json, calendar, urllib.request

REPO = 'Barcatoday/barca-data'
tok = open(sys.argv[1]).read().strip()
gap = float(sys.argv[2]) if len(sys.argv) > 2 else 65.0
H = {'Authorization': 'Bearer ' + tok, 'Accept': 'application/vnd.github+json', 'User-Agent': 'barca-app'}
URL = 'https://api.github.com/repos/%s/pages/builds?per_page=1' % REPO


def latest():
    d = json.load(urllib.request.urlopen(urllib.request.Request(URL, headers=H), timeout=30))
    return d[0] if d else None


try:
    deadline = time.time() + 240
    while True:
        b = latest()
        if not b:
            print('pages-wait: no builds yet, ok')
            break
        age = time.time() - calendar.timegm(time.strptime(b['created_at'][:19], '%Y-%m-%dT%H:%M:%S'))
        st = b.get('status')
        if st in ('queued', 'building') and time.time() < deadline:
            print('pages-wait: previous build %s (%.0fs old), waiting' % (st, age))
            time.sleep(10)
            continue
        if age < gap:
            wait = gap - age
            print('pages-wait: last build %.0fs ago, sleeping %.0fs' % (age, wait))
            time.sleep(wait)
        else:
            print('pages-wait: last build %.0fs ago, ok' % age)
        break
except Exception as e:
    print('pages-wait: WARNING could not check build spacing (%s); continuing' % e)
