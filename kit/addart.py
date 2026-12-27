import datetime,json,shutil,sys
from pathlib import Path
# Usage: python3 kit/addart.py <siteDir> <spec.json>
site=Path(sys.argv[1]); spec=json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
p=site/'content.json'; d=json.loads(p.read_text(encoding='utf-8'))
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
a={'id':spec['id'],'category':spec['category'],'date':spec['date'],'at':now,'photo':spec['photo'],'source':spec['source']}
for suf in spec['langs']:
    a['title'+suf]=spec['title'][suf]
    a['summary'+suf]=spec['summary'][suf]
    a['body'+suf]=spec['body'][suf]
ph=spec['photoMeta']
assert all(str(n['id'])!=a['id'] for n in d['news']), 'id already used'
# 2026-12-23: صورة قديمة مسموح إعادة استخدامها بعد 30 يومًا على الأقل من آخر نشر (قاعدة أحمد عبر main)
# أ: إطار غير مستخدم 1600x900، ب: إطار غير مستخدم لأي اتجاه يُقص، ج: إعادة استخدام الأقدم، د: شعار أو ملعب
reused=[k for k,x in d['photos'].items() if x.get('page')==ph['page']]
if reused:
    last=''
    for n in d['news']+d.get('analysis',[]):
        if n.get('photo') in reused:
            last=max(last,n.get('at',''))
    if last:
        import datetime as _dt
        _l=last.replace('Z','+00:00')
        try: _t=_dt.datetime.fromisoformat(_l)
        except ValueError: _t=_dt.datetime.strptime(last[:19],'%Y-%m-%dT%H:%M:%S').replace(tzinfo=_dt.timezone.utc)
        if _t.tzinfo is None: _t=_t.replace(tzinfo=_dt.timezone.utc)
        age=(_dt.datetime.now(_dt.timezone.utc)-_t).days
        assert age>=30, 'photo page reused within 30 days (last use %s)' % last
assert ph['key']==spec['photo'], 'photo key mismatch'
shutil.copyfile(spec['imgSrc'],str(site/ph['src']))
d['photos'][ph['key']]={k:ph[k] for k in ('src','alt','pos','who','who_en','who_fr','author','author_en','license','page')}
d['news'].insert(0,a); d['updatedAt']=now
p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
print('added',a['id'],a['title'])
