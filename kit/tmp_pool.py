import json, subprocess, urllib.parse, sys, time, os

UA = 'BarcaToday/1.0 (barcatoday@users.noreply.github.com)'
CACHE = '/tmp/photo_pool.json'

CATS = [
 'Camp Nou at night', 'Exterior of Camp Nou', 'Interior of Camp Nou', 'Views from Camp Nou',
 'Events in Camp Nou', 'Ciutat Esportiva Joan Gamper', 'Estadi Johan Cruyff', 'La Masia',
 'FC Barcelona', 'FC Barcelona B', 'FC Barcelona players', 'FC Barcelona kits',
 'FC Barcelona museum', 'Palau Blaugrana', 'FC Barcelona Femení',
]

def api(params):
    args = ['curl', '-s', '--get', 'https://commons.wikimedia.org/w/api.php', '-A', UA,
            '--data-urlencode', 'format=json']
    for k, v in params.items():
        args += ['--data-urlencode', f'{k}={v}']
    out = subprocess.run(args, capture_output=True, text=True).stdout
    try:
        return json.loads(out)
    except Exception:
        return {}

def used_names():
    d = json.load(open('/downloads/bw/content.json', encoding='utf-8'))
    used = set()
    for v in d['photos'].values():
        p = urllib.parse.unquote(v.get('page', ''))
        if p:
            used.add(p.split('File:')[-1].replace('_', ' ').strip())
    return used

def scan(cat, used):
    j = api({'action': 'query', 'generator': 'categorymembers', 'gcmtitle': 'Category:' + cat,
             'gcmtype': 'file', 'gcmlimit': '200', 'prop': 'imageinfo',
             'iiprop': 'url|size|extmetadata'})
    pages = (j.get('query') or {}).get('pages', {})
    rows = []
    for p in pages.values():
        name = p['title'].replace('File:', '')
        if name.replace('_', ' ').strip() in used:
            continue
        ii = (p.get('imageinfo') or [{}])[0]
        w, h = ii.get('width', 0), ii.get('height', 0)
        if w < 1600 or w < h * 1.4:
            continue
        md = ii.get('extmetadata', {})
        rows.append({'w': w, 'h': h, 'name': name, 'cat': cat,
                     'license': md.get('LicenseShortName', {}).get('value', ''),
                     'artist': md.get('Artist', {}).get('value', '')[:80],
                     'page': ii.get('descriptionurl', '')})
    return rows

def main():
    used = used_names()
    pool = []
    for c in CATS:
        pool += scan(c, used)
        time.sleep(0.5)
    pool.sort(key=lambda r: -(r['w'] * r['h']))
    json.dump(pool, open(CACHE, 'w'), ensure_ascii=False, indent=1)
    print('pool', len(pool), 'unused landscape files ->', CACHE)
    for r in pool[:15]:
        print(r['w'], 'x', r['h'], '|', r['name'][:65], '|', r['license'])

if __name__ == '__main__':
    main()
