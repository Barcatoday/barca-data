# -*- coding: utf-8 -*-
"""تحديث خبر منشور بدل نشر خبر ثانٍ عن القصة نفسها في اليوم نفسه.

Usage:
  python3 kit/updateart.py /downloads/bw 620 kit/upd620.json

ملف التحديث:
{
 "note": {"": "تحديث ...", "_en": "...", "_fr": "...", "_arz": "...", "_ary": "...", "_arq": "..."},
 "title": {"": "...", "_en": "..."}        # اختياري: عنوان جديد إن تغيّر الخط
 "bump": true                              # افتراضيًا يرفع الخبر لأول القائمة
}
يضيف الفقرة في نهاية كل جسم لغة، ويحدّث at و updatedAt، ويعيد ترتيب القائمة.
"""
import json, sys, datetime
from pathlib import Path

site = Path(sys.argv[1])
art_id = str(sys.argv[2])
spec = json.loads(Path(sys.argv[3]).read_text(encoding='utf-8'))

p = site / 'content.json'
d = json.loads(p.read_text(encoding='utf-8'))
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

pool = d['news'] + d.get('analysis', [])
target = next((n for n in pool if str(n.get('id')) == art_id), None)
assert target, 'article %s not found' % art_id

note = spec['note']
for suf, text in note.items():
    key = 'body' + suf
    assert key in target, 'article has no %s' % key
    target[key] = (target[key].rstrip() + '\n\n' + text.strip())

if spec.get('title'):
    for suf, text in spec['title'].items():
        target['title' + suf] = text

target['at'] = now
if spec.get('bump', True) and target in d['news']:
    d['news'].remove(target)
    d['news'].insert(0, target)
d['updatedAt'] = now

p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
print('updated', art_id, 'langs', len(note), 'at', now)
