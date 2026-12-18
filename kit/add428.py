import datetime
import json
import shutil
from pathlib import Path

p = Path('content.json')
d = json.loads(p.read_text())
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
a = {'id':'428','category':'مباريات','date':'الجمعة 18 ديسمبر 2026','at':now,'photo':'cn428','source':'«بارسا يونيفيرسال» و«ماكسيفوت» وموقع برشلونة'}
versions = {
'': (
'رافينيا على بُعد هدف من تجاوز هاري كين في ختام عام برشلونة',
'يدخل رافينيا مواجهة ريال سوسييداد السبت وفي رصيده 41 هدفًا مع برشلونة في 2026، بالتساوي مع هاري كين في ترتيب هدافي أندية الدوريات الأوروبية الخمسة الكبرى.',
'يستضيف برشلونة ريال سوسييداد في سبوتيفاي كامب نو يوم السبت 19 ديسمبر، الساعة 11:00 م بتوقيت مكة، في آخر مبارياته في 2026 بحسب جدول النادي. وتحمل المباراة فرصة لرافينيا للانفراد بالصدارة التهديفية للعام بين لاعبي أندية الدوريات الأوروبية الخمسة الكبرى.',
'بحسب ترتيب موقع «ماكسيفوت» لأهداف الأندية في المسابقات الرسمية، يتساوى رافينيا وهاري كين عند 41 هدفًا لكل منهما منذ بداية العام. وأشار «بارسا يونيفيرسال» إلى أن هدفًا أمام سوسييداد سيرفع رصيد البرازيلي إلى 42، فيما يغيب مهاجم بايرن ميونخ بسبب الإصابة.',
'ويختلف حساب العام الميلادي عن حساب الموسم الجاري: لدى رافينيا 22 هدفًا في 16 مشاركة في الدوري الإسباني هذا الموسم، وخمسة أهداف في خمس مباريات بدوري أبطال أوروبا، بحسب «بارسا يونيفيرسال».'),
'_en': (
'Raphinha is one goal from passing Harry Kane as Barcelona close out 2026',
'Raphinha goes into Saturday’s game against Real Sociedad with 41 club goals for Barcelona in 2026, level with Harry Kane among players at clubs in Europe’s top five leagues.',
'Barcelona host Real Sociedad at Spotify Camp Nou on Saturday 19 December at 11:00 p.m. Mecca time, the club’s final match of 2026 according to their schedule. It gives Raphinha a chance to move clear at the top of the calendar-year scoring table for players at clubs in Europe’s top five leagues.',
'Maxifoot’s table counts club goals in official competitions and has Raphinha and Harry Kane level on 41 apiece for the year. Barca Universal noted that a goal against Sociedad would take the Brazilian to 42, while the Bayern Munich striker is out injured.',
'The calendar-year total is separate from his tally this season: Raphinha has 22 goals in 16 La Liga appearances and five in five Champions League games, according to Barca Universal.'),
'_fr': (
'Raphinha à un but de dépasser Harry Kane pour le dernier match du Barça en 2026',
'Avant d’affronter la Real Sociedad samedi, Raphinha compte 41 buts en club en 2026, à égalité avec Harry Kane parmi les joueurs des cinq grands championnats européens.',
'Le Barça reçoit la Real Sociedad au Spotify Camp Nou samedi 19 décembre à 23 h, heure de La Mecque. C’est son dernier match de 2026, d’après le calendrier du club, et Raphinha peut y prendre seul la tête du classement des buteurs de l’année civile parmi les joueurs des cinq grands championnats européens.',
'Le classement de Maxifoot, qui recense les buts en club en compétition officielle, place Raphinha et Harry Kane à égalité avec 41 buts chacun. Selon Barca Universal, un but contre la Real Sociedad porterait le total du Brésilien à 42, alors que l’attaquant du Bayern Munich est blessé.',
'Le bilan de l’année civile est distinct de celui de la saison : selon Barca Universal, Raphinha compte 22 buts en 16 matches de Liga et cinq en cinq rencontres de Ligue des champions cette saison.'),
'_arz': (
'رافينيا على بُعد جول من إنه يعدّي هاري كين في آخر ماتش لبرشلونة في 2026',
'رافينيا داخل ماتش ريال سوسييداد السبت ومعاه 41 جول مع برشلونة في 2026، بالتساوي مع هاري كين بين لاعيبة أندية الدوريات الأوروبية الخمسة الكبرى.',
'برشلونة هيستضيف ريال سوسييداد في سبوتيفاي كامب نو يوم السبت 19 ديسمبر، الساعة 11:00 م بتوقيت مكة، في آخر ماتش ليه في 2026 حسب جدول النادي. ودي فرصة لرافينيا إنه يبقى لوحده على رأس ترتيب هدافي السنة بين لاعيبة أندية الدوريات الأوروبية الخمسة الكبرى.',
'ترتيب موقع «ماكسيفوت» بيحسب أهداف الأندية في المسابقات الرسمية، وحاطط رافينيا وهاري كين عند 41 جول لكل واحد. وموقع «بارسا يونيفيرسال» قال إن جول قدام سوسييداد هيوصل رافينيا لـ42، في وقت مهاجم بايرن ميونخ غايب بسبب الإصابة.',
'وحساب السنة غير حساب الموسم: رافينيا عنده 22 جول في 16 ماتش في الدوري الإسباني الموسم ده، وخمس أجوان في خمس ماتشات في دوري أبطال أوروبا، حسب «بارسا يونيفيرسال».'),
'_ary': (
'رافينيا خاصو هدف باش يفوت هاري كين فآخر ماتش لبرشلونة فـ2026',
'رافينيا داخل لماتش ريال سوسييداد نهار السبت وعندو 41 هدف مع برشلونة فـ2026، بالتساوي مع هاري كين فترتيب هدافي أندية الدوريات الأوروبية الخمسة الكبار.',
'برشلونة غادي يستقبل ريال سوسييداد فسبوتيفاي كامب نو نهار السبت 19 دجنبر، مع 11:00 م بتوقيت مكة، فآخر ماتش ليه فـ2026 حسب برنامج النادي. وهادي فرصة لرافينيا باش يبقى بوحدو فصدارة هدافي العام بين لاعبي أندية الدوريات الأوروبية الخمسة الكبار.',
'ترتيب «ماكسيفوت» كيحسب أهداف الأندية فالمسابقات الرسمية، وفيه رافينيا وهاري كين متعادلين بـ41 هدف لكل واحد. و«بارسا يونيفيرسال» قال بلي هدف قدام سوسييداد غادي يوصل البرازيلي لـ42، فاش مهاجم بايرن ميونخ غايب بالإصابة.',
'حساب العام ماشي هو حساب الموسم: رافينيا عندو 22 هدف فـ16 ماتش ديال الليغا هاد الموسم وخمسة أهداف فخمس ماتشات فدوري أبطال أوروبا، حسب «بارسا يونيفيرسال».'),
'_arq': (
'رافينيا يحتاج هدف باش يفوت هاري كين في آخر ماتش لبرشلونة في 2026',
'رافينيا داخل لماتش ريال سوسييداد نهار السبت وعندو 41 هدف مع برشلونة في 2026، بالتساوي مع هاري كين بين لاعبي أندية الدوريات الأوروبية الخمسة الكبار.',
'برشلونة يستقبل ريال سوسييداد في سبوتيفاي كامب نو نهار السبت 19 ديسمبر، الساعة 11:00 م بتوقيت مكة، في آخر ماتش ليه في 2026 حسب برنامج النادي. هذي فرصة لرافينيا باش يكون وحدو في صدارة هدافي العام بين لاعبي أندية الدوريات الأوروبية الخمسة الكبار.',
'ترتيب موقع «ماكسيفوت» يحسب أهداف الأندية في المنافسات الرسمية، وفيه رافينيا وهاري كين متعادلين بـ41 هدف لكل واحد. وموقع «بارسا يونيفيرسال» قال بلي هدف قدام سوسييداد يطلّع رصيد البرازيلي لـ42، ومهاجم بايرن ميونخ راه غايب بالإصابة.',
'حساب العام ماشي هو حساب الموسم: رافينيا عندو 22 هدف في 16 ماتش في الليغا هاذ الموسم وخمسة أهداف في خمس ماتشات في دوري أبطال أوروبا، حسب «بارسا يونيفيرسال».')}
for suffix, (title, summary, *body) in versions.items():
    a.update({'title'+suffix:title,'summary'+suffix:summary,'body'+suffix:body})
page = 'https://commons.wikimedia.org/wiki/File:Brazil_vs_Serbia_WC2022_Raphinha_and_Pavlovic.jpg'
assert not any(str(n['id'])==a['id'] for n in d['news'])
assert not any(v.get('page')==page for v in d['photos'].values())
shutil.copyfile('/tmp/cn428.jpg','photos/cn428.jpg')
d['photos']['cn428']={'src':'photos/cn428.jpg','alt':'رافينيا بقميص البرازيل أمام صربيا في مونديال 2022','pos':'50% 50%','who':'رافينيا أمام صربيا في كأس العالم 2022 (صورة أرشيفية مقصوصة)','who_en':'Raphinha against Serbia at the 2022 World Cup (cropped archive photo)','who_fr':'Raphinha contre la Serbie au Mondial 2022 (photo d’archive recadrée)','author':'Hossein Zohrevand','author_en':'Hossein Zohrevand','license':'CC BY 4.0','page':page}
d['news'].insert(0,a)
d['updatedAt']=now
p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
