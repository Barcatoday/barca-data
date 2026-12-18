import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "397",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T08:00:00Z",
 "photo": "cn397",
 "source": "بارسا يونيفرسال (نقلًا عن «سبورت»)",
 "title": "برشلونة: أدييمي يتجاوز التوقعات... وعمل فليك الفردي وراء التحول",
 "summary": "ذكر موقع «بارسا يونيفرسال» نقلًا عن صحيفة «سبورت» أن كاريم أدييمي تجاوز التوقعات منذ انضمامه إلى برشلونة الصيف الماضي مقابل 22 مليون يورو زائد خمسة متغيرات، وأن هانزي فليك عمل معه على التركيز والثبات، وأنه سجل سبعة أهداف وقدّم ست تمريرات حاسمة في 1047 دقيقة بكل المسابقات.",
 "body": [
  "ذكر موقع «بارسا يونيفرسال»، نقلًا عن صحيفة «سبورت»، أن كاريم أدييمي كان أحد ثلاثة تعاقدات أضافها برشلونة إلى الفريق الأول الصيف الماضي، في صفقة جاءت مفاجئة وأُنجزت بسرعة بالاستفادة من وضع عقده مع بوروسيا دورتموند.",
  "وأوضح التقرير أن النادي دفع 22 مليون يورو زائد خمسة ملايين في المتغيرات، وأنه كان ينظر إليه كاستثمار منخفض الكلفة ومرتفع العائد، مع توقع أن يحتاج فترة تأقلم لأن تطوره كان قد توقف في ألمانيا.",
  "وأضاف أن فليك، الذي منح أدييمي أول مباراة مع المنتخب الألماني الأول، عمل بجد على تحسين تركيزه وثباته، وهما نقطتان كانتا تحدّانه سابقًا، وأن التزام اللاعب نفسه كان لافتًا أيضًا.",
  "وأشار إلى أن أدييمي، بعد استبعاده من التوقف الدولي في نوفمبر، بقي في المدينة الرياضية وخاض حصصًا فردية ساعدته على أن يصبح لاعبًا مهمًا في الأسابيع الأخيرة، وأنه سدّ مركز الجناح الأيمن في الفترة التي غاب فيها لامين يامال.",
  "وبحسب التقرير، سجل أدييمي سبعة أهداف وقدّم ست تمريرات حاسمة في 1047 دقيقة فقط في كل المسابقات هذا الموسم، وأسهم في أربعة أهداف في مباريات برشلونة الأربع الأخيرة، مع ملاحظة أن طريقته في خلق الخطورة تختلف تمامًا عن طريقة يامال."
 ],
 "title_en": "Barcelona: Adeyemi exceeding expectations, with Flick's individual work behind the turnaround",
 "summary_en": "Barca Universal, citing Diario SPORT, reported that Karim Adeyemi has exceeded expectations since joining Barcelona last summer for 22 million euros plus five in variables, that Hansi Flick has worked on his concentration and consistency, and that he has seven goals and six assists in 1,047 minutes in all competitions.",
 "body_en": [
  "Barca Universal, citing Diario SPORT, reported that Karim Adeyemi was one of three first-team additions Barcelona made last summer, in a deal that came out of the blue and was wrapped up quickly by taking advantage of his contract situation at Borussia Dortmund.",
  "The report said the club paid 22 million euros plus five million in variables and saw him as a low-cost, high-upside investment, expecting an adaptation period because his development had stagnated in Germany.",
  "It added that Flick, who handed Adeyemi his senior Germany debut, worked hard on improving his concentration and consistency, the two areas that had held him back, and that the player's own commitment was notable too.",
  "It noted that after being overlooked for the November international window Adeyemi stayed at the Ciutat Esportiva and did individual sessions that helped him become an important player in recent weeks, filling the right-wing role in the period when Lamine Yamal was out.",
  "According to the report, Adeyemi has seven goals and six assists in just 1,047 minutes across all competitions this season and has contributed to four goals in Barcelona's last four matches, with the two wingers creating danger in completely different ways."
 ],
 "title_fr": "Barcelone : Adeyemi dépasse les attentes, le travail individuel de Flick derrière la métamorphose",
 "summary_fr": "Barca Universal, citant Diario SPORT, rapporte que Karim Adeyemi dépasse les attentes depuis son arrivée au Barça l'été dernier pour 22 millions d'euros plus cinq de variables, que Hansi Flick a travaillé sa concentration et sa régularité, et qu'il compte sept buts et six passes décisives en 1 047 minutes toutes compétitions confondues.",
 "body_fr": [
  "Barca Universal, citant Diario SPORT, rapporte que Karim Adeyemi a été l'une des trois recrues de l'équipe première du Barça l'été dernier, dans une opération inattendue conclue rapidement en profitant de sa situation contractuelle au Borussia Dortmund.",
  "Le site précise que le club a payé 22 millions d'euros plus cinq de variables et le voyait comme un investissement peu coûteux à fort potentiel, en s'attendant à une période d'adaptation car sa progression s'était arrêtée en Allemagne.",
  "Il ajoute que Flick, qui lui a offert sa première sélection avec l'Allemagne, a travaillé dur sa concentration et sa régularité, les deux aspects qui le freinaient, et que l'engagement du joueur lui-même a été remarquable.",
  "Il note qu'après avoir été écarté lors de la trêve internationale de novembre, Adeyemi est resté à la Ciutat Esportiva et a suivi des séances individuelles qui l'ont aidé à devenir un joueur important ces dernières semaines, en occupant le couloir droit pendant l'absence de Lamine Yamal.",
  "Selon le site, Adeyemi compte sept buts et six passes décisives en seulement 1 047 minutes toutes compétitions confondues cette saison et a participé à quatre buts lors des quatre derniers matches du Barça, les deux ailiers créant le danger de manières totalement différentes."
 ],
 "title_arz": "برشلونة: أدييمي بيتجاوز التوقعات... وشغل فليك الفردي ورا التحول",
 "summary_arz": "موقع «بارسا يونيفرسال» نقلًا عن صحيفة «سبورت» قال إن كاريم أدييمي عدّى التوقعات من ما انضم لبرشلونة الصيف اللي فات مقابل 22 مليون يورو زايد خمسة متغيرات، وإن هانزي فليك اشتغل معاه على التركيز والثبات، وإنه سجل سبعة أهداف وعمل ست تمريرات حاسمة في 1047 دقيقة في كل المسابقات.",
 "body_arz": [
  "موقع «بارسا يونيفرسال»، نقلًا عن صحيفة «سبورت»، قال إن كاريم أدييمي كان واحد من تلات تعاقدات ضافها برشلونة للفريق الأول الصيف اللي فات، في صفقة جت مفاجئة وخلصت بسرعة بالاستفادة من وضع عقده مع بوروسيا دورتموند.",
  "والتقرير وضّح إن النادي دفع 22 مليون يورو زايد خمسة مليون في المتغيرات، وإنه كان شايفه استثمار قليل الكلفة وعالي العائد، مع توقع إنه يحتاج فترة تأقلم لأن تطوره كان وقف في ألمانيا.",
  "وزاد إن فليك، اللي إداله أول ماتش مع المنتخب الألماني الأول، اشتغل جد على تحسين تركيزه وثباته، وهما نقطتين كانوا بيحدوه قبل كده، وإن التزام اللاعب نفسه كان لافت كمان.",
  "وأشار إن أدييمي، بعد ما اتبعد من وقفة نوفمبر الدولية، فضل في المدينة الرياضية وعمل حصص فردية ساعدته إنه يبقى لاعب مهم في الأسابيع الأخيرة، وإنه سدّ مركز الجناح اليمين في الفترة اللي غاب فيها لامين يامال.",
  "وحسب التقرير، أدييمي سجل سبعة أهداف وعمل ست تمريرات حاسمة في 1047 دقيقة بس في كل المسابقات الموسم ده، وأسهم في أربعة أهداف في آخر أربع ماتشات لبرشلونة، مع ملاحظة إن طريقته في خلق الخطورة مختلفة تمامًا عن طريقة يامال."
 ],
 "title_ary": "برشلونة: أدييمي كيتجاوز التوقعات... وشغل فليك الفردي ورا التحول",
 "summary_ary": "موقع «بارسا يونيفرسال» نقلًا على صحيفة «سبورت» قال بلي كاريم أدييمي فات التوقعات من ما انضم لبرشلونة الصيف اللي فات مقابل 22 مليون يورو زايد خمسة متغيرات، وبلي هانزي فليك خدم معاه على التركيز والثبات، وبلي سجل سبعة أهداف وعطى ست تمريرات حاسمة في 1047 دقيقة فكل المسابقات.",
 "body_ary": [
  "موقع «بارسا يونيفرسال»، نقلًا على صحيفة «سبورت»، قال بلي كاريم أدييمي كان واحد من ثلاثة تعاقدات زادهم برشلونة للفريق الأول الصيف اللي فات، فصفقة جات مفاجئة وسالات بسرعة بالاستفادة من وضع عقدو مع بوروسيا دورتموند.",
  "والتقرير وضّح بلي النادي خلص 22 مليون يورو زايد خمسة مليون فالمتغيرات، وبلي كان كيشوفو استثمار قليل الكلفة وعالي العائد، مع توقع بلي غادي يحتاج فترة تأقلم حيت تطورو كان وقف فألمانيا.",
  "وزاد بلي فليك، اللي عطاه أول ماتش مع المنتخب الألماني الأول، خدم بزاف على تحسين التركيز والثبات ديالو، وهما جوج نقط كانو كيحدوه قبل، وبلي التزام اللاعب نفسو كان لافت حتى هو.",
  "وأشار بلي أدييمي، من بعد ما تبعد من وقفة نوفمبر الدولية، بقى فالمدينة الرياضية ودار حصص فردية ساعداتو باش يولّي لاعب مهم فالأسابيع الأخيرة، وبلي سدّ مركز الجناح اليمين فالفترة اللي غاب فيها لامين يامال.",
  "وحسب التقرير، أدييمي سجل سبعة أهداف وعطى ست تمريرات حاسمة ف1047 دقيقة غير فكل المسابقات هاد الموسم، وأسهم فأربعة أهداف فآخر ربعة ماتشات لبرشلونة، مع ملاحظة بلي طريقته فخلق الخطورة مختلفة تمامًا على طريقة يامال."
 ],
 "title_arq": "برشلونة: أدييمي يتجاوز التوقعات... وشغل فليك الفردي ورا التحول",
 "summary_arq": "موقع «بارسا يونيفرسال» نقلًا على صحيفة «سبورت» قال بلي كاريم أدييمي فات التوقعات من ما انضم لبرشلونة الصيف اللي فات مقابل 22 مليون يورو زايد خمسة متغيرات، وبلي هانزي فليك خدم معاه على التركيز والثبات، وبلي سجل سبعة أهداف وعطى ست تمريرات حاسمة في 1047 دقيقة في كل المسابقات.",
 "body_arq": [
  "موقع «بارسا يونيفرسال»، نقلًا على صحيفة «سبورت»، قال بلي كاريم أدييمي كان واحد من ثلاثة تعاقدات زادهم برشلونة للفريق الأول الصيف اللي فات، في صفقة جات مفاجئة وسالات بسرعة بالاستفادة من وضع عقدو مع بوروسيا دورتموند.",
  "والتقرير وضّح بلي النادي خلص 22 مليون يورو زايد خمسة مليون في المتغيرات، وبلي كان يشوفو استثمار قليل الكلفة وعالي العائد، مع توقع بلي غادي يحتاج فترة تأقلم حيت تطورو كان وقف في ألمانيا.",
  "وزاد بلي فليك، اللي عطاه أول ماتش مع المنتخب الألماني الأول، خدم بزاف على تحسين التركيز والثبات تاعو، وهوما زوج نقط كانو كيحدوه قبل، وبلي التزام اللاعب نفسو كان لافت حتى هو.",
  "وأشار بلي أدييمي، من بعد ما تبعد من وقفة نوفمبر الدولية، بقى في المدينة الرياضية ودار حصص فردية ساعداتو باش يولّي لاعب مهم في الأسابيع الأخيرة، وبلي سدّ مركز الجناح اليمين في الفترة اللي غاب فيها لامين يامال.",
  "وحسب التقرير، أدييمي سجل سبعة أهداف وعطى ست تمريرات حاسمة في 1047 دقيقة غير في كل المسابقات هاد الموسم، وأسهم في ربعة أهداف في آخر ربعة ماتشات لبرشلونة، مع ملاحظة بلي طريقته في خلق الخطورة مختلفة تمامًا على طريقة يامال."
 ],
}

