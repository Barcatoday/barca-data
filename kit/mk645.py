# -*- coding: utf-8 -*-
import json, re, pathlib
html = pathlib.Path('/downloads/barca-analysis-2026-12-28-48e26388.html').read_text(encoding='utf-8')
paras = re.findall(r'<p>(.*?)</p>', html, re.S)
paras = [re.sub(r'\s+', ' ', p).strip() for p in paras]
footer = "«برشلونة اليوم» — تحليل خاص · المصادر: لافانغوارديا، الجزيرة، 3CAT، مانيجينغ بارسا نقلًا عن فيشاخيس، ESPN"
body = "\n\n".join(paras + [footer])
s = {
 "id": "645",
 "category": "تحليل",
 "date": "الاثنين 28 ديسمبر 2026",
 "source": "«برشلونة اليوم» — تحليل خاص · المصادر: لافانغوارديا، الجزيرة، 3CAT، مانيجينغ بارسا نقلًا عن فيشاخيس، ESPN",
 "photo": "obres0925", "photoMeta": {"key": "obres0925", "src": "photos/obres0925.jpg", "alt": "أعمال تجديد ملعب كامب نو في سبتمبر 2025 — صورة أرشيفية", "pos": "50% 50%", "who": "أعمال تجديد ملعب كامب نو — صورة أرشيفية", "who_en": "Camp Nou renovation works - archive image", "who_fr": "Travaux de renovation du Camp Nou - image d archive", "author": "Pere prlpz", "author_en": "Pere prlpz", "license": "CC BY-SA 4.0", "page": "https://commons.wikimedia.org/wiki/File:Obres_del_Camp_Nou_-_20250929_155936.jpg"}, "imgSrc": "/tmp/obres0925_src.jpg", "langs": [""],
 "title": {"": "تحليل: سقف كامب نو قد يكلف 100 مليون يورو... وهذا هو الرقم الذي يفسر سوق برشلونة"},
 "summary": {"": "تأجيل تركيب سقف كامب نو يضع برشلونة أمام موسم كامل في مونتجويك، وهو ما يكلفه نحو 100 مليون يورو من التذاكر ومنتجات كبار الشخصيات، بحسب «لافانغوارديا». هذا الرقم، لا المواعيد، هو ما يفسر رفض تخفيض أراوخو عن 55 مليون يورو وإغلاق يناير، ويجعل خطة صيف 2027 الواقعية هي النواة الحالية ومدافع أساسي واحد وبيع أصل كبير."},
 "body": {"": body},
}
pathlib.Path('kit/art645.json').write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding='utf-8')
print('paras', len(paras), 'chars', len(body))
