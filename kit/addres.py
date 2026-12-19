import json,sys
from pathlib import Path
site=Path(sys.argv[1]); spec=json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
p=site/'content.json'; d=json.loads(p.read_text(encoding='utf-8'))
assert all(str(r['id'])!=str(spec['id']) for r in d['results']), 'result id already used'
d['results'].insert(0,spec)
p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
print('result added',spec['id'],spec['home'],spec['score'],spec['away'])
