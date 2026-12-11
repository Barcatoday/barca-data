#!/bin/sh
# Usage: sh publish.sh <siteDir> <githubTokenFile>
# Publishes content.json, data.js, breaking.json AND the whole static layer
# (article pages, hubs, sitemap.xml, index.html, ads.js, static.css) to
# github.com/Barcatoday/barca-data in one commit (GitHub Pages, no Netlify).
# kit/sync-data.py copies the volatile lists into data.js, kit/breaking.py
# writes the عاجل items, tools/build-static.mjs rebuilds the crawlable pages.
# Never prints the token.
#
# Hardened after two bad publishes on 2026-12-06:
#  * the commit set is a diff of local files against the remote tree, so a run
#    that died half way is finished by the next run instead of leaving stale
#    article pages behind;
#  * nothing is pushed when the remote already matches (no empty commits);
#  * pushes are spaced (kit/pages-wait.py) so two Pages builds never overlap;
#  * any API error retries the whole publish, never just the content half;
#  * the home page, content.json and the newest article URLs are verified 200
#    before the script reports success;
#  * the publish tooling itself (kit/publish.sh, kit/pages-wait.py,
#    kit/breaking.py, kit/publish-photo.sh) is part of the commit set, so a
#    wiped sandbox rebuilds it from a plain clone instead of losing it.
set -e
D=$1; T=$2; R=Barcatoday/barca-data
python3 "$D/kit/fixtures-guard.py" "$D"
python3 "$D/kit/sync-data.py" "$D"
python3 "$D/kit/breaking.py" "$D"
# بوابة تحريرية: خبر يقرر غيابًا أو توفرًا دون بيان النادي أو تقرير الحصة لا يُنشر (kit/editorial-rules.md)
python3 "$D/kit/editorial-check.py" "$D"
node "$D/tools/build-static.mjs"
n=1
while [ "$n" -le 3 ]; do
  python3 "$D/kit/pages-wait.py" "$T" 65 || true
  python3 - "$D" "$T" "$R" <<'PY' && exit 0
import sys, os, json, base64, hashlib, time, calendar, urllib.request, urllib.error

d, t, r = sys.argv[1:4]
tok = open(t).read().strip()
H = {'Authorization': 'Bearer ' + tok, 'Accept': 'application/vnd.github+json',
     'User-Agent': 'barca-app', 'Content-Type': 'application/json'}
API = 'https://api.github.com/repos/' + r
SITE = 'https://barcatoday.github.io/barca-data/'
TOOLING = ['kit/publish.sh', 'kit/pages-wait.py', 'kit/breaking.py', 'kit/publish-photo.sh', 'kit/fixtures-guard.py', 'kit/indexnow.py',
           'kit/editorial-check.py', 'kit/editorial-rules.md',
           'kit/rivals-drafts.json', 'tools/build-static.mjs']


def call(path, body=None, method='GET'):
    last = None
    for i in range(4):
        try:
            req = urllib.request.Request(API + path,
                                         data=(json.dumps(body).encode() if body is not None else None),
                                         headers=H, method=method)
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(3 * (i + 1))
                continue
            raise
        except Exception as e:
            last = e
            time.sleep(3 * (i + 1))
    raise last


def blobsha(raw):
    return hashlib.sha1(b'blob %d\0' % len(raw) + raw).hexdigest()


def http_ok(url, tries=8):
    for _ in range(tries):
        try:
            u = url + ('&' if '?' in url else '?') + 'z=%d' % time.time()
            with urllib.request.urlopen(u, timeout=30) as resp:
                if resp.status == 200:
                    return True
        except Exception:
            pass
        time.sleep(5)
    return False


def newest_ids(k=2):
    try:
        c = json.load(open(os.path.join(d, 'content.json'), encoding='utf-8'))
        return [str(n['id']) for n in c['news'][:k]]
    except Exception:
        return []


