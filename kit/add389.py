import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "389",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T03:10:00Z",
 "photo": "cn389",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: 11 انتصارًا متتاليًا لفليك... ورقم النادي التاريخي 18 لريكارد",
 "summary": "ذكرت «موندو ديبورتيفو» أن برشلونة يبلغ مباراة ريال سوسيداد غدًا بسلسلة 11 انتصارًا متتاليًا، وهي الثالثة من نوعها في عهد هانزي فليك، وإن الفوز سيجعله يتجاوز أفضل سلسلة له، وإن رقم النادي التاريخي هو 18 انتصارًا متتاليًا لفرانك ريكارد في موسم 2005-2006، بينما الرقم القياسي المطلق 21 لمانشستر سيتي في 2020-2021.",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن أفضل نسخة من برشلونة في عهد هانزي فليك ستتحدد في آخر مباراة رسمية له في 2026، فإذا فاز على ريال سوسيداد غدًا السبت 19 ديسمبر عند التاسعة مساءً بتوقيت إسبانيا، أي الحادية عشرة بتوقيت مكة، سيتجاوز الفريق رقمه القياسي في الانتصارات المتتالية منذ وصول المدرب الألماني.",
  "وأوضحت الصحيفة أن الفريق يبلغ المباراة بـ11 انتصارًا متتاليًا، بعد فوزه على ريال سرقسطة 3-0 في دور الـ32 من كأس الملك، وهو ما عادل السقف الذي بلغه فليك مع النادي للمرة الثالثة، بعد سلسلتين سابقتين بلغ فيهما الرقم نفسه.",
  "وكانت السلسلة الأولى قد انطلقت في 25 نوفمبر 2025 بعد خسارة 0-3 أمام تشيلسي في لندن، بفوز على ألافيس، ثم توالت انتصارات على أتلتيكو مدريد وبيتيس وآينتراخت وأوساسونا وغوادالاخارا وفياريال وإسبانيول، مع كأس السوبر الإسباني على حساب أتلتيك بلباو 5-0 وريال مدريد 3-2، وانتهت بفوز على راسينغ قبل الخسارة 2-1 في «أنويتا» أمام ريال سوسيداد في يناير.",
  "وبدأت السلسلة الثانية في أغسطس الماضي بفوز 5-0 على إلتشي، وتوالت عبر أتلتيك بلباو ورايو وفالنسيا وفينورد وليفانتي وراسينغ وإشبيلية وخيتافي وغلطة سراي وبيتيس، حتى الخسارة 4-2 أمام باريس سان جيرمان خارج الديار.",
  "أما السلسلة الحالية فبدأت بفوز 6-1 على ألافيس، ثم توالت عبر أستون فيلا وأتلتيكو مدريد وفياريال وصباح وديبورتيفو وأتلتيكو مدريد وسيلتا ومانشستر سيتي ومالقة وريال سرقسطة، بفوز في ثلاث مسابقات: الدوري والكأس ودوري الأبطال.",
  "ووفق الصحيفة، فإن الرقم القياسي في تاريخ برشلونة هو 18 انتصارًا متتاليًا لفرانك ريكارد في موسم 2005-2006 (13 في الدوري و3 في دوري الأبطال واثنان في كأس الملك)، أما الرقم القياسي المطلق في كرة القدم الإنجليزية فهو 21 انتصارًا متتاليًا لمانشستر سيتي في موسم 2020-2021.",
  "وأشارت الصحيفة إلى أن المهمة لن تكون سهلة، لأن ريال سوسيداد من أسوأ المنافسين بالنسبة لفليك، إذ كان هو من أوقف سلسلته الأولى."
 ],
 "title_en": "Barcelona: 11 straight wins under Flick, with the club record 18 set by Rijkaard",
 "summary_en": "Mundo Deportivo reported that Barcelona go into Saturday's game with Real Sociedad on an 11-match winning run, the third of its kind under Hansi Flick, that a win would take him past his best run, that the club record is 18 consecutive wins under Frank Rijkaard in 2005-06, and that the all-time benchmark is Manchester City's 21 in 2020-21.",
 "body_en": [
  "Mundo Deportivo reported that the best version of Barcelona in Hansi Flick's time will be settled in their last official match of 2026: if they beat Real Sociedad on Saturday 19 December at 9pm Spanish time, 11pm Mecca time, the team will go past their record winning run since the German coach arrived.",
  "The newspaper said the team reach the game on 11 consecutive wins after beating Real Zaragoza 3-0 in the Copa del Rey round of 32, equalling the ceiling Flick has reached with the club for the third time.",
  "The first run began on 25 November 2025 after a 0-3 defeat to Chelsea in London with a win over Alavés, followed by wins over Atlético Madrid, Betis, Eintracht, Osasuna, Guadalajara, Villarreal and Espanyol, with the Spanish Supercopa won against Athletic 5-0 and Real Madrid 3-2 in between, and ended with a win over Racing before a 2-1 defeat at Anoeta to Real Sociedad in January.",
  "The second run began last August with a 5-0 win over Elche and went through Athletic, Rayo, Valencia, Feyenoord, Levante, Racing, Sevilla, Getafe, Galatasaray and Betis, until a 4-2 defeat away to Paris Saint-Germain.",
  "The current run began with a 6-1 win over Alavés and continued through Aston Villa, Atlético Madrid, Villarreal, Sabah, Deportivo, Atlético Madrid, Celta, Manchester City, Málaga and Real Zaragoza, with wins in three competitions: LaLiga, the Copa and the Champions League.",
  "According to the newspaper, Barcelona's club record is 18 consecutive wins under Frank Rijkaard in 2005-06 (13 in LaLiga, three in the Champions League and two in the Copa del Rey), while the all-time benchmark in English football is Manchester City's 21 straight wins in 2020-21.",
  "The newspaper noted the task will not be easy, because Real Sociedad are one of Flick's worst opponents and were the side that ended his first run."
 ],
 "title_fr": "Barcelone : 11 victoires de suite sous Flick, le record du club étant de 18 avec Rijkaard",
 "summary_fr": "Mundo Deportivo rapporte que le Barça aborde samedi le match contre la Real Sociedad sur une série de 11 victoires consécutives, la troisième du genre sous Hansi Flick, qu'une victoire le ferait dépasser sa meilleure série, que le record du club est de 18 victoires de suite sous Frank Rijkaard en 2005-2006 et que la référence absolue est de 21 pour Manchester City en 2020-2021.",
 "body_fr": [
  "Mundo Deportivo rapporte que la meilleure version du Barça à l'époque de Hansi Flick se décidera lors de son dernier match officiel de 2026 : en cas de victoire contre la Real Sociedad samedi 19 décembre à 21 heures, heure espagnole, soit 23 heures à La Mecque, l'équipe dépassera son record de victoires consécutives depuis l'arrivée de l'entraîneur allemand.",
  "Le journal indique que l'équipe aborde ce match sur 11 victoires de suite après son 3-0 contre le Real Saragosse en 32es de finale de la Coupe du Roi, égalant le plafond atteint par Flick avec le club pour la troisième fois.",
  "La première série avait débuté le 25 novembre 2025 après une défaite 0-3 contre Chelsea à Londres, par une victoire sur Alavés, puis des succès contre l'Atlético, le Betis, l'Eintracht, Osasuna, Guadalajara, Villarreal et l'Espanyol, avec la Supercoupe d'Espagne gagnée contre l'Athletic 5-0 et le Real Madrid 3-2, avant une victoire sur le Racing puis une défaite 2-1 à Anoeta contre la Real Sociedad en janvier.",
  "La deuxième série avait commencé en août par un 5-0 contre Elche et s'était poursuivie face à l'Athletic, Rayo, Valence, Feyenoord, Levante, Racing, Séville, Getafe, Galatasaray et le Betis, jusqu'à une défaite 4-2 à Paris Saint-Germain.",
  "La série actuelle a débuté par un 6-1 contre Alavés et s'est poursuivie face à Aston Villa, l'Atlético, Villarreal, Sabah, Deportivo, l'Atlético, Celta, Manchester City, Málaga et le Real Saragosse, avec des victoires dans trois compétitions : Liga, Coupe et Ligue des champions.",
  "Selon le journal, le record du club est de 18 victoires consécutives sous Frank Rijkaard en 2005-2006 (13 en Liga, trois en Ligue des champions et deux en Coupe du Roi), tandis que la référence absolue en Angleterre est de 21 victoires de suite pour Manchester City en 2020-2021.",
  "Le journal souligne que la tâche ne sera pas simple, la Real Sociedad étant l'un des pires adversaires de Flick et l'équipe qui avait mis fin à sa première série."
 ],
 "title_arz": "برشلونة: 11 انتصار ورا بعض لفليك... ورقم النادي التاريخي 18 مع ريكارد",
 "summary_arz": "«موندو ديبورتيفو» قالت إن برشلونة داخل ماتش ريال سوسيداد بكرة بسلسلة 11 انتصار ورا بعض، وهي التالتة من نوعها في عهد هانزي فليك، وإن الفوز هيخليه يعدي أحسن سلسلة ليه، وإن رقم النادي التاريخي 18 انتصار ورا بعض لفرانك ريكارد في موسم 2005-2006، والرقم المطلق 21 لمانشستر سيتي في 2020-2021.",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن أحسن نسخة من برشلونة في عهد هانزي فليك هتتحدد في آخر ماتش رسمي ليه في 2026، فلو كسب ريال سوسيداد بكرة السبت 19 ديسمبر الساعة 9 بالليل بتوقيت إسبانيا، يعني 11 بالليل بتوقيت مكة، الفريق هيعدي رقمه القياسي في الانتصارات المتتالية من ما جه المدرب الألماني.",
  "والصحيفة قالت إن الفريق داخل الماتش بـ11 انتصار ورا بعض، بعد ما كسب ريال سرقسطة 3-0 في دور الـ32 من كأس الملك، وده عدّل السقف اللي وصله فليك مع النادي للمرة التالتة، بعد سلسلتين قبله وصلوا لنفس الرقم.",
  "والسلسلة الأولى بدأت في 25 نوفمبر 2025 بعد خسارة 0-3 من تشيلسي في لندن، بفوز على ألافيس، وبعدها انتصارات على أتلتيكو مدريد وبيتيس وآينتراخت وأوساسونا وغوادالاخارا وفياريال وإسبانيول، مع السوبر الإسباني على حساب أتلتيك بلباو 5-0 وريال مدريد 3-2، وخلصت بفوز على راسينغ قبل خسارة 2-1 في «أنويتا» من ريال سوسيداد في يناير.",
  "والسلسلة التانية بدأت في أغسطس اللي فات بفوز 5-0 على إلتشي، وكمّلت عبر أتلتيك بلباو ورايو وفالنسيا وفينورد وليفانتي وراسينغ وإشبيلية وخيتافي وغلطة سراي وبيتيس، لحد خسارة 4-2 من باريس سان جيرمان برّه.",
  "والسلسلة الحالية بدأت بفوز 6-1 على ألافيس، وبعدها أستون فيلا وأتلتيكو مدريد وفياريال وصباح وديبورتيفو وأتلتيكو مدريد وسيلتا ومانشستر سيتي ومالقة وريال سرقسطة، بفوز في تلات مسابقات: الدوري والكأس ودوري الأبطال.",
  "وحسب الصحيفة، رقم برشلونة القياسي في تاريخه 18 انتصار ورا بعض لفرانك ريكارد في موسم 2005-2006 (13 في الدوري و3 في دوري الأبطال واتنين في كأس الملك)، أما الرقم المطلق في الكورة الإنجليزية فهو 21 انتصار ورا بعض لمانشستر سيتي في موسم 2020-2021.",
  "والصحيفة أشارت إن المهمة مش هتكون سهلة، لأن ريال سوسيداد من أصعب المنافسين على فليك، وهو اللي وقف سلسلته الأولى."
 ],
 "title_ary": "برشلونة: 11 انتصار متتابع مع فليك... والرقم التاريخي ديال النادي 18 مع ريكارد",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي برشلونة داخل لماتش ريال سوسيداد غدا بسلسلة 11 انتصار متتابع، وهي التالتة من نوعها فعهد هانزي فليك، وبلي الفوز غادي يخليه يفوت أحسن سلسلة ديالو، وبلي الرقم التاريخي ديال النادي هو 18 انتصار متتابع لفرانك ريكارد فموسم 2005-2006، والرقم المطلق 21 لمانشستر سيتي ف2020-2021.",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي أحسن نسخة من برشلونة فعهد هانزي فليك غادي تتحدد فآخر ماتش رسمي ليه ف2026، إلا ربح ريال سوسيداد غدا السبت 19 دجنبر فالساعة 9 دالليل بتوقيت إسبانيا، يعني 11 دالليل بتوقيت مكة، الفريق غادي يفوت الرقم القياسي ديالو فالانتصارات المتتابعة من ما جا المدرب الألماني.",
  "والجورنال قالت بلي الفريق داخل للماتش ب11 انتصار متتابع، من بعد ما ربح ريال سرقسطة 3-0 فدور الـ32 من كأس الملك، وهادشي عدّل السقف اللي وصل ليه فليك مع النادي للمرة التالتة، من بعد جوج سلسلات قبله وصلو لنفس الرقم.",
  "والسلسلة الأولى بدات ف25 نونبر 2025 من بعد خسارة 0-3 من تشيلسي فلندن، بفوز على ألافيس، ومن بعد انتصارات على أتلتيكو مدريد وبيتيس وآينتراخت وأوساسونا وغوادالاخارا وفياريال وإسبانيول، مع السوبر الإسباني على حساب أتلتيك بلباو 5-0 وريال مدريد 3-2، وسالات بفوز على راسينغ قبل خسارة 2-1 ف«أنويتا» من ريال سوسيداد فيناير.",
  "والسلسلة الثانية بدات فغشت اللي فات بفوز 5-0 على إلتشي، وكمّلت عبر أتلتيك بلباو ورايو وفالنسيا وفينورد وليفانتي وراسينغ وإشبيلية وخيتافي وغلطة سراي وبيتيس، حتى خسارة 4-2 من باريس سان جيرمان برّا.",
  "والسلسلة الحالية بدات بفوز 6-1 على ألافيس، ومن بعد أستون فيلا وأتلتيكو مدريد وفياريال وصباح وديبورتيفو وأتلتيكو مدريد وسيلتا ومانشستر سيتي ومالقة وريال سرقسطة، بفوز فثلاثة مسابقات: الليغا والكأس ودوري الأبطال.",
  "وحسب الجورنال، الرقم القياسي ديال برشلونة فتاريخو 18 انتصار متتابع لفرانك ريكارد فموسم 2005-2006 (13 فالليغا و3 فدوري الأبطال وجوج فكأس الملك)، أما الرقم المطلق فالكورة الإنجليزية فهو 21 انتصار متتابع لمانشستر سيتي فموسم 2020-2021.",
  "والجورنال أشارت بلي المهمة ماشي غادي تكون ساهلة، حيت ريال سوسيداد من أصعب المنافسين على فليك، وهو اللي وقف سلسلتو الأولى."
 ],
 "title_arq": "برشلونة: 11 انتصار متتابع مع فليك... والرقم التاريخي تاع النادي 18 مع ريكارد",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي برشلونة داخل لماتش ريال سوسيداد غدا بسلسلة 11 انتصار متتابع، وهي التالتة من نوعها في عهد هانزي فليك، وبلي الفوز غادي يخليه يفوت أحسن سلسلة تاعو، وبلي الرقم التاريخي تاع النادي هو 18 انتصار متتابع لفرانك ريكارد في موسم 2005-2006، والرقم المطلق 21 لمانشستر سيتي في 2020-2021.",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي أحسن نسخة من برشلونة في عهد هانزي فليك غادي تتحدد في آخر ماتش رسمي ليه في 2026، إذا ربح ريال سوسيداد غدا السبت 19 ديسمبر في الساعة 9 تاع الليل بتوقيت إسبانيا، يعني 11 تاع الليل بتوقيت مكة، الفريق غادي يفوت الرقم القياسي تاعو في الانتصارات المتتابعة من ما جا المدرب الألماني.",
  "والجورنال قالت بلي الفريق داخل للماتش بـ11 انتصار متتابع، من بعد ما ربح ريال سرقسطة 3-0 في دور الـ32 من كأس الملك، وهادشي عدّل السقف اللي وصل ليه فليك مع النادي للمرة التالتة، من بعد زوج سلسلات قبله وصلو لنفس الرقم.",
  "والسلسلة الأولى بدات في 25 نوفمبر 2025 من بعد خسارة 0-3 من تشيلسي في لندن، بفوز على ألافيس، ومن بعد انتصارات على أتلتيكو مدريد وبيتيس وآينتراخت وأوساسونا وغوادالاخارا وفياريال وإسبانيول، مع السوبر الإسباني على حساب أتلتيك بلباو 5-0 وريال مدريد 3-2، وسالات بفوز على راسينغ قبل خسارة 2-1 في «أنويتا» من ريال سوسيداد في جانفي.",
  "والسلسلة الثانية بدات في أوت اللي فات بفوز 5-0 على إلتشي، وكمّلت عبر أتلتيك بلباو ورايو وفالنسيا وفينورد وليفانتي وراسينغ وإشبيلية وخيتافي وغلطة سراي وبيتيس، حتى خسارة 4-2 من باريس سان جيرمان برّا.",
  "والسلسلة الحالية بدات بفوز 6-1 على ألافيس، ومن بعد أستون فيلا وأتلتيكو مدريد وفياريال وصباح وديبورتيفو وأتلتيكو مدريد وسيلتا ومانشستر سيتي ومالقة وريال سرقسطة، بفوز في ثلاثة مسابقات: الليغا والكأس ودوري الأبطال.",
  "وحسب الجورنال، الرقم القياسي تاع برشلونة في تاريخو 18 انتصار متتابع لفرانك ريكارد في موسم 2005-2006 (13 في الليغا و3 في دوري الأبطال وزوج في كأس الملك)، أما الرقم المطلق في الكورة الإنجليزية فهو 21 انتصار متتابع لمانشستر سيتي في موسم 2020-2021.",
  "والجورنال أشارت بلي المهمة ماشي غادي تكون ساهلة، حيت ريال سوسيداد من أصعب المنافسين على فليك، وهو اللي وقف سلسلتو الأولى."
 ],
}

d['news'].insert(0, art)
d['photos']['cn389'] = {
 "src": "photos/cn389.jpg",
 "alt": "ملعب كامب نو من الداخل بجمهوره، صورة أرشيفية من 2005",
 "pos": "50% 50%",
 "who": "ملعب كامب نو من الداخل بجمهوره (صورة أرشيفية من 2005)",
 "who_en": "Inside a full Camp Nou (archive photo from 2005)",
 "who_fr": "L’intérieur du Camp Nou plein (photo d’archive de 2005)",
 "author": "Mutari",
 "author_en": "Mutari",
 "license": "Public domain",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_-_Interior_(2005).jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
