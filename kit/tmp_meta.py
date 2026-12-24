import json, subprocess, sys

UA = 'BarcaToday/1.0 (contact: barcatoday@users.noreply.github.com)'
name = sys.argv[1]
out = subprocess.run(['curl', '-s', '-A', UA, '--get', 'https://commons.wikimedia.org/w/api.php',
                      '--data-urlencode', 'action=query', '--data-urlencode', 'titles=File:' + name,
                      '--data-urlencode', 'prop=imageinfo', '--data-urlencode', 'iiprop=url|size|extmetadata',
                      '--data-urlencode', 'format=json'], capture_output=True, text=True).stdout
d = json.loads(out)
for p in d['query']['pages'].values():
    ii = p['imageinfo'][0]
    md = ii['extmetadata']
    for k in ['LicenseShortName', 'License', 'LicenseUrl', 'UsageTerms', 'Attribution', 'Credit',
              'Artist', 'DateTimeOriginal', 'ImageDescription']:
        v = (md.get(k, {}) or {}).get('value', '')
        print(k, '=', str(v)[:220])
    print('url=', ii['descriptionurl'])
