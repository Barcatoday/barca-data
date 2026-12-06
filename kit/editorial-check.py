#!/usr/bin/env python3
"""بوابة النشر التحريرية (انظر kit/editorial-rules.md).

أي خبر حديث في content.json عنوانه يقرر غياب لاعب عن مباراة أو توفره أو عودته
يجب أن يحمل حقل evidence، لأن ادعاء الغياب أو التوفر لا يُنشر على سطر صحفي
واحد: يحتاج بيان النادي أو تقرير الحصة التدريبية.

القيم المقبولة: club | official | training | match
الاستخدام: python3 kit/editorial-check.py <siteDir> [ساعات الفحص، الافتراضي 10]
"""
import datetime
import json
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
WINDOW = int(sys.argv[2]) if len(sys.argv) > 2 else 10
OK = {'club', 'official', 'training', 'match'}

# ادعاء صريح فقط: صيغ حازمة تخص مباراة. الصيغ المتحفظة (يقترب، مرجح، قد) لا تُحجز.
FIRM = re.compile(r'لن يشارك|لن يلعب|لن يكون متاح|يغيب عن|غيابه عن|يفوّت|يفوت|بعيد عن'
                  r'|متاح ل|جاهز ل|يعود إلى|العودة إلى')
HEDGE = re.compile(r'يقترب|مرجح|قد |احتمال|شك|منتظر')

now = datetime.datetime.now(datetime.timezone.utc)
cut = now - datetime.timedelta(hours=WINDOW)

c = json.load(open(ROOT + '/content.json', encoding='utf-8'))
bad = []
for n in c.get('news', []):
    try:
        t = datetime.datetime.fromisoformat((n.get('at') or '').replace('Z', '+00:00'))
    except ValueError:
        continue
    if t < cut:
        continue
    title = (n.get('title') or '')
    if not FIRM.search(title) or HEDGE.search(title):
        continue
    if (n.get('evidence') or '').strip().lower() in OK:
        continue
    bad.append((n.get('id'), title))

if bad:
    print('editorial-check: BLOCKED — خبر يقرر غيابًا أو توفرًا دون مصدر مؤكد (evidence):')
    for i, t in bad:
        print('  #%s %s' % (i, t))
    print('  أضف evidence: club | official | training | match بعد التحقق من بيان النادي أو تقرير الحصة.')
    sys.exit(3)
print('editorial-check: ok')
