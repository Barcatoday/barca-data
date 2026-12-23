import json, re, html

raw = open('/downloads/barca-analysis-2026-12-23-f1b8c76a.html', encoding='utf-8').read()
paras = [html.unescape(re.sub('<[^>]+>', '', p)).strip() for p in re.findall(r'<p>(.*?)</p>', raw, re.S)]
paras = [p for p in paras if p]
footer = '«برشلونة اليوم» — تحليل خاص · المصادر: موندو ديبورتيفو، الموقع الرسمي لبرشلونة، ESPN، AS، ماركا'
body = '\n\n'.join(paras + [footer])

summary = ('استخدم هانسي فليك 17 تركيبة دفاعية مختلفة في 25 مباراة رسمية هذا الموسم، ومع ذلك استقبل برشلونة 18 هدفًا '
           'في 18 مباراة بالليغا وحافظ على نظافة شباكه في 20 مباراة من 57 في 2026؛ قراءة في كيف بقي الخط الخلفي واقفًا '
           'مع كل هذا التغيير، ولماذا لم يبق أمام فليك في ديربي إسبانيول سوى خط واحد: كوندي وكوبارسي وإريك غارسيا وكانسيلو.')

spec = {
 "id": "543",
 "category": "تحليل",
 "date": "الأربعاء 23 ديسمبر 2026",
 "source": "«برشلونة اليوم» — تحليل خاص",
 "photo": "cub543",
 "photoMeta": {
  "key": "cub543",
  "src": "photos/cub543.jpg",
  "alt": "باو كوبارسي بقميص إسبانيا بعد نهائي كأس العالم 2026",
  "pos": "50% 30%",
  "who": "باو كوبارسي",
  "who_en": "Pau Cubarsi",
  "who_fr": "Pau Cubarsi",
  "author": "Bryan Berlin",
  "author_en": "Bryan Berlin",
  "license": "CC BY-SA 4.0",
  "page": "https://commons.wikimedia.org/wiki/File:Pau_Cubarsi_Argentina_v_Spain_19_July_2026-287.jpg"
 },
 "imgSrc": "/downloads/cub543_c.jpg",
 "langs": [""],
 "title": {"": "تحليل: 17 تركيبة دفاعية في 25 مباراة... والحل الوحيد أمام فليك في الديربي هو خط سيلتا"},
 "summary": {"": summary},
 "body": {"": body}
}
open('kit/art543.json', 'w', encoding='utf-8').write(json.dumps(spec, ensure_ascii=False, indent=1))
print('paras', len(paras), 'body chars', len(body))
