import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "376",
 "category": "مباريات",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T15:22:10Z",
 "photo": "cn376",
 "source": "موندو ديبورتيفو",
 "title": "مارك ماركيث ينفّذ ضربة البداية في مباراة برشلونة وريال سوسيداد",
 "summary": "بحث مجلس إدارة برشلونة في اجتماعه الأخير هذا العام ترتيبات مباراة ريال سوسيداد يوم السبت، ومنها ضربة البداية الشرفية لبطل العالم عشر مرات في الدراجات مارك ماركيث، ودقيقة صمت تكريمًا لباسكوال ماراغال، إضافة إلى تمنيات النادي بمناسبة الأعياد.",
 "body": [
  "تناول مجلس إدارة برشلونة، برئاسة خوان لابورتا، في اجتماعه العادي اليوم الخميس، آخر اجتماعات السنة، الاستعدادات لمباراة الفريق أمام ريال سوسيداد يوم السبت، ومن بينها ضربة البداية الشرفية لمارك ماركيث، بحسب ما نشرته موندو ديبورتيفو.",
  "وسينفّذ ماركيث، بطل العالم عشر مرات في الدراجات النارية، ضربة البداية قبل المباراة التي تُلعب في الحادية عشرة مساءً بتوقيت مكة، وسيُصفّق له جمهور النادي الذي أعلن تشجيعه له في كل حلبات العالم.",
  "وأعلن ابن سيرفيرا، 33 عامًا، اعتزاله الشهر الماضي بعد فوزه بلقبه الثامن في موتو جي بي، ليتجاوز فالنتينو روسي ويعادل جياكومو أغوستيني.",
  "وتُسبق المباراة بدقيقة صمت تكريمًا لباسكوال ماراغال، رئيس بلدية برشلونة بين 1982 و1997 ورئيس حكومة كتالونيا بين 2003 و2006، الذي توفي الأحد الماضي عن 85 عامًا، وقد مثّل النادي رئيسه لابورتا في مراسم الوداع الرسمية التي أقيمت اليوم الخميس في قصر حكومة كتالونيا.",
  "وذكر بيان النادي بعد الاجتماع أن باو كوبارسي سيتقاسم جائزة غولدن بوي التي منحتها صحيفة توتوسبورت الإيطالية الاثنين لأفضل لاعب تحت 21 عامًا في أوروبا.",
  "وأرسل النادي في بيانه «أطيب التمنيات للأعضاء والمساندين والمشجعين والعاملين في وسائل الإعلام ولكل أسرة برشلونة في العالم» بمناسبة الأعياد والعام المقبل."
 ],
 "title_en": "Marc Marquez will take the honorary kick-off at Barcelona-Real Sociedad",
 "summary_en": "Barcelona's board discussed arrangements for Saturday's Real Sociedad match at its last meeting of the year, including an honorary kick-off by ten-time motorcycling world champion Marc Marquez and a minute's silence in memory of Pasqual Maragall, along with the club's holiday wishes.",
 "body_en": [
  "Barcelona's board, chaired by Joan Laporta, discussed preparations for Saturday's match against Real Sociedad at its ordinary meeting on Thursday, the last of the year, including an honorary kick-off by Marc Marquez, according to Mundo Deportivo.",
  "Marquez, a ten-time motorcycling world champion, will take the honorary kick-off before the match, which kicks off at 11pm Mecca time, and will be applauded by the club's fans after declaring his support for Barça at circuits around the world.",
  "The rider from Cervera, 33, announced his retirement last month after winning his eighth MotoGP title, moving past Valentino Rossi and equalling Giacomo Agostini.",
  "The match will be preceded by a minute's silence in memory of Pasqual Maragall, mayor of Barcelona between 1982 and 1997 and president of the Catalan government between 2003 and 2006, who died last Sunday aged 85, with the club represented by president Laporta at the official farewell held on Thursday at the Palau de la Generalitat.",
  "The club's statement after the meeting noted that Pau Cubarsi will share the Golden Boy award given on Monday by Italian newspaper Tuttosport to the best under-21 player in Europe.",
  "The club also sent \u201cits best wishes to members, penya members, fans, media professionals and the whole Barcelona family around the world\u201d for the holidays and the coming year."
 ],
 "title_fr": "Marc Marquez donnera le coup d'envoi d'honneur lors de Barça-Real Sociedad",
 "summary_fr": "Le conseil d'administration du Barça a examiné les préparatifs du match de samedi contre la Real Sociedad lors de sa dernière réunion de l'année, dont un coup d'envoi d'honneur du dix fois champion du monde de moto Marc Marquez et une minute de silence en mémoire de Pasqual Maragall, ainsi que les voeux du club pour les fêtes.",
 "body_fr": [
  "Le conseil d'administration du Barça, présidé par Joan Laporta, a examiné jeudi, lors de sa réunion ordinaire et dernière de l'année, les préparatifs du match de samedi contre la Real Sociedad, dont un coup d'envoi d'honneur de Marc Marquez, selon Mundo Deportivo.",
  "Marquez, dix fois champion du monde de moto, donnera le coup d'envoi d'honneur avant la rencontre, qui débute à 23 heures, heure de La Mecque, et sera applaudi par les supporters du club après avoir affiché son soutien au Barça sur tous les circuits du monde.",
  "Le pilote de Cervera, 33 ans, a annoncé sa retraite le mois dernier après avoir remporté son huitième titre de MotoGP, dépassant Valentino Rossi et égalant Giacomo Agostini.",
  "Le match sera précédé d'une minute de silence en mémoire de Pasqual Maragall, maire de Barcelone entre 1982 et 1997 et président de la Generalitat entre 2003 et 2006, décédé dimanche à 85 ans, le club étant représenté par son président Laporta à l'hommage officiel organisé jeudi au Palau de la Generalitat.",
  "Le communiqué du club après la réunion indique que Pau Cubarsi partagera le prix Golden Boy décerné lundi par le journal italien Tuttosport au meilleur joueur de moins de 21 ans en Europe.",
  "Le club a également adressé « ses meilleurs voeux aux membres, aux penyes, aux supporters, aux professionnels des médias et à toute la grande famille barcelonaise à travers le monde » pour les fêtes et l'année à venir."
 ],
 "title_arz": "مارك ماركيث هينفّذ ضربة البداية في ماتش برشلونة وريال سوسيداد",
 "summary_arz": "مجلس إدارة برشلونة في اجتماعه الأخير السنة ناقش ترتيبات ماتش ريال سوسيداد يوم السبت، ومنها ضربة البداية الشرفية لبطل العالم عشر مرات في الدراجات مارك ماركيث، ودقيقة صمت تكريم لباسكوال ماراغال، وكمان تمنيات النادي بمناسبة الأعياد.",
 "body_arz": [
  "مجلس إدارة برشلونة، برئاسة خوان لابورتا، ناقش في اجتماعه العادي النهارده الخميس، آخر اجتماعات السنة، استعدادات الفريق لماتش ريال سوسيداد يوم السبت، ومنها ضربة البداية الشرفية لمارك ماركيث، زي ما نشرت موندو ديبورتيفو.",
  "وماركيث، بطل العالم عشر مرات في الدراجات النارية، هينفّذ ضربة البداية قبل الماتش اللي بيتلعب في 11 بالليل بتوقيت مكة، والجمهور هيصفّق له، وهو أعلن تشجيعه للنادي في كل حلبات العالم.",
  "وابن سيرفيرا، 33 سنة، أعلن اعتزاله الشهر اللي فات بعد ما كسب لقبه التامن في موتو جي بي، وعدّى فالنتينو روسي وعادل جياكومو أغوستيني.",
  "والماتش هيتقدمه دقيقة صمت تكريم لباسكوال ماراغال، رئيس بلدية برشلونة بين 1982 و1997 ورئيس حكومة كتالونيا بين 2003 و2006، اللي اتوفى الأحد اللي فات عن 85 سنة، والنادي مثّله رئيسه لابورتا في مراسم الوداع الرسمية اللي اتعملت النهارده الخميس في قصر حكومة كتالونيا.",
  "وبيان النادي بعد الاجتماع قال إن باو كوبارسي هيتقاسم جايزة غولدن بوي اللي منحتها صحيفة توتوسبورت الإيطالية الاثنين لأحسن لاعب تحت 21 سنة في أوروبا.",
  "والنادي بعت في بيانه «أطيب التمنيات للأعضاء والمساندين والمشجعين والعاملين في وسايل الإعلام ولكل عيلة برشلونة في العالم» بمناسبة الأعياد والسنة الجاية."
 ],
 "title_ary": "مارك ماركيث غادي يدير ضربة البداية فماتش برشلونة وريال سوسيداد",
 "summary_ary": "مجلس إدارة برشلونة فاجتماعو الأخير هاد العام ناقش ترتيبات ماتش ريال سوسيداد نهار السبت، ومنها ضربة البداية الشرفية لبطل العالم عشر مرات فالدراجات مارك ماركيث، ودقيقة صمت تكريمًا لباسكوال ماراغال، وتمنيات النادي بمناسبة الأعياد.",
 "body_ary": [
  "مجلس إدارة برشلونة، برئاسة خوان لابورتا، ناقش فاجتماعو العادي اليوم الخميس، آخر اجتماعات العام، الاستعدادات ديال الفريق لماتش ريال سوسيداد نهار السبت، ومنها ضربة البداية الشرفية لمارك ماركيث، حسب ما نشرات موندو ديبورتيفو.",
  "وماركيث، بطل العالم عشر مرات فالدراجات النارية، غادي يدير ضربة البداية قبل الماتش اللي كيتلعب ف11 ديال الليل بتوقيت مكة، وغادي يصفّق ليه جمهور النادي اللي علن التشجيع ديالو ليه فكل حلبات العالم.",
  "وابن سيرفيرا، 33 عام، علن اعتزالو الشهر اللي فات من بعد ما ربح اللقب الثامن ديالو فموتو جي بي، وفات فالنتينو روسي وعادل جياكومو أغوستيني.",
  "والماتش غادي يتقدّم بدقيقة صمت تكريمًا لباسكوال ماراغال، رئيس بلدية برشلونة بين 1982 و1997 ورئيس حكومة كاتالونيا بين 2003 و2006، اللي توفى الأحد اللي فات وعمرو 85 عام، والنادي مثّلو رئيسو لابورتا فالمراسم الرسمية ديال الوداع اللي دارت اليوم الخميس فقصر حكومة كاتالونيا.",
  "وبيان النادي من بعد الاجتماع قال بلي باو كوبارسي غادي يتقاسم جايزة غولدن بوي اللي منحاتها صحيفة توتوسبورت الإيطالية الاثنين لأحسن لاعب تحت 21 عام فأوروبا.",
  "والنادي بعت فبيانو «أطيب التمنيات للأعضاء والمساندين والمشجعين والعاملين فوسائل الإعلام ولكل عائلة برشلونة فالعالم» بمناسبة الأعياد والعام الجاي."
 ],
 "title_arq": "مارك ماركيث غادي يدير ضربة البداية في ماتش برشلونة وريال سوسيداد",
 "summary_arq": "مجلس إدارة برشلونة في اجتماعو الأخير هاد العام ناقش ترتيبات ماتش ريال سوسيداد نهار السبت، ومنها ضربة البداية الشرفية لبطل العالم عشر مرات في الدراجات مارك ماركيث، ودقيقة صمت تكريمًا لباسكوال ماراغال، وتمنيات النادي بمناسبة الأعياد.",
 "body_arq": [
  "مجلس إدارة برشلونة، برئاسة خوان لابورتا، ناقش في اجتماعو العادي اليوم الخميس، آخر اجتماعات العام، الاستعدادات تاع الفريق لماتش ريال سوسيداد نهار السبت، ومنها ضربة البداية الشرفية لمارك ماركيث، حسب ما نشرت موندو ديبورتيفو.",
  "وماركيث، بطل العالم عشر مرات في الدراجات النارية، غادي يدير ضربة البداية قبل الماتش اللي يتلعب في 11 تاع الليل بتوقيت مكة، وغادي يصفّق ليه جمهور النادي اللي علن التشجيع تاعو ليه في كل حلبات العالم.",
  "وابن سيرفيرا، 33 سنة، علن اعتزالو الشهر اللي فات من بعد ما ربح اللقب الثامن تاعو في موتو جي بي، وفات فالنتينو روسي وعادل جياكومو أغوستيني.",
  "والماتش غادي يتقدّم بدقيقة صمت تكريمًا لباسكوال ماراغال، رئيس بلدية برشلونة بين 1982 و1997 ورئيس حكومة كاتالونيا بين 2003 و2006، اللي توفى الأحد اللي فات وعمرو 85 سنة، والنادي مثّلو رئيسو لابورتا في المراسم الرسمية تاع الوداع اللي دارت اليوم الخميس في قصر حكومة كاتالونيا.",
  "وبيان النادي من بعد الاجتماع قال بلي باو كوبارسي غادي يتقاسم جايزة غولدن بوي اللي منحاتها صحيفة توتوسبورت الإيطالية الاثنين لأحسن لاعب تحت 21 سنة في أوروبا.",
  "والنادي بعت في بيانو «أطيب التمنيات للأعضاء والمساندين والمشجعين والعاملين في وسائل الإعلام ولكل عائلة برشلونة في العالم» بمناسبة الأعياد والعام الجاي."
 ],
}

d['news'].insert(0, art)
d['photos']['cn376'] = {
 "src": "photos/cn376.jpg",
 "alt": "مارك ماركيث على دراجته في بطولة العالم للدراجات",
 "pos": "50% 45%",
 "who": "مارك ماركيث على دراجته في بطولة العالم للدراجات (صورة من الأرشيف)",
 "who_en": "Marc Marquez on his bike in the motorcycling world championship (archive photo)",
 "who_fr": "Marc Marquez sur sa moto en championnat du monde (photo d'archive)",
 "author": "Andrew Napier, Wikimedia Commons",
 "author_en": "Andrew Napier, Wikimedia Commons",
 "license": "CC BY 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:Marc_Marquez_(6246231802).jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
