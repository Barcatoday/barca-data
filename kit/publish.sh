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
#  * a run that died half way is finished by the next run instead of leaving
#    stale article pages behind;
#  * nothing is pushed when the remote already matches (no empty commits);
#  * pushes are spaced (kit/pages-wait.py) so two Pages builds never overlap;
#  * any error retries the whole publish, never just the content half;
#  * the home page, content.json and the newest article URLs are verified 200
#    before the script reports success;
#  * the publish tooling itself is part of the commit set, so a wiped sandbox
#    rebuilds it from a plain clone instead of losing it.
#
# 2026-12-13: the commit step used the git *data API* and uploaded one blob per
# changed file. Every article page carries the "latest news" sidebar, so a
# single publish changes ~260 pages, and 260 sequential blob uploads (plus a
# 180 s Pages-build poll and up to three retries) is why a publish outran a
# 115 s timeout and had to be finished by hand. The commit now goes out as one
# git push: same commit set, same verification, seconds instead of minutes.
# Photos referenced by content.json are staged with it, so a new article can
# never ship a 404 image again.
set -e
D=$1; T=$2
if [ -z "$D" ] || [ -z "$T" ]; then
  echo "usage: sh publish.sh <siteDir> <githubTokenFile>" >&2
  exit 64
fi
stamp() { printf '%s %s\n' "$(date -u +%H:%M:%S)" "$*"; }

python3 "$D/kit/fixtures-guard.py" "$D"
python3 "$D/kit/sync-data.py" "$D"
python3 "$D/kit/breaking.py" "$D"
# بوابة تحريرية: خبر يقرر غيابًا أو توفرًا دون بيان النادي أو تقرير الحصة لا يُنشر (kit/editorial-rules.md)
python3 "$D/kit/editorial-check.py" "$D"
node "$D/tools/build-static.mjs"
stamp "publish: build done"

n=1
while [ "$n" -le 3 ]; do
  python3 "$D/kit/pages-wait.py" "$T" 65 || true

  # Rebase the work tree onto the remote tip, then stage the publish set: the
  # static layer, the data files, the tooling, and only those photos
  # content.json actually references (never stray blobs).
  git -C "$D" fetch --quiet origin main || true
  if git -C "$D" rev-parse --verify --quiet FETCH_HEAD >/dev/null; then
    git -C "$D" reset --mixed FETCH_HEAD >/dev/null
  fi
  python3 - "$D" <<'PY'
import json, os, subprocess, sys
d = sys.argv[1]
c = json.load(open(os.path.join(d, 'content.json'), encoding='utf-8'))
paths = ['content.json', 'data.js', 'breaking.json', 'rivals.json', 'matchstats.js',
         'index.html', 'archive.html', 'sitemap.xml', 'ads.js', 'static.css', 'style.css', 'app.js',
         'i18n.js', 'i18n2.js', 'i18n2.data.js', 'sw.js', 'manifest.webmanifest',
         'robots.txt', 'ads.txt', '.gitignore', 'fixtures.html', 'about.html', 'contact.html',
         'privacy.html', 'data-rights.html', '748381d7d9da933d160ae3cdd4fcc882.txt',
         'article', 'kit', 'tools']
for ph in (c.get('photos') or {}).values():
    src = (ph or {}).get('src')
    if src and os.path.exists(os.path.join(d, src)):
        paths.append(src)
import glob
paths += [os.path.basename(x) for x in glob.glob(os.path.join(d, 'archive-*.html'))]
paths = [p for p in paths if os.path.exists(os.path.join(d, p))]
subprocess.check_call(['git', '-C', d, 'add', '-A', '--'] + paths)
PY

  if git -C "$D" diff --cached --quiet; then
    stamp "publish: remote already matches local; nothing to push"
  else
    git -C "$D" -c user.name=Barcatoday -c user.email=actions@users.noreply.github.com \
      commit -q -m "update content"
    stamp "publish: pushing $(git -C "$D" rev-parse --short HEAD)"
    if ! git -C "$D" -c credential.helper="!f() { echo username=x-access-token; echo \"password=\$(cat $T)\"; }; f" \
         push --quiet origin HEAD:main; then
      stamp "publish: push rejected (attempt $n); retrying from a fresh base"
      n=$((n + 1))
      sleep 5
      continue
    fi
    stamp "publish: pushed $(git -C "$D" rev-parse --short HEAD)"
  fi

  if python3 - "$D" "$T" <<'PY'
