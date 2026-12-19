import datetime,json,shutil
from pathlib import Path
p=Path('content.json'); d=json.loads(p.read_text()); now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

a={'id':'448','category':'مباريات','date':'السبت 19 ديسمبر 2026','at':now,'photo':'cn448','source':'«موندو ديبورتيفو»'}
v={
'':('«موندو ديبورتيفو»: فليك يعتمد تشكيلته الأقوى لختام 2026 أمام ريال سوسيداد',
'أعلن هانسي فليك تشكيل برشلونة لمواجهة ريال سوسيداد الليلة في كامب نو، بأربعة تغييرات في الخطوط الأمامية والخلفية عن مباراة الكأس أمام سرقسطة، إذ عاد كوبارسي وإريك غارسيا وجيرارد مارتن إلى الدفاع ورودري إلى الوسط ورافينيا إلى الهجوم.',
'يختتم برشلونة عام 2026 بمواجهة ريال سوسيداد في ملعب سبوتيفاي كامب نو، وقرر المدرب الألماني هانسي فليك العودة إلى تشكيلته الأقوى بعد أن أراح عددًا من لاعبيه في مباراة الكأس أمام ريال سرقسطة، بحسب «موندو ديبورتيفو».',
'وجاء التشكيل على النحو التالي: خوان غارسيا في المرمى، وكوندي وكوبارسي وإريك غارسيا وجيرارد مارتن في الدفاع، ورودري وأولمو وفيرمين في الوسط، وأدييمي ورافينيا وغوردون في الهجوم، فيما ضمّت قائمة البدلاء ليفاكوفيتش وتشيزني وبريان فارينياس وإسبارت وبالدي وكانسيلو وغافي وبرنال وغابرييل جيسوس وأليكس كامبوس.',
'وفي الدفاع، عاد كوندي إلى مركز الظهير الأيمن بعد أن لعب في العمق في المباراة الأخيرة، وشارك جيرارد مارتن في الظهير الأيسر، بينما ابتعد بريان فارينياس وبالدي إلى مقاعد البدلاء، مع بقاء إريك غارسيا وكوبارسي في قلب الدفاع.',
'وفي الوسط، ظهر رودري كركيزة أساسية إلى جانب أولمو وفيرمين لوبيز، في غياب بيدري عن التشكيل الأساسي رغم جاهزيته، إذ فضّل فليك عدم دفعه إلى المشاركة من البداية، فيما يقود رافينيا الهجوم بصفته قائد الفريق في مركز رأس الحربة، ويحيط به أدييمي على اليمين لتعويض غياب المصاب لامين يامال وغوردون على اليسار.'),
'_en':('Mundo Deportivo: Flick picks his strongest XI to close 2026 against Real Sociedad',
'Hansi Flick has named the Barcelona side to face Real Sociedad tonight at Camp Nou, with changes across defence and attack from the Copa del Rey match against Zaragoza as Cubarsi, Eric Garcia, Gerard Martin, Rodri and Raphinha all return.',
'Barcelona close 2026 against Real Sociedad at Spotify Camp Nou, and the German coach Hansi Flick decided to return to his strongest eleven after resting several players for the Copa del Rey tie against Real Zaragoza, according to Mundo Deportivo.',
'The line-up is: Joan Garcia in goal; Kounde, Cubarsi, Eric Garcia and Gerard Martin in defence; Rodri, Olmo and Fermin in midfield; Adeyemi, Raphinha and Gordon up front. The bench contains Livakovic, Szczesny, Brian Farinas, Espart, Balde, Cancelo, Gavi, Bernal, Gabriel Jesus and Alex Campos.',
'In defence, Kounde returns to right-back after playing centrally in the last match, Gerard Martin comes in at left-back, Brian Farinas and Balde drop to the bench, and Eric Garcia and Cubarsi stay together in the centre.',
'In midfield Rodri anchors alongside Olmo and Fermin Lopez, with Pedri fit but left out of the starting eleven because Flick chose not to rush him back, while Raphinha leads the attack as captain through the middle with Adeyemi on the right covering for the injured Lamine Yamal and Gordon on the left.'),
'_fr':('Mundo Deportivo : Flick aligne son onze le plus fort pour clore 2026 face à la Real Sociedad',
'Hansi Flick a annoncé la composition du Barça pour affronter la Real Sociedad ce soir au Camp Nou, avec des changements en défense et en attaque par rapport au match de Coupe contre Saragosse : Cubarsi, Eric Garcia, Gerard Martin, Rodri et Raphinha reviennent.',
'Le Barça termine 2026 face à la Real Sociedad au Spotify Camp Nou, et l\u2019entraîneur allemand Hansi Flick a choisi de revenir à son onze le plus fort après avoir ménagé plusieurs joueurs lors du match de Coupe du Roi contre Saragosse, selon Mundo Deportivo.',
'La composition est la suivante : Joan Garcia dans les buts ; Kounde, Cubarsi, Eric Garcia et Gerard Martin en défense ; Rodri, Olmo et Fermin au milieu ; Adeyemi, Raphinha et Gordon en attaque. Le banc comprend Livakovic, Szczesny, Brian Farinas, Espart, Balde, Cancelo, Gavi, Bernal, Gabriel Jesus et Alex Campos.',
'En défense, Kounde retrouve le poste de latéral droit après avoir joué dans l\u2019axe lors du dernier match, Gerard Martin occupe le couloir gauche, Brian Farinas et Balde passent sur le banc, tandis qu\u2019Eric Garcia et Cubarsi restent associés dans l\u2019axe.',
'Au milieu, Rodri sert de pivot aux côtés d\u2019Olmo et Fermin Lopez, Pedri étant apte mais laissé hors du onze de départ parce que Flick n\u2019a pas voulu le relancer trop vite, tandis que Raphinha mène l\u2019attaque en capitaine dans l\u2019axe, avec Adeyemi à droite pour compenser l\u2019absence de Lamine Yamal, blessé, et Gordon à gauche.'),
'_arz':('«موندو ديبورتيفو»: فليك نزل بتشكيلته الأقوى عشان يقفل 2026 قدام ريال سوسيداد',
'هانسي فليك أعلن تشكيل برشلونة لماتش ريال سوسيداد الليلة في كامب نو، وفيه تغييرات في الدفاع والهجوم عن ماتش الكأس قدام سرقسطة، رجع فيها كوبارسي وإريك غارسيا وجيرارد مارتن ورودري ورافينيا.',
'برشلونة بيقفل 2026 بماتش قدام ريال سوسيداد في ملعب سبوتيفاي كامب نو، والمدرب الألماني هانسي فليك قرر يرجع لتشكيلته الأقوى بعد ما ريح كذا لاعب في ماتش الكأس قدام ريال سرقسطة، حسب «موندو ديبورتيفو».',
'والتشكيل بقى كده: خوان غارسيا في الجول، وكوندي وكوبارسي وإريك غارسيا وجيرارد مارتن في الدفاع، ورودري وأولمو وفيرمين في الوسط، وأدييمي ورافينيا وغوردون في الهجوم، والبدلاء: ليفاكوفيتش وتشيزني وبريان فارينياس وإسبارت وبالدي وكانسيلو وغافي وبرنال وغابرييل جيسوس وأليكس كامبوس.',
'وفي الدفاع، كوندي رجع لمركز الظهير اليمين بعد ما لعب في العمق في الماتش اللي فات، وجيرارد مارتن نزل الظهير الشمال، وبريان فارينياس وبالدي راحوا القعدة، وإريك غارسيا وكوبارسي فاضلين في قلب الدفاع.',
'وفي الوسط، رودري ظهر ركيزة أساسية جنب أولمو وفيرمين لوبيز، وبيدري غايب عن الأساسي رغم إنه جاهز، لأن فليك ماحبش يدفعه يلعب من الأول، ورافينيا بيقود الهجوم كقائد في مركز رأس الحربة، وجنبه أدييمي على اليمين عشان يعوّض غياب لامين يامال المصاب وغوردون على الشمال.'),
'_ary':('«موندو ديبورتيفو»: فليك نزل بأقوى تشكيلة ديالو باش يسد 2026 قدام ريال سوسيداد',
'هانسي فليك علن التشكيلة ديال برشلونة لماتش ريال سوسيداد الليلة فكامب نو، وفيها تبديلات فالهجوم والدفاع على الماتش ديال الكأس قدام سرقسطة، رجعو فيها كوبارسي وإريك غارسيا وجيرارد مارتن ورودري ورافينيا.',
'برشلونة كيسد 2026 بماتش قدام ريال سوسيداد فملعب سبوتيفاي كامب نو، والمدرب الألماني هانسي فليك قرر يرجع للتشكيلة الأقوى ديالو من بعد ما ريح بزاف من اللاعبين فماتش الكأس قدام ريال سرقسطة، حسب «موندو ديبورتيفو».',
'والتشكيلة هي: خوان غارسيا فالمعركة، وكوندي وكوبارسي وإريك غارسيا وجيرارد مارتن فالدفاع، ورودري وأولمو وفيرمين فالوسط، وأدييمي ورافينيا وغوردون فالهجوم، والبدلاء: ليفاكوفيتش وتشيزني وبريان فارينياس وإسبارت وبالدي وكانسيلو وغافي وبرنال وغابرييل جيسوس وأليكس كامبوس.',
'وفالدفاع، كوندي رجع لمركز الظهير اليمين من بعد ما لعب فالعمق فالماتش اللي فات، وجيرارد مارتن نزل الظهير اليسر، وبريان فارينياس وبالدي مشاو للبنك، وإريك غارسيا وكوبارسي بقاو فقلب الدفاع.',
'وفالوسط، رودري بان ركيزة أساسية حدى أولمو وفيرمين لوبيز، وبيدري غايب على الأساسي ولو كان جاهز، حيتاش فليك ما بغاش يدفعو يلعب من اللول، ورافينيا كيقود الهجوم بحال قائد فرأس الحربة، وحداه أدييمي فاليمين باش يعوض الغياب ديال لامين يامال المصاب وغوردون فاليسر.'),
'_arq':('«موندو ديبورتيفو»: فليك نزل بأقوى تشكيلة تاعو باش يسد 2026 قدام ريال سوسيداد',
'هانسي فليك علن التشكيلة تاع برشلونة لماتش ريال سوسيداد الليلة في كامب نو، وفيها تبديلات في الهجوم والدفاع على الماتش تاع الكأس قدام سرقسطة، رجعو فيها كوبارسي وإريك غارسيا وجيرارد مارتن ورودري ورافينيا.',
'برشلونة يسد 2026 بماتش قدام ريال سوسيداد في ملعب سبوتيفاي كامب نو، والمدرب الألماني هانسي فليك قرر يرجع للتشكيلة الأقوى تاعو من بعد ما ريح بزاف من اللاعبين في ماتش الكأس قدام ريال سرقسطة، حسب «موندو ديبورتيفو».',
'والتشكيلة هي: خوان غارسيا في المرمى، وكوندي وكوبارسي وإريك غارسيا وجيرارد مارتن في الدفاع، ورودري وأولمو وفيرمين في الوسط، وأدييمي ورافينيا وغوردون في الهجوم، والبدلاء: ليفاكوفيتش وتشيزني وبريان فارينياس وإسبارت وبالدي وكانسيلو وغافي وبرنال وغابرييل جيسوس وأليكس كامبوس.',
'وفي الدفاع، كوندي رجع لمركز الظهير اليمين من بعد ما لعب في العمق في الماتش اللي فات، وجيرارد مارتن نزل الظهير اليسر، وبريان فارينياس وبالدي مشاو للبنك، وإريك غارسيا وكوبارسي بقاو في قلب الدفاع.',
'وفي الوسط، رودري بان ركيزة أساسية حدى أولمو وفيرمين لوبيز، وبيدري غايب على الأساسي ولو كان جاهز، حيتاش فليك ما بغاش يدفعو يلعب من اللول، ورافينيا يقود الهجوم بحال قائد في رأس الحربة، وحداه أدييمي في اليمين باش يعوض الغياب تاع لامين يامال المصاب وغوردون في اليسر.')}
for s,(title,summary,*body) in v.items(): a.update({'title'+s:title,'summary'+s:summary,'body'+s:body})
page='https://commons.wikimedia.org/wiki/File:Camp_Nou_tijdens_de_laatste_wedstrijd_v%C3%B3%C3%B3r_de_verbouwingen_op_28_mei_2023.jpg'
assert all(str(n['id'])!='448' for n in d['news']) and all(x.get('page')!=page for x in d['photos'].values())
shutil.copyfile('/tmp/cn448.jpg','photos/cn448.jpg')
d['photos']['cn448']={'src':'photos/cn448.jpg','alt':'ملعب كامب نو ليلًا قبل انطلاق مباراة','pos':'50% 50%','who':'ملعب كامب نو ليلًا قبل انطلاق مباراة (صورة أرشيفية من مايو 2023)','who_en':'Camp Nou at night before kick-off (archive photo from May 2023)','who_fr':'Le Camp Nou de nuit avant le coup d\u2019envoi (photo d\u2019archive de mai 2023)','author':'JaflaumS05','author_en':'JaflaumS05','license':'CC BY-SA 4.0','page':page}
d['news'].insert(0,a); d['updatedAt']=now
p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')