head = call('/git/ref/heads/main')['object']['sha']
tree = call('/git/trees/' + head + '?recursive=1')
remote = {x['path']: x['sha'] for x in tree.get('tree', []) if x.get('type') == 'blob'}

base = ['content.json', 'data.js', 'breaking.json', 'rivals.json', 'index.html', 'sitemap.xml', 'ads.js', 'static.css', 'app.js', 'i18n.js', 'i18n2.js', 'i18n2.data.js', 'sw.js', 'style.css', 'manifest.webmanifest', 'robots.txt', 'ads.txt', 'fixtures.html', '748381d7d9da933d160ae3cdd4fcc882.txt',
        'about.html', 'contact.html', 'privacy.html', 'data-rights.html']
paths = [p for p in base + TOOLING if os.path.exists(os.path.join(d, p))]
adir = os.path.join(d, 'article')
if os.path.isdir(adir):
    paths += ['article/' + f for f in sorted(os.listdir(adir)) if f.endswith('.html')]

changed = []
for p in paths:
    raw = open(os.path.join(d, p), 'rb').read()
    if p.endswith('.json'):
        json.loads(raw)
    elif p == 'data.js' and not raw.startswith(b'window.BARCA='):
        raise SystemExit('data.js looks wrong, not publishing')
    if remote.get(p) != blobsha(raw):
        changed.append((p, raw))
local = set(paths)
deleted = [p for p in remote if p.startswith('article/') and p.endswith('.html') and p not in local]

if not changed and not deleted:
    ids = newest_ids(1)
    urls = [SITE, SITE + 'content.json'] + [SITE + 'article/%s.html' % i for i in ids]
    bad = [u for u in urls if not http_ok(u, 3)]
    if bad:
        print('publish: remote already matches local, but these URLs are not 200: ' + ', '.join(bad))
        sys.exit(3)
    print('publish: remote already matches local; nothing to push, live URLs verified 200')
    sys.exit(0)

print('publish: %d changed file(s), %d deleted page(s)' % (len(changed), len(deleted)))
blobs = []
for p, raw in changed:
    b = call('/git/blobs', {'content': base64.b64encode(raw).decode(), 'encoding': 'base64'}, 'POST')
    blobs.append({'path': p, 'mode': '100644', 'type': 'blob', 'sha': b['sha']})
for p in deleted:
    blobs.append({'path': p, 'mode': '100644', 'type': 'blob', 'sha': None})
new_tree = call('/git/trees', {'base_tree': tree['sha'], 'tree': blobs}, 'POST')
commit = call('/git/commits', {'message': 'update content', 'tree': new_tree['sha'], 'parents': [head]}, 'POST')
sha = commit['sha']
call('/git/refs/heads/main', {'sha': sha}, 'PATCH')
print('published %s (%d file(s))' % (sha[:7], len(blobs)))

# wait for this commit's Pages build, then verify the live pages
state = 'unknown'
deadline = time.time() + 180
while time.time() < deadline:
    try:
        bs = call('/pages/builds?per_page=6')
    except Exception:
        bs = []
    hit = [b for b in bs if b.get('commit') == sha]
    if hit:
        state = hit[0].get('status') or 'unknown'
        if state in ('built', 'errored'):
            break
    time.sleep(10)
print('pages build: %s' % state)

ids = newest_ids(2)
urls = [SITE, SITE + 'content.json'] + [SITE + 'article/%s.html' % i for i in ids]
bad = [u for u in urls if not http_ok(u)]
if bad:
    print('publish: WARNING pushed %s but these URLs are not 200: %s' % (sha[:7], ', '.join(bad)))
    sys.exit(2)
print('verified 200: ' + ', '.join(u.replace(SITE, '/') or '/' for u in urls))
PY
  echo "publish: attempt $n failed; retrying the whole publish" >&2
  n=$((n + 1))
  sleep 10
done
echo "publish: gave up after 3 attempts" >&2
exit 1