d['news'].insert(0, art)
d['photos']['cn397'] = {
 "src": "photos/cn397.jpg",
 "alt": "كاريم أدييمي في أيامه مع سالزبورغ، صورة أرشيفية",
 "pos": "50% 50%",
 "who": "كاريم أدييمي في أيامه مع سالزبورغ (صورة أرشيفية)",
 "who_en": "Karim Adeyemi during his Salzburg days (archive photo)",
 "who_fr": "Karim Adeyemi à l’époque de Salzbourg (photo d’archive)",
 "author": "Werner100359",
 "author_en": "Werner100359",
 "license": "CC0",
 "page": "https://commons.wikimedia.org/wiki/File:FC_RB_Salzburg_gegen_SK_Austria_Klagenfurt_(21._August_2021)_07.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

RP = '/downloads/bw/kit/rivals-drafts.json'
r = json.load(open(RP, encoding='utf-8'))
r.append({
 "team": "real",
 "source": "Marca",
 "at": "2026-12-18T10:15:00Z",
 "comp": "انتقالات",
 "href": "https://www.marca.com/futbol/real-madrid/2026/12/18/endrick-agente-guerra.html",
 "title": "إندريك ووكيله يدخلان مواجهة مفتوحة مع ريال مدريد قبل سوق يناير",
 "summary": "ذكرت صحيفة ماركا أن ريال مدريد يدخل سوق يناير بقضية إندريك مفتوحة، بعد أن صعّد اللاعب ووكيله فريديريكو بينا موقفهما العلني من أجل الخروج، مقابل موقف مورينيو الذي يرفض فتح الباب، وإن ميلان المستعد لدفع نحو 80 مليون يورو ورقة ضغط بيد اللاعب ووكيله.",
 "body": [
  "ذكرت صحيفة ماركا أن ريال مدريد يدخل سوق الانتقالات الشتوية بقضية مفتوحة هي قضية إندريك، بعد أن كان وكيله فريديريكو بينا يرسل رسائل إلى النادي وإلى حساباته على الشبكات الاجتماعية منذ فترة للقول إن الخروج في يناير هو الأفضل لموكله في ظل قلة الدقائق.",
  "وأضافت أن اللاعب نفسه خرج بعد مباراة الكأس أمام ريال أبيلا ليحسم موقفه علنًا: «مورينيو مدرب كبير. لكنني أريد أن أخرج، أريد دقائق، أن ألعب... لكن لنرَ ما سيفعلونه. عندي إيمان بأنني سأستطيع الخروج وأنني سألعب. في يناير أو نهاية ديسمبر آمل أن أخرج لأعود إلى اللعب».",
  "وأوضحت الصحيفة أن تصريحات اللاعب تتعارض مع خط مورينيو الذي رفع نبرته في كل مؤتمر صحافي حتى وجّه كلامًا واضحًا إلى الوكيل قبل مباراة أبيلا، التي سجل فيها اللاعب لكن ظهر باردًا في الملعب.",
  "وبحسب الصحيفة، فإن الوكيل معروف جيدًا في النادي، فهو يمثل فينيسيوس أيضًا، وكان الأكثر ميلًا إلى أن يبحث البرازيلي عن الخروج قبل أن يجدد في النهاية حتى 2032، وهو أحد المسؤولين في وكالة «روك نايشنز سبورتس» التي أغلقت أيضًا أغلى صفقة في تاريخ النادي بضم يان ديوماندي مقابل 125 مليون يورو زائد 15 مليونًا بحسب الأهداف.",
  "وأشارت إلى أن النادي لا يرى القضية مسألة مصيرية، فالفكرة ألا يرحل أحد كما نقل مورينيو، لكنهم لن يصنعوا دراما إذا كان الخروج هو الخيار الأفضل، لأن مباراة الكأس أظهرت أن دكة الفريق كافية، وأن إندريك سبق أن اختار الرحيل في سوق الشتاء الماضي حين لعب معارًا لليون وسجل ثمانية أهداف وقدّم سبع تمريرات حاسمة.",
  "وخلصت الصحيفة إلى أن ميلان، إذا كان جادًا ومستعدًا لدفع نحو 80 مليون يورو مع المتغيرات، سيكون ورقة بيد اللاعب ووكيله للضغط من أجل التفاوض، مع إدراك النادي أن البرازيلي موهبة خام ولديه حس التهديف."
 ]
})
json.dump(r, io.open(RP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'], 'rivals drafts', len(r))
