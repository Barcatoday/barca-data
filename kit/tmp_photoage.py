import json, sys, urllib.parse

d = json.load(open('content.json'))
photos = d['photos']
arts = d['news'] + d.get('analysis', [])

usage = {}  # page -> list of (at, art_id)
for a in arts:
    k = a.get('photo')
    if not k or k not in photos:
        continue
    page = photos[k].get('page', '')
    usage.setdefault(page, []).append((a.get('at', ''), a.get('id')))

mode = sys.argv[1]
if mode == 'subject':
    needle = sys.argv[2].lower()
    for k, v in photos.items():
        blob = (k + ' ' + v.get('page', '') + ' ' + v.get('who', '') + ' ' + v.get('alt', '')).lower()
        if needle in blob:
            page = v.get('page', '')
            uses = sorted(usage.get(page, []))
            print(k, '|', v.get('who', '')[:40], '|', v.get('license', ''), '| uses:', len(uses), uses[-1] if uses else '-')
elif mode == 'oldest':
    # least recently used photos, oldest use first
    rows = []
    for page, uses in usage.items():
        last = max(uses)
        rows.append((last[0], page, last[1]))
    rows.sort()
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    for r in rows[:n]:
        print(r[0], '| art', r[2], '|', urllib.parse.unquote(r[1]).replace('https://commons.wikimedia.org/wiki/File:', '')[:95])
