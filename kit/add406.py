import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "406",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T11:52:53Z",
 "photo": "cn406",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: تدريب الأبواب المفتوحة يُنقل إلى 29 ديسمبر في ملعب يوهان كرويف",
 "summary": "ذكرت «موندو ديبورتيفو» أن تدريب برشلونة المفتوح للجمهور تغيّر موعده من مساء 28 ديسمبر إلى 29 ديسمبر عند الظهر في ملعب يوهان كرويف، وأن التذاكر ستُطرح للأعضاء يومي الاثنين والثلاثاء بـ7 يورو وللجمهور العام بـ10 يورو، وأن الفريق سيبدأ عطلة من ثمانية أيام بعد مباراة سوسيداد.",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن موعد تدريب برشلونة المفتوح للجمهور تغيّر، فبعد أن كان محددًا في مساء 28 ديسمبر تزامنًا مع عودة الفريق إلى العمل بعد عطلة عيد الميلاد، سيقام في 29 ديسمبر عند الظهر في ملعب يوهان كرويف.",
  "وأوضحت الصحيفة أن النادي سيطرح التذاكر للأعضاء يومي الاثنين والثلاثاء، ثم للجمهور العام، وأن سعر التذكرة 7 يورو للأعضاء و10 يورو لبقية الجمهور.",
  "وأضافت أن لاعبي برشلونة سيبدأون عطلة من ثمانية أيام بعد نهاية مباراة ريال سوسيداد، وأن هانزي فليك استدعى لاعبيه إلى التدريب مساء الاثنين 28 ديسمبر استعدادًا لديربي 2 يناير أمام إسبانيول في «آر سي دي إي ستاديوم».",
  "وأشارت إلى أن المدرب الألماني سيكون في الأساس قادرًا على الاعتماد على لامين يامال في تلك المباراة."
 ],
 "title_en": "Barcelona: the open-doors training moves to 29 December at the Johan Cruyff stadium",
 "summary_en": "Mundo Deportivo reported that Barcelona's open training session for fans has moved from the afternoon of 28 December to 29 December at midday at the Johan Cruyff stadium, that tickets go on sale to members on Monday and Tuesday at 7 euros and to the general public at 10, and that the squad begin an eight-day holiday after the Real Sociedad match.",
 "body_en": [
  "Mundo Deportivo reported that the date of Barcelona's open training session for fans has changed: initially set for the afternoon of 28 December to coincide with the team's return to work after the Christmas holidays, it will now be held on 29 December at midday at the Johan Cruyff stadium.",
  "The newspaper said the club will put tickets on sale to members on Monday and Tuesday and then to the general public, with members paying 7 euros and other fans 10 euros.",
  "It added that Barcelona's players will begin an eight-day holiday after the Real Sociedad match, and that Hansi Flick has called his players in for training on the afternoon of Monday 28 December with an eye on the 2 January derby against Espanyol at RCDE Stadium.",
  "It noted that the German coach will in principle be able to call on Lamine Yamal for that match."
 ],
 "title_fr": "Barcelone : l'entraînement portes ouvertes déplacé au 29 décembre au stade Johan Cruyff",
 "summary_fr": "Mundo Deportivo rapporte que l'entraînement portes ouvertes du Barça est déplacé de l'après-midi du 28 décembre au 29 décembre à midi au stade Johan Cruyff, que les billets seront en vente pour les membres lundi et mardi à 7 euros et à 10 euros pour le grand public, et que l'équipe débutera huit jours de vacances après le match contre la Real Sociedad.",
 "body_fr": [
  "Mundo Deportivo rapporte que la date de l'entraînement portes ouvertes du Barça a changé : d'abord fixé à l'après-midi du 28 décembre pour coïncider avec la reprise après les fêtes, il aura finalement lieu le 29 décembre à midi au stade Johan Cruyff.",
  "Le journal indique que le club mettra les billets en vente pour les membres lundi et mardi, puis pour le grand public, au prix de 7 euros pour les membres et 10 euros pour les autres.",
  "Il ajoute que les joueurs du Barça débuteront huit jours de vacances après le match contre la Real Sociedad, et que Hansi Flick a convoqué ses joueurs à l'entraînement l'après-midi du lundi 28 décembre en vue du derby du 2 janvier contre l'Espanyol au RCDE Stadium.",
  "Il note que l'entraîneur allemand pourra en principe compter sur Lamine Yamal pour ce match."
 ],
 "title_arz": "برشلونة: تدريب الأبواب المفتوحة اتنقل لـ29 ديسمبر في ملعب يوهان كرويف",
 "summary_arz": "«موندو ديبورتيفو» قالت إن تدريب برشلونة المفتوح للجمهور غيّر موعده من مساء 28 ديسمبر لـ29 ديسمبر الضهر في ملعب يوهان كرويف، وإن التذاكر هتتطرح للأعضاء يومي الاتنين والتلات بـ7 يورو وللجمهور العام بـ10 يورو، وإن الفريق هيبدأ عطلة 8 أيام بعد ماتش سوسيداد.",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن موعد تدريب برشلونة المفتوح للجمهور اتغيّر، فبعد ما كان محدد مساء 28 ديسمبر مع رجوع الفريق للشغل بعد عطلة الكريسماس، هيتعمل 29 ديسمبر الضهر في ملعب يوهان كرويف.",
  "والصحيفة قالت إن النادي هتطرح التذاكر للأعضاء يومي الاتنين والتلات، وبعدها للجمهور العام، وإن سعر التذكرة 7 يورو للأعضاء و10 يورو لباقي الجمهور.",
  "وزادت إن لاعيبة برشلونة هيبدأوا عطلة 8 أيام بعد نهاية ماتش ريال سوسيداد، وإن هانزي فليك استدعى لاعبيه للتمرين مساء الاتنين 28 ديسمبر استعدادًا لديربي 2 يناير قدام إسبانيول في «آر سي دي إي ستاديوم».",
  "وأشارت إن المدرب الألماني هيكون في الأساس قادر يعتمد على لامين يامال في الماتش ده."
 ],
 "title_ary": "برشلونة: تدريب الأبواب المفتوحة تدار لـ29 دجنبر في ملعب يوهان كرويف",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي تدريب برشلونة المفتوح للجمهور بدل موعدو من العشية ديال 28 دجنبر لـ29 دجنبر فالضهر فملعب يوهان كرويف، وبلي التذاكر غادي تطرح للأعضاء نهار الاتنين والتلات بـ7 يورو وللجمهور العام بـ10 يورو، وبلي الفريق غادي يبدا عطلة ديال 8 أيام من بعد ماتش سوسيداد.",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي موعد تدريب برشلونة المفتوح للجمهور تبدل، حيت من بعد ما كان محدد فالعشية ديال 28 دجنبر مع رجوع الفريق للخدمة من بعد عطلة عيد الميلاد، غادي يتدار 29 دجنبر فالضهر فملعب يوهان كرويف.",
  "والجورنال قالت بلي النادي غادي يطرح التذاكر للأعضاء نهار الاتنين والتلات، ومن بعد للجمهور العام، وبلي ثمن التذكرة 7 يورو للأعضاء و10 يورو لباقي الجمهور.",
  "وزادت بلي لاعبين برشلونة غادي يبداو عطلة ديال 8 أيام من بعد نهاية ماتش ريال سوسيداد، وبلي هانزي فليك عيّط على لاعبينو للتمرين فالعشية ديال الاتنين 28 دجنبر استعدادًا لديربي 2 يناير قدام إسبانيول ف«آر سي دي إي ستاديوم».",
  "وأشارت بلي المدرب الألماني غادي يكون فالأساس قادر يعوّل على لامين يامال فهاد الماتش."
 ],
 "title_arq": "برشلونة: تدريب الأبواب المفتوحة تدار لـ29 ديسمبر في ملعب يوهان كرويف",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي تدريب برشلونة المفتوح للجمهور بدل موعدو من العشية تاع 28 ديسمبر لـ29 ديسمبر في الضهر في ملعب يوهان كرويف، وبلي التذاكر غادي تطرح للأعضاء نهار الاتنين والتلات بـ7 يورو وللجمهور العام بـ10 يورو، وبلي الفريق غادي يبدا عطلة تاع 8 أيام من بعد ماتش سوسيداد.",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي موعد تدريب برشلونة المفتوح للجمهور تبدل، حيت من بعد ما كان محدد في العشية تاع 28 ديسمبر مع رجوع الفريق للخدمة من بعد عطلة عيد الميلاد، غادي يتدار 29 ديسمبر في الضهر في ملعب يوهان كرويف.",
  "والجورنال قالت بلي النادي غادي يطرح التذاكر للأعضاء نهار الاتنين والتلات، ومن بعد للجمهور العام، وبلي ثمن التذكرة 7 يورو للأعضاء و10 يورو لباقي الجمهور.",
  "وزادت بلي لاعبين برشلونة غادي يبداو عطلة تاع 8 أيام من بعد نهاية ماتش ريال سوسيداد، وبلي هانزي فليك عيّط على لاعبينو للتمرين في العشية تاع الاتنين 28 ديسمبر استعدادًا لديربي 2 يناير قدام إسبانيول في «آر سي دي إي ستاديوم».",
  "وأشارت بلي المدرب الألماني غادي يكون في الأساس قادر يعوّل على لامين يامال في هاد الماتش."
 ],
}

d['news'].insert(0, art)
d['photos']['cn406'] = {
 "src": "photos/cn406.jpg",
 "alt": "ملعب يوهان كرويف في المدينة الرياضية خوان غامبر",
 "pos": "50% 50%",
 "who": "ملعب يوهان كرويف في المدينة الرياضية خوان غامبر",
 "who_en": "The Johan Cruyff stadium at the Joan Gamper training base",
 "who_fr": "Le stade Johan Cruyff au centre d’entraînement Joan Gamper",
 "author": "Enric",
 "author_en": "Enric",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:014_Ciutat_Esportiva_Joan_Gamper,_Futbol_Club_Barcelona_(Sant_Joan_Desp%C3%AD),_estadi_Johan_Cruyff.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
