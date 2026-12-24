import json, subprocess, sys

UA = 'BarcaToday/1.0 (contact: barcatoday@users.noreply.github.com)'
used = set(open('/tmp/used_names.txt').read().split('\n'))
cat = sys.argv[1]
out = subprocess.run(['curl', '-s', '-A', UA, '--get', 'https://commons.wikimedia.org/w/api.php',
                      '--data-urlencode', 'action=query', '--data-urlencode', 'generator=categorymembers',
                      '--data-urlencode', 'gcmtitle=Category:' + cat, '--data-urlencode', 'gcmtype=file',
                      '--data-urlencode', 'gcmlimit=100', '--data-urlencode', 'prop=imageinfo',
                      '--data-urlencode', 'iiprop=url|size', '--data-urlencode', 'format=json'],
                     capture_output=True, text=True).stdout
d = json.loads(out)
pages = (d.get('query') or {}).get('pages', {})
rows = []
for p in pages.values():
    ii = (p.get('imageinfo') or [{}])[0]
    w, h = ii.get('width', 0), ii.get('height', 0)
    name = p['title'].replace('File:', '')
    rows.append((w, h, name, 'USED' if name in used else ''))
rows.sort(key=lambda r: -(r[0] * r[1]))
for r in rows[:25]:
    print(r[0], 'x', r[1], '|', r[2][:85], '|', r[3])
