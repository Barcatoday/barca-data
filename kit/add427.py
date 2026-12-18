import datetime
import json
import shutil
from pathlib import Path
from urllib.parse import unquote

p = Path('content.json')
d = json.loads(p.read_text())
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
a = {'id':'427','category':'النادي','date':'الجمعة 18 ديسمبر 2026','at':now,'photo':'cn427','source':'«بارسا يونيفيرسال» نقلًا عن «بارسا ريزيرفات» عبر «سبورت»'}
versions = {
'': (
'برشلونة يدرس طلب خوض أول ثلاث جولات من الليغا خارج أرضه في موسم 2027-28',
'حفل في مونتجويك يوم 1 سبتمبر 2027 قد يدفع برشلونة إلى طلب خوض أول ثلاث مباريات في الدوري خارج أرضه. الطلب قيد الإعداد بحسب التقرير، ولم تُعلن موافقة الرابطة.',
'كشف برنامج «بارسا ريزيرفات»، بحسب ما نقل موقع «بارسا يونيفيرسال» عن صحيفة «سبورت»، أن برشلونة يدرس طلب خوض أول ثلاث جولات من الدوري الإسباني لموسم 2027-28 خارج أرضه. ويخطط النادي للعودة مؤقتًا إلى ملعب لويس كومبانيس في مونتجويك خلال أعمال تركيب سقف سبوتيفاي كامب نو.',
'المشكلة هذه المرة تتعلق بحفل مقرر في مونتجويك في 1 سبتمبر 2027. وبحسب التقرير، قد يصعب تجهيز الملعب لاستضافة مباراة في عطلة نهاية الأسبوع السابقة للحفل أو التي تليه، لذلك يفكر النادي في طلب ثلاث مباريات متتالية خارج أرضه بدلًا من جولة واحدة. وحتى الآن، لا يعني ذلك أن الرابطة وافقت أو أن الجدول حُسم.',
'أما في دوري أبطال أوروبا، فيتوقع برشلونة بحسب التقرير أن يخوض مبارياته البيتية في مرحلة الدوري على ملعب مونتجويك حتى نهاية يناير، إذ لا يتوقع النادي الحصول على المرونة نفسها من الاتحاد الأوروبي.'),
'_en': (
'Barcelona weigh playing the first three rounds of the 2027-28 La Liga season away',
'A concert at Montjuic on 1 September 2027 could lead Barcelona to ask to play their first three league matches away. The request is reportedly in preparation, and La Liga has not announced approval.',
'Barcelona are considering asking La Liga to schedule their first three matches of the 2027-28 season away, Barca Universal reported, citing Barça Reservat via SPORT. The club plan to move back to the Lluis Companys stadium at Montjuic while the roof is installed at Spotify Camp Nou.',
'The latest complication is a concert due to take place at Montjuic on 1 September 2027. According to the report, staging a home game on the weekend before or after it could be difficult, hence the plan to request three consecutive away fixtures rather than one. That does not mean La Liga has approved the plan or settled the schedule.',
'In the Champions League, the report says Barcelona expect to play their league-phase home games at Montjuic until the end of January, as the club do not expect UEFA to offer the same flexibility.'),
'_fr': (
'Le Barça envisage de jouer les trois premières journées de Liga 2027-28 à l’extérieur',
'Un concert prévu à Montjuïc le 1er septembre 2027 pourrait pousser le Barça à demander de jouer ses trois premiers matches de Liga à l’extérieur. La demande serait en préparation et la Liga n’a pas annoncé d’accord.',
'Le FC Barcelone envisage de demander à la Liga de programmer ses trois premières rencontres de la saison 2027-28 à l’extérieur, rapporte Barca Universal, qui cite Barça Reservat via SPORT. Le club prévoit de retourner provisoirement au stade Lluís Companys, à Montjuïc, pendant la pose du toit du Spotify Camp Nou.',
'Le problème tient à un concert prévu à Montjuïc le 1er septembre 2027. Selon le média, il pourrait être difficile d’y jouer le week-end précédent ou suivant, d’où l’idée de demander trois déplacements de suite plutôt qu’un seul. À ce stade, la Liga n’a pas validé ce plan et le calendrier n’est pas arrêté.',
'En Ligue des champions, le Barça s’attend, selon le même média, à jouer ses matches à domicile de la phase de ligue à Montjuïc jusqu’à la fin janvier, le club ne comptant pas sur la même souplesse de la part de l’UEFA.'),
'_arz': (
'برشلونة بيدرس يطلب يلعب أول 3 جولات من ليغا 2027-28 بره ملعبه',
'حفلة في مونتجويك يوم 1 سبتمبر 2027 ممكن تخلي برشلونة يطلب يلعب أول 3 ماتشات في الدوري بره ملعبه. التقرير بيقول إن الطلب بيتجهز، والرابطة لسه ما أعلنتش موافقتها.',
'برنامج «بارسا ريزيرفات»، بحسب ما نقل موقع «بارسا يونيفيرسال» عن جريدة «سبورت»، قال إن برشلونة بيدرس يطلب من رابطة الدوري الإسباني يلعب أول 3 جولات من موسم 2027-28 بره ملعبه. النادي ناوي يرجع مؤقتًا لملعب لويس كومبانيس في مونتجويك وقت تركيب سقف سبوتيفاي كامب نو.',
'المشكلة المرة دي حفلة متحدد لها يوم 1 سبتمبر 2027 في مونتجويك. حسب التقرير، ممكن يبقى صعب يتلعب ماتش على الملعب في الويك إند اللي قبل الحفلة أو اللي بعدها، وعشان كده النادي بيفكر يطلب 3 ماتشات بره ورا بعض بدل جولة واحدة. ده مش معناه إن الرابطة وافقت أو إن الجدول اتحدد.',
'وفي دوري الأبطال، التقرير بيقول إن برشلونة متوقع يلعب ماتشات مرحلة الدوري اللي على أرضه في مونتجويك لآخر يناير، لأن النادي مش متوقع نفس المرونة من الاتحاد الأوروبي.'),
'_ary': (
'برشلونة كيدرس يطلب يلعب أول 3 دورات من ليغا 2027-28 برا الميدان ديالو',
'حفلة فمونتجويك نهار 1 شتنبر 2027 تقدر تخلي برشلونة يطلب يلعب أول 3 ماتشات فالدوري برا الميدان ديالو. حسب التقرير، النادي كيوجد الطلب والرابطة ما علناتش على الموافقة.',
'برنامج «بارسا ريزيرفات»، حسب ما نقل موقع «بارسا يونيفيرسال» على جريدة «سبورت»، قال بلي برشلونة كيدرس يطلب من رابطة الدوري الإسباني يلعب أول 3 دورات من موسم 2027-28 برا الميدان ديالو. النادي باغي يرجع مؤقتًا لملعب لويس كومبانيس فمونتجويك فوقت تركيب سقف سبوتيفاي كامب نو.',
'المشكل هاد المرة هو حفلة مبرمجة فمونتجويك نهار 1 شتنبر 2027. حسب التقرير، يقدر يكون صعيب يتلعب ماتش تما فنهاية السيمانة قبل الحفلة ولا من بعدها، وداكشي علاش النادي كيفكر يطلب 3 ماتشات برا ورا بعضياتهم عوض دورة وحدة. هادشي ما كيعنيش بلي الرابطة وافقات ولا بلي الجدول تحسم.',
'وفدوري الأبطال، التقرير كيقول بلي برشلونة كيتوقع يلعب ماتشات مرحلة الدوري اللي فالميدان ديالو فمونتجويك حتى لآخر يناير، حيت النادي ما كيتوقعش نفس المرونة من الاتحاد الأوروبي.'),
'_arq': (
'برشلونة يدرس يطلب يلعب أول 3 جولات من ليغا 2027-28 برا ملعبو',
'حفلة في مونتجويك نهار 1 سبتمبر 2027 تقدر تخلي برشلونة يطلب يلعب أول 3 ماتشات في الدوري برا ملعبو. حسب التقرير النادي راه يحضّر الطلب والرابطة ما علنتش على الموافقة.',
'برنامج «بارسا ريزيرفات»، حسب ما نقل موقع «بارسا يونيفيرسال» على جريدة «سبورت»، قال بلي برشلونة راه يدرس يطلب من رابطة الدوري الإسباني يلعب أول 3 جولات من موسم 2027-28 برا ملعبو. النادي ناوي يرجع مؤقتًا لملعب لويس كومبانيس في مونتجويك وقت يركبوا سقف سبوتيفاي كامب نو.',
'المشكل هاذ المرة حفلة مبرمجة في مونتجويك نهار 1 سبتمبر 2027. حسب التقرير يقدر يصعاب يتلعب ماتش تما في عطلة السيمانة قبل الحفلة ولا من بعدها، وعلى هاذ الحساب النادي راه يخمم يطلب 3 ماتشات برا ورا بعضاهم عوض جولة وحدة. هذا ما يعنيش بلي الرابطة وافقت ولا بلي البرنامج تحسم.',
'وفي دوري الأبطال، التقرير يقول بلي برشلونة يتوقع يلعب ماتشات مرحلة الدوري اللي في ملعبو في مونتجويك حتى لآخر جانفي، خاطر النادي ما راهوش يستنى نفس المرونة من الاتحاد الأوروبي.')}
for suffix, (title, summary, *body) in versions.items():
    a.update({'title'+suffix:title,'summary'+suffix:summary,'body'+suffix:body})
page = 'https://commons.wikimedia.org/wiki/File:Estadi_Ol%C3%ADmpic_Llu%C3%ADs_Companys.jpg'
assert not any(str(n['id'])==a['id'] for n in d['news'])
assert not any(unquote(v.get('page','')).replace('%2C',',')==unquote(page) for v in d['photos'].values())
shutil.copyfile('/tmp/cn427.jpg','photos/cn427.jpg')
d['photos']['cn427']={'src':'photos/cn427.jpg','alt':'الواجهة الخارجية لملعب لويس كومبانيس','pos':'50% 50%','who':'الواجهة الخارجية لملعب لويس كومبانيس في مونتجويك، صورة توضيحية مقصوصة','who_en':'Exterior of Lluis Companys stadium, Montjuic (cropped illustrative photo)','who_fr':'Extérieur du stade Lluís Companys à Montjuïc (photo d’illustration recadrée)','author':'Andrew Moore','author_en':'Andrew Moore','license':'CC BY-SA 2.0','page':page}
d['news'].insert(0,a)
d['updatedAt']=now
p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
