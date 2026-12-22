import json, subprocess
used = set(open('/tmp/used_names.txt').read().split('\n'))
UA = 'BarcaToday/1.0 (contact: barcatoday@users.noreply.github.com)'
q = 'Lamine Yamal'
out = subprocess.run(['curl', '-s', '-A', UA, '--get', 'https://commons.wikimedia.org/w/api.php',
                      '--data-urlencode', 'action=query', '--data-urlencode', 'generator=search',
                      '--data-urlencode', 'gsrsearch=' + q, '--data-urlencode', 'gsrnamespace=6',
                      '--data-urlencode', 'gsrlimit=50', '--data-urlencode', 'prop=imageinfo',
                      '--data-urlencode', 'iiprop=url|size|extmetadata',
                      '--data-urlencode', 'format=json'], capture_output=True, text=True).stdout
d = json.loads(out)
pages = (d.get('query') or {}).get('pages', {})
rows = []
for p in pages.values():
    ii = (p.get('imageinfo') or [{}])[0]
    w, h = ii.get('width', 0), ii.get('height', 0)
    name = p['title'].replace('File:', '')
    if w > h and w >= 1600 and name not in used:
        md = ii.get('extmetadata', {})
        rows.append((w, h, name, md.get('LicenseShortName', {}).get('value', '')))
rows.sort(reverse=True)
print('unused landscape:', len(rows))
for r in rows[:15]:
    print(' ', r[0], r[1], '|', r[2], '|', r[3])
