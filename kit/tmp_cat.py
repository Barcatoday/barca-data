import json, subprocess, sys, urllib.parse

used = set(open('/tmp/used_names.txt').read().split('\n'))
UA = 'BarcaToday/1.0 (contact: barcatoday@users.noreply.github.com)'
cat = sys.argv[1]
out = subprocess.run(['curl', '-s', '-A', UA, '--get', 'https://commons.wikimedia.org/w/api.php',
                      '--data-urlencode', 'action=query', '--data-urlencode', 'generator=categorymembers',
                      '--data-urlencode', 'gcmtitle=' + cat, '--data-urlencode', 'gcmtype=file',
                      '--data-urlencode', 'gcmlimit=100', '--data-urlencode', 'prop=imageinfo',
                      '--data-urlencode', 'iiprop=url|size|extmetadata',
                      '--data-urlencode', 'format=json'], capture_output=True, text=True).stdout
d = json.loads(out)
pages = (d.get('query') or {}).get('pages', {})
rows = []
for p in pages.values():
    ii = (p.get('imageinfo') or [{}])[0]
    w, h = ii.get('width', 0), ii.get('height', 0)
    name = p['title'].replace('File:', '')
    if name in used:
        continue
    md = ii.get('extmetadata', {})
    rows.append((w, h, name, md.get('LicenseShortName', {}).get('value', ''),
                 md.get('Artist', {}).get('value', '')[:40]))
rows.sort(key=lambda r: -(r[0] * r[1]))
print('==', cat, '| total', len(pages), '| unused', len(rows))
for r in rows[:12]:
    print('  ', r[0], 'x', r[1], '|', r[2][:75], '|', r[3], '|', r[4])
