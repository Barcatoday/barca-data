import json, re, html

raw = open('/downloads/barca-analysis-2026-12-24-6980908b.html', encoding='utf-8').read()
paras = [html.unescape(re.sub('<[^>]+>', '', p)).strip() for p in re.findall(r'<p>(.*?)</p>', raw, re.S)]
paras = [p for p in paras if p]
footer = '«برشلونة اليوم» — تحليل خاص · المصادر: الموقع الرسمي لبرشلونة، موندو ديبورتيفو، ESPN، ماركا'
body = '\n\n'.join(paras + [footer])

summary = ('لعب برشلونة 57 مباراة رسمية في 2026 ولم يتعادل إلا في واحدة منها، وأنهى الليغا بـ38 مباراة و33 فوزًا و99 نقطة '
           'بلا أي تعادل، بحسب الموقع الرسمي للنادي و«موندو ديبورتيفو»؛ قراءة في ثمن غياب التعادل، وفي اختبار يناير أمام '
           'إسبانيول وخيخون وأوساسونا بخط دفاعي ناقص.')

spec = {
 "id": "568",
 "category": "تحليل",
 "date": "الخميس 24 ديسمبر 2026",
 "source": "«برشلونة اليوم» — تحليل خاص",
 "photo": "cn568",
 "photoMeta": {
  "key": "cn568",
  "src": "photos/cn568.jpg",
  "alt": "مدرجات كامب نو — صورة أرشيفية من 2015",
  "pos": "50% 45%",
  "who": "مدرجات كامب نو — صورة أرشيفية من 2015",
  "who_en": "The Camp Nou stands, archive image from 2015",
  "who_fr": "Les tribunes du Camp Nou, image d'archive de 2015",
  "author": "Dawid Skalec",
  "author_en": "Dawid Skalec",
  "license": "CC BY-SA 4.0",
  "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_-_Qatar_Airways.JPG"
 },
 "imgSrc": "/downloads/cn568_c.jpg",
 "langs": [""],
 "title": {"": "تحليل: 57 مباراة وتعادل واحد... ماذا يعني أن برشلونة نسي التعادل في 2026؟"},
 "summary": {"": summary},
 "body": {"": body}
}

open('kit/art568.json', 'w', encoding='utf-8').write(json.dumps(spec, ensure_ascii=False, indent=1))
print('paras', len(paras), 'chars', len(body))
