import json, subprocess, sys

used = set(open('/tmp/used_names.txt').read().split('\n'))
UA = 'BarcaToday/1.0 (contact: barcatoday@users.noreply.github.com)'
queries = sys.argv[1:]
for q in queries:
    out = subprocess.run(['curl', '-s', '-A', UA, '--get', 'https://commons.wikimedia.org/w/api.php',
                          '--data-urlencode', 'action=query', '--data-urlencode', 'generator=search',
                          '--data-urlencode', 'gsrsearch=' + q, '--data-urlencode', 'gsrnamespace=6',
                          '--data-urlencode', 'gsrlimit=50', '--data-urlencode', 'prop=imageinfo',
                          '--data-urlencode', 'iiprop=url|size|extmetadata',
                          '--data-urlencode', 'format=json'], capture_output=True, text=True).stdout
    try:
        d = json.loads(out)
    except Exception:
        print('==', q, 'parse error'); continue
    pages = (d.get('query') or {}).get('pages', {})
    rows = []
    for p in pages.values():
        ii = (p.get('imageinfo') or [{}])[0]
        w, h = ii.get('width', 0), ii.get('height', 0)
        name = p['title'].replace('File:', '')
        if w > h and w >= 1600 and name not in used:
            md = ii.get('extmetadata', {})
            rows.append((w, h, name, md.get('LicenseShortName', {}).get('value', ''),
                         md.get('Artist', {}).get('value', '')[:40]))
    rows.sort(reverse=True)
    print('==', q, '| unused landscape:', len(rows))
    for r in rows[:10]:
        print('  ', r[0], r[1], '|', r[2], '|', r[3], '|', r[4])
