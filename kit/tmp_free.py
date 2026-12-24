import json, subprocess, sys, urllib.parse

UA = 'BarcaToday/1.0 (contact: barcatoday@users.noreply.github.com)'
d = json.load(open('/downloads/bw/content.json', encoding='utf-8'))
used = set()
for k, v in d['photos'].items():
    p = urllib.parse.unquote(v.get('page', ''))
    if p:
        used.add(p.split('File:')[-1].replace('_', ' ').strip().lower())

cat = sys.argv[1]
out = subprocess.run(['curl', '-s', '-A', UA, '--get', 'https://commons.wikimedia.org/w/api.php',
                      '--data-urlencode', 'action=query', '--data-urlencode', 'generator=categorymembers',
                      '--data-urlencode', 'gcmtitle=Category:' + cat, '--data-urlencode', 'gcmtype=file',
                      '--data-urlencode', 'gcmlimit=200', '--data-urlencode', 'prop=imageinfo',
                      '--data-urlencode', 'iiprop=url|size', '--data-urlencode', 'format=json'],
                     capture_output=True, text=True).stdout
j = json.loads(out)
pages = (j.get('query') or {}).get('pages', {})
rows = []
for p in pages.values():
    ii = (p.get('imageinfo') or [{}])[0]
    w, h = ii.get('width', 0), ii.get('height', 0)
    name = p['title'].replace('File:', '')
    if name.replace('_', ' ').strip().lower() in used:
        continue
    rows.append((w, h, name))
rows.sort(key=lambda r: -(r[0] * r[1]))
for r in rows[:20]:
    print(r[0], 'x', r[1], '|', r[2][:90])