import sys, os, json, time, urllib.request
d, t = sys.argv[1:3]
tok = open(t).read().strip()
H = {'Authorization': 'Bearer ' + tok, 'Accept': 'application/vnd.github+json', 'User-Agent': 'barca-app'}
API = 'https://api.github.com/repos/Barcatoday/barca-data'
SITE = 'https://barcatoday.github.io/barca-data/'
sha = os.popen('git -C %s rev-parse HEAD' % d).read().strip()


def call(path):
    req = urllib.request.Request(API + path, headers=H)
    return json.load(urllib.request.urlopen(req, timeout=30))


def http_ok(url, tries=8, pause=5):
    for _ in range(tries):
        try:
            u = url + ('&' if '?' in url else '?') + 'z=%d' % time.time()
            with urllib.request.urlopen(u, timeout=30) as resp:
                if resp.status == 200:
                    return True
        except Exception:
            pass
        time.sleep(pause)
    return False


def newest_ids(k=2):
    try:
        c = json.load(open(os.path.join(d, 'content.json'), encoding='utf-8'))
        return [str(n['id']) for n in c['news'][:k]]
    except Exception:
        return []


# Wait for this commit's Pages build, but never longer than 90 s: the live
# check below is what actually decides, and a slow build must not stall the run.
state = 'unknown'
deadline = time.time() + 90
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
    time.sleep(6)
print('pages build: %s' % state)

ids = newest_ids(2)
urls = [SITE, SITE + 'content.json'] + [SITE + 'article/%s.html' % i for i in ids]


def all_live():
    return not [u for u in urls if not http_ok(u, tries=1, pause=0)]


def pages_run():
    """The Pages workflow run for this commit, so a failed deploy can be re-run."""
    try:
        rs = call('/actions/runs?head_sha=%s&per_page=10' % sha).get('workflow_runs') or []
    except Exception:
        return None
    runs = [r for r in rs if 'pages' in (r.get('name') or '').lower()]
    return runs[0] if runs else None


def rerun_failed(run):
    req = urllib.request.Request(
        API + '/actions/runs/%s/rerun-failed-jobs' % run['id'],
        data=b'{}', headers=H, method='POST')
    urllib.request.urlopen(req, timeout=30).read()


bad = [u for u in urls if not http_ok(u)]
run = None
if bad or state == 'errored':
    # A GitHub-side deploy failure (queue timeout, image pull, runner hiccup) is
    # not fixed by pushing the same content again: re-run the failed Pages job
    # on this very commit instead, then give it five minutes to go live.
    run = pages_run()
    if run:
        print('publish: pages run %s finished %s (%s)' % (run['id'], run.get('conclusion'), run.get('html_url')))
    if run and run.get('conclusion') == 'failure':
        try:
            rerun_failed(run)
            print('publish: re-ran the failed Pages job on run %s: %s' % (run['id'], run.get('html_url')))
        except Exception as e:
            print('publish: could not re-run run %s (%s): %s' % (run['id'], run.get('html_url'), e))
    deadline = time.time() + 300
    while time.time() < deadline and not all_live():
        time.sleep(10)
    bad = [u for u in urls if not http_ok(u, tries=1, pause=0)]

if bad:
    where = (' — run %s: %s' % (run['id'], run.get('html_url'))) if run else ''
    print('publish: FAILED — pushed %s but these URLs are not 200%s: %s' % (sha[:7], where, ', '.join(bad)))
    sys.exit(2)
print('verified 200: ' + ', '.join(u.replace(SITE, '/') or '/' for u in urls))
PY
  then
    exit 0
  fi
  stamp "publish: deploy never reached the live site; not re-pushing (see the run URL above)"
  exit 2
done
echo "publish: gave up after 3 attempts" >&2
exit 1
