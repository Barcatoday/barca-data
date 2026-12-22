import json, subprocess, sys

used = set(open('/tmp/used_names.txt').read().split('\n'))
UA = 'BarcaToday/1.0 (contact: barcatoday@users.noreply.github.com)'


def api(params):
    args = ['curl', '-s', '-A', UA, '--get', 'https://commons.wikimedia.org/w/api.php']
    for k, v in params.items():
        args += ['--data-urlencode', k + '=' + v]
    args += ['--data-urlencode', 'format=json']
    out = subprocess.run(args, capture_output=True, text=True).stdout
    try:
        return json.loads(out)
    except Exception:
        return {}


def show(label, params):
    d = api(params)
    pages = (d.get('query') or {}).get('pages', {})
    rows = []
    for p in pages.values():
        ii = (p.get('imageinfo') or [{}])[0]
        w, h = ii.get('width', 0), ii.get('height', 0)
        name = p['title'].replace('File:', '')
        if w > h and w >= 1400 and name not in used:
            md = ii.get('extmetadata', {})
            rows.append((w, h, name, md.get('LicenseShortName', {}).get('value', '')))
    rows.sort(reverse=True)
    print('==', label, '| unused landscape:', len(rows))
    for r in rows[:10]:
        print('  ', r[0], r[1], '|', r[2], '|', r[3])


for cat in ['Category:Joan García (footballer)', 'Category:Joan Garcia']:
    show(cat, {'action': 'query', 'generator': 'categorymembers', 'gcmtitle': cat,
               'gcmtype': 'file', 'gcmlimit': '50', 'prop': 'imageinfo',
               'iiprop': 'url|size|extmetadata'})
show('search: Joan Garcia 2026', {'action': 'query', 'generator': 'search',
                                  'gsrsearch': 'Joan Garcia 2026', 'gsrnamespace': '6',
                                  'gsrlimit': '50', 'prop': 'imageinfo',
                                  'iiprop': 'url|size|extmetadata'})
