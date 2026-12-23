import json, subprocess, sys, urllib.parse

d = json.load(open('content.json'))
used = set()
for k, v in d['photos'].items():
    p = v.get('page', '')
    n = urllib.parse.unquote(p).replace('https://commons.wikimedia.org/wiki/File:', '')
    used.add(n.replace('_', ' ').strip().lower())

UA = 'BarcaToday/1.0 (contact: barcatoday@users.noreply.github.com)'
cat = sys.argv[1]
out = subprocess.run(['curl', '-s', '-A', UA, '--get', 'https://commons.wikimedia.org/w/api.php',
                      '--data-urlencode', 'action=query', '--data-urlencode', 'generator=categorymembers',
                      '--data-urlencode', 'gcmtitle=Category:' + cat, '--data-urlencode', 'gcmtype=file',
                      '--data-urlencode', 'gcmlimit=200', '--data-urlencode', 'prop=imageinfo',
                      '--data-urlencode', 'iiprop=url|size|extmetadata', '--data-urlencode', 'format=json'],
                     capture_output=True, text=True).stdout
dd = json.loads(out)
pages = (dd.get('query') or {}).get('pages', {})
rows = []
for p in pages.values():
    ii = (p.get('imageinfo') or [{}])[0]
    w, h = ii.get('width', 0), ii.get('height', 0)
    if not w:
        continue
    name = p['title'].replace('File:', '')
    if name.replace('_', ' ').strip().lower() in used:
        continue
    if w < 1400 or w < h:
        continue
    md = ii.get('extmetadata', {})
    rows.append((w, h, name, md.get('LicenseShortName', {}).get('value', ''),
                 md.get('Artist', {}).get('value', '')[:40]))
rows.sort(key=lambda r: -r[0] * r[1])
for r in rows[:int(sys.argv[2]) if len(sys.argv) > 2 else 14]:
    print(r[0], 'x', r[1], '|', r[2][:70], '|', r[3])
print('unused-landscape:', len(rows))
