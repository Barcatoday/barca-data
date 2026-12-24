import sys, re, html, subprocess

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
for u in sys.argv[1:]:
    t = subprocess.run(['curl', '-s', '-A', UA, u], capture_output=True, text=True).stdout
    m = re.search(r'<article.*?</article>', t, re.S)
    body = m.group(0) if m else t
    body = re.sub(r'<script.*?</script>', '', body, flags=re.S)
    print('=====', u)
    out = []
    for p in re.findall(r'<p[^>]*>(.*?)</p>', body, re.S):
        p = html.unescape(re.sub(r'<[^>]+>', '', p)).strip()
        if len(p) > 40:
            out.append(p)
    print('\n'.join(out[:10]))
