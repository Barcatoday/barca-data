# -*- coding: utf-8 -*-
import json, re, html

raw = open('/downloads/barca-analysis-2026-12-26-4d8b157e.html', encoding='utf-8').read()
paras = [html.unescape(re.sub('<[^>]+>', '', p)).strip() for p in re.findall(r'<p>(.*?)</p>', raw, re.S)]
paras = [p for p in paras if p]
footer = ('«برشلونة اليوم» — تحليل خاص · المصادر: الموقع الرسمي لبرشلونة، ماركا، الجزيرة، راديو ماركا، '
          'موندو ديبورتيفو، ESPN')
body = '\n\n'.join(paras + [footer])

summary = ('أراوخو لعب 1,491 دقيقة على سبيل الإعارة مع ليفربول هذا الموسم وبند شراء بـ55 مليون يورو يُفعّل صيف 2027، '
           'في مقابل 3,975 دقيقة لكوبارسي في 2026، أكثر من أي لاعب ميداني؛ ومع احتمال رحيل كريستنسن في الصيف نفسه، '
           'يصبح السؤال الحقيقي من يلعب بجانب كوبارسي لا قيمة البند.')

spec = {
 "id": "617",
 "category": "تحليل",
 "date": "السبت 26 ديسمبر 2026",
 "source": ("«برشلونة اليوم» — تحليل خاص · المصادر: الموقع الرسمي لبرشلونة، ماركا، الجزيرة، راديو ماركا، "
            "موندو ديبورتيفو، ESPN"),
 "photo": "s617",
 "photoMeta": {
  "key": "s617",
  "src": "photos/s617.jpg",
  "alt": "واجهة ملعب كامب نو في يوم مباراة — صورة توضيحية",
  "pos": "50% 50%",
  "who": "واجهة ملعب كامب نو في يوم مباراة — صورة توضيحية",
  "who_en": "The Camp Nou facade on a matchday - illustrative image",
  "who_fr": "La facade du Camp Nou un jour de match - image d'illustration",
  "author": "Ank Kumar",
  "author_en": "Ank Kumar",
  "license": "CC BY-SA 4.0",
  "page": "https://commons.wikimedia.org/wiki/File:FC_Barcelona-_Camp_Nou_on_a_matchday_(Ank_Kumar)_04.jpg"
 },
 "imgSrc": "/downloads/s617_c.jpg",
 "langs": [""],
 "title": {"": "تحليل: أراوخو بـ55 مليون... وبرشلونة يقرر من يلعب بجانب كوبارسي في 2027"},
 "summary": {"": summary},
 "body": {"": body},
}

open('kit/art617.json', 'w', encoding='utf-8').write(json.dumps(spec, ensure_ascii=False, indent=1))
print('paras', len(paras), 'body chars', len(body))
