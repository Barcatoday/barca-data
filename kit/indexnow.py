#!/usr/bin/env python3
"""Submit every URL in sitemap.xml to IndexNow (Bing, Yandex, Seznam, Naver).

Key file: /<key>.txt at the site root, body is the key itself.
Usage: python3 kit/indexnow.py [siteDir]
"""
import json
import os
import re
import sys
import urllib.request

ROOT = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/')
KEY = open(os.path.join(ROOT, 'kit', 'indexnow-key.txt'), encoding='utf-8').read().strip()
BASE = 'https://barcatoday.github.io/barca-data/'
KEY_LOCATION = BASE + KEY + '.txt'
ENDPOINT = 'https://api.indexnow.org/indexnow'


def urls():
    xml = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    return re.findall(r'<loc>([^<]+)</loc>', xml)


def submit(batch):
    body = json.dumps({'host': 'barcatoday.github.io', 'key': KEY,
                       'keyLocation': KEY_LOCATION, 'urlList': batch}).encode()
    req = urllib.request.Request(ENDPOINT, data=body,
                                 headers={'Content-Type': 'application/json; charset=utf-8'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.read().decode()[:200]


def main():
    all_urls = urls()
    print('indexnow: %d url(s), key file %s' % (len(all_urls), KEY_LOCATION))
    sent = 0
    for i in range(0, len(all_urls), 100):
        batch = all_urls[i:i + 100]
        try:
            status, text = submit(batch)
        except Exception as e:
            print('indexnow: batch %d failed: %s' % (i // 100 + 1, e))
            return 1
        print('indexnow: batch %d (%d urls) -> HTTP %s %s' % (i // 100 + 1, len(batch), status, text))
        sent += len(batch)
    print('indexnow: submitted %d url(s)' % sent)
    return 0


if __name__ == '__main__':
    sys.exit(main())
