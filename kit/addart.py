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
assert all(x.get('page')!=ph['page'] for x in d['photos'].values()), 'photo page already used'
assert ph['key']==spec['photo'], 'photo key mismatch'
shutil.copyfile(spec['imgSrc'],str(site/ph['src']))
d['photos'][ph['key']]={k:ph[k] for k in ('src','alt','pos','who','who_en','who_fr','author','author_en','license','page')}
d['news'].insert(0,a); d['updatedAt']=now
p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
print('added',a['id'],a['title'])