# rival draft: Atletico referee appointment
rp=Path('kit/rivals-drafts.json'); rd=json.loads(rp.read_text(encoding='utf-8'))
href='https://www.mundodeportivo.com/futbol/atletico-madrid/20261219/1004265036/atletico-reencuentra-juan-martinez-munuera.html'
if all(x.get('href')!=href for x in rd):
    rd.insert(0,{'team':'atletico','source':'Mundo Deportivo','at':'2026-12-19T18:46:00Z','comp':'الدوري الإسباني','href':href,
    'title':'خوان مارتينيز مونويرا حكمًا لمواجهة سيلتا وأتلتيكو في بالايدوس',
    'summary':'أعلن الاتحاد الإسباني تعيين الحكم الدولي خوان مارتينيز مونويرا لمواجهة سيلتا فيغو وأتلتيكو مدريد غدًا في بالايدوس، وهي المرة الثانية التي يدير فيها مباراة للأتلتيكو هذا الموسم بعد فوزه 3-0 في أنويتا.',
    'body':[
     'أصبح رسميًا الحكم الذي سيدير مباراة الغد بين سيلتا فيغو وأتلتيكو مدريد في ملعب بالايدوس، وهو الدولي الإسباني خوان مارتينيز مونويرا، بحسب «موندو ديبورتيفو».',
     'وهي المرة الأولى التي يدير فيها مباراة لسيلتا هذا الموسم، والثانية للأتلتيكو بعد أن قاد فوزه 3-0 على ريال سوسيداد في أنويتا، كما أنها المباراة التاسعة له في الليجا هذا الموسم، وقد عُيّن أيضًا لكلاسيكو كامب نو بين برشلونة وريال مدريد.',
     'وأدار مارتينيز مونويرا 39 مباراة للأتلتيكو في الدرجة الأولى، وهو ثالث فريق يدير له مباريات أكثر بعد ريال مدريد وأتلتيك بلباو، وحصيلته معه 24 فوزًا و8 تعادلات و7 هزائم، وآخر مباراة قبل هذا الموسم كانت الفوز 4-0 على برشلونة في ذهاب نصف نهائي كأس الملك الموسم الماضي.',
     'أما مع سيلتا فقد أدار 38 مباراة بحصيلة 16 فوزًا و10 تعادلات و12 هزيمة، وآخر مرة كانت في نوفمبر 2025 حين قاد فوزه 1-0 على ألافيس في مينديزوروتزا، على أن يكون راؤول غونزاليس في غرفة الفيديو (VAR).']})
    rp.write_text(json.dumps(rd,ensure_ascii=False,indent=1),encoding='utf-8')
print('ok')
