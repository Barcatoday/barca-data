import json, re, html

raw = open('/downloads/barca-analysis-2026-12-25-15410e74.html', encoding='utf-8').read()
paras = [html.unescape(re.sub('<[^>]+>', '', p)).strip() for p in re.findall(r'<p>(.*?)</p>', raw, re.S)]
paras = [p for p in paras if p]
footer = '«برشلونة اليوم» — تحليل خاص · المصادر: موندو ديبورتيفو، الموقع الرسمي لبرشلونة، ESPN'
body = '\n\n'.join(paras + [footer])

summary = ('فيرمين لوبيز ثالث هدّافي برشلونة هذا الموسم بـ12 هدفًا من وسط الملعب (10 في الليغا وهدفان في دوري الأبطال) '
           'و18 هدفًا في 2026 بحسب الموقع الرسمي للنادي؛ قراءة في نوع الهدف لا عدده، ولماذا يصبح أهم ورقة لهانزي فليك في يناير '
           'مع غياب لامين جمال ورقابة على رافينيا، قبل ثلاث مباريات في تسعة أيام تبدأ بديربي إسبانيول.')

spec = {
 "id": "594",
 "category": "تحليل",
 "date": "الجمعة 25 ديسمبر 2026",
 "source": "«برشلونة اليوم» — تحليل خاص",
 "photo": "cn594",
 "photoMeta": {
  "key": "cn594",
  "src": "photos/cn594.jpg",
  "alt": "نفق لاعبي كامب نو بشعار النادي — صورة أرشيفية",
  "pos": "50% 45%",
  "who": "نفق لاعبي كامب نو بشعار النادي — صورة أرشيفية",
  "who_en": "The Camp Nou players' tunnel with the club crest, archive image",
  "who_fr": "Le tunnel des joueurs du Camp Nou avec le blason du club, image d'archive",
  "author": "MARIA ROSA FERRE",
  "author_en": "Maria Rosa Ferre",
  "license": "CC BY-SA 2.0",
  "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_(Barcelona)_-_5.jpg"
 },
 "imgSrc": "/downloads/s594_c.jpg",
 "langs": [""],
 "title": {"": "تحليل: 12 هدفًا من وسط الملعب... لماذا يصبح فيرمين أهم ورقة لفليك في يناير؟"},
 "summary": {"": summary},
 "body": {"": body}
}

open('kit/art594.json', 'w', encoding='utf-8').write(json.dumps(spec, ensure_ascii=False, indent=1))
print('paras', len(paras), 'chars', len(body))
