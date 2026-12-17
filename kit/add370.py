import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "370",
 "category": "الفريق",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T12:22:42Z",
 "photo": "cn370",
 "source": "موندو ديبورتيفو",
 "title": "بينيا برشلونة في تشامارتين تعد باحتفال في سيبيليس إذا رفع الفريق دوري الأبطال",
 "summary": "قال رئيس بينيا برشلونة «إل خاردين دي تشامارتين» في مدريد إن هدف الموسم هو مواصلة النمو ورؤية برشلونة يرفع دوري الأبطال في ميتروبوليتانو، وأن ينتهي الأمر باحتفال في نافورة سيبيليس، في بينيا أُنشئت قبل عام وتستهدف تجاوز 130 عضوًا مرتبطًا.",
 "body": [
  "أُنشئت بينيا برشلونة «إل خاردين دي تشامارتين» في مدريد قبل سنة واحدة فقط، ووضعت لنفسها هدفًا واضحًا: تجاوز 130 عضوًا مرتبطًا، بسلاح أنها الأرخص في المدينة، بحسب ما نشرته موندو ديبورتيفو.",
  "ونمت البينيا في عامها الأول عبر أنشطة للتعريف بها وتجميع أعضائها: مشاهدة المباريات في بار موزارت، ولقاءات مع بينيات أخرى، وسحوبات على قمصان موقّعة من لاعبين، وإنتاج منتجات رسمية، وتوزيع ألعاب النادي، ودورة بادل، إضافة إلى ظهور في وسائل الإعلام.",
  "وقال ريكي بروفاو، رئيس البينيا: «الهدف الكبير سيكون أن نواصل النمو كبينيا وأن نرى برشلونة يرفع دوري الأبطال في ميتروبوليتانو، وأن ينتهي الأمر باستحمام في سيبيليس».",
  "ويحمل تقويم البينيا تاريخ 5 يونيو 2027، وهو الموعد الذي تشير إليه لنهائي دوري الأبطال، بينما يبقى التحدي الأكبر هو الاستمرار في الاحتفال بألقاب النادي.",
  "وفي وثيقة تخطيط العام المقبل، التي تعلوها قميص مؤطّر موقّع من ليو ميسي، تتعهد البينيا بتنظيم كالسوتادا ومسابقة توقعات جديدة ورحلات للتنقل ودورة بادل وكرة قدم جديدة."
 ],
 "title_en": "Barcelona supporters' club in Chamartín promises a Cibeles dip if Barça win the Champions League",
 "summary_en": "The president of the Penya Blaugrana El Jardín de Chamartín in Madrid said the season's goal is to keep growing and see Barcelona lift the Champions League at the Metropolitano, ending with a celebration at the Cibeles fountain, at a penya founded a year ago that is targeting more than 130 linked members.",
 "body_en": [
  "The Penya Blaugrana El Jardín de Chamartín in Madrid was founded just one year ago, with a clear goal: to pass 130 linked members, using the fact that it is the cheapest in the city, according to Mundo Deportivo.",
  "The penya grew in its first year through activities meant to promote it and bring members together: watching matches at Bar Mozart, meetings with other penyes, raffles of shirts signed by players, producing official merchandise, handing out club toys, a padel tournament and appearances in the media.",
  "Riki Brufau, the penya's president, said: \u201cThe big goal will be to keep growing as a penya and to see Barcelona lift the Champions League at the Metropolitano, and for it to end with a dip in Cibeles.\u201d",
  "The penya's calendar carries the date 5 June 2027, the date it points to for the Champions League final, while the bigger challenge remains celebrating the club's titles.",
  "In its planning document for next year, topped by a framed shirt signed by Leo Messi, the penya commits to holding a calçotada, a new prediction pool, away trips and a new padel and football tournament."
 ],
 "title_fr": "Un penya du Barça à Chamartín promet un bain à Cibeles si le Barça gagne la Ligue des champions",
 "summary_fr": "Le président de la Penya Blaugrana El Jardín de Chamartín, à Madrid, a déclaré que l'objectif de la saison est de continuer à grandir et de voir le Barça soulever la Ligue des champions au Metropolitano, avec un bain à la fontaine de Cibeles pour finir, dans une penya créée il y a un an qui vise plus de 130 membres liés.",
 "body_fr": [
  "La Penya Blaugrana El Jardín de Chamartín, à Madrid, a été créée il y a seulement un an, avec un objectif clair : dépasser les 130 membres liés, en s'appuyant sur le fait qu'elle est la moins chère de la ville, selon Mundo Deportivo.",
  "La penya a grandi durant sa première année grâce à des activités destinées à la faire connaître et à rassembler ses membres : regarder les matches au Bar Mozart, des rencontres avec d'autres penyes, des tirages au sort de maillots signés par des joueurs, la production de produits officiels, la distribution de jouets du club, un tournoi de padel et des apparitions dans les médias.",
  "Riki Brufau, président de la penya, a déclaré : « Le grand objectif sera de continuer à grandir comme penya et de voir le Barça soulever la Ligue des champions au Metropolitano, et que cela se termine par un bain à Cibeles. »",
  "Le calendrier de la penya porte la date du 5 juin 2027, celle qu'elle retient pour la finale de la Ligue des champions, le vrai défi restant de continuer à fêter les titres du club.",
  "Dans son document de planification pour l'an prochain, surmonté d'un maillot encadré signé par Leo Messi, la penya s'engage à organiser une calçotada, un nouveau concours de pronostics, des déplacements et un nouveau tournoi de padel et de football."
 ],
 "title_arz": "بينيا برشلونة في تشامارتين بتوعد بالاستحمام في سيبيليس لو الفريق كسب دوري الأبطال",
 "summary_arz": "رئيس بينيا برشلونة «إل خاردين دي تشامارتين» في مدريد قال إن هدف الموسم إنهم يكملوا نمو وإنهم يشوفوا برشلونة رافع دوري الأبطال في ميتروبوليتانو، وبعدها استحمام في نافورة سيبيليس، في بينيا اتعملت من سنة وبتستهدف أكتر من 130 عضو مرتبط.",
 "body_arz": [
  "بينيا برشلونة «إل خاردين دي تشامارتين» في مدريد اتعملت من سنة واحدة بس، وحطت لنفسها هدف واضح: إنها تعدي 130 عضو مرتبط، والسلاح بتاعها إنها الأرخص في المدينة، زي ما نشرت موندو ديبورتيفو.",
  "البينيا كبرت في أول سنة ليها بأنشطة بتعرّف بيها وبتجمع أعضائها: مشاهدة الماتشات في بار موزارت، ولقاءات مع بينيات تانية، وسحوبات على قمصان موقعة من لاعبين، وإنتاج منتجات رسمية، وتوزيع ألعاب النادي، ودورة بادل، وكمان ظهور في وسائل الإعلام.",
  "وريكي بروفاو، رئيس البينيا، قال: «الهدف الكبير إننا نكمل نمو كبينيا ونشوف برشلونة رافع دوري الأبطال في ميتروبوليتانو، والموضوع يخلص باستحمام في سيبيليس».",
  "وتقويم البينيا عليه تاريخ 5 يونيو 2027، وهو الموعد اللي بتشير ليه لنهائي دوري الأبطال، والتحدي الأكبر فضل إنهم يكملوا يحتفلوا بألقاب النادي.",
  "وفي ورقة تخطيط السنة الجاية، اللي فوقها قميص مبروز موقّع من ليو ميسي، البينيا بتوعد بتنظيم كالسوتادا ومسابقة توقعات جديدة ورحلات للتنقل ودورة بادل وكورة جديدة."
 ],
 "title_ary": "پينيا برشلونة فتشامارتين كتوعد بالاستحمام فسيبيليس إلا رفع برشلونة دوري الأبطال",
 "summary_ary": "رئيس پينيا برشلونة «إل خاردين دي تشامارتين» فمدريد قال إن هدف الموسم هو يكمّلو النمو ويشوفو برشلونة رافع دوري الأبطال فميتروبوليتانو، ويتسنّى باستحمام فنافورة سيبيليس، فپينيا تأسست عام واحد وكتستهدف أكثر من 130 عضو مرتبط.",
 "body_ary": [
  "پينيا برشلونة «إل خاردين دي تشامارتين» فمدريد تأسست عام واحد غير، وحطّات ليها هدف واضح: تفوت 130 عضو مرتبط، والسلاح ديالها هو أنها الأرخص فالمدينة، حسب ما نشرات موندو ديبورتيفو.",
  "الپينيا كبرات فالعام الأول ديالها بأنشطة باش تتعرّف وكتجمع الأعضاء: مشاهدة الماتشات فبار موزارت، ولقاءات مع پينيات خرى، وسحوبات على قمصان موقّعة من اللاعبين، وإنتاج منتجات رسمية، وتوزيع ألعاب النادي، ودورة پادل، وحتى ظهور فوسائل الإعلام.",
  "وريكي بروفاو، رئيس الپينيا، قال: «الهدف الكبير هو نكمّلو النمو كپينيا ونشوفو برشلونة رافع دوري الأبطال فميتروبوليتانو، والموضوع يسالي باستحمام فسيبيليس».",
  "وتقويم الپينيا فيه تاريخ 5 يونيو 2027، وهو الموعد اللي كتشير ليه لنهائي دوري الأبطال، والتحدي الكبير باقي هو يكمّلو يحتفلو بألقاب النادي.",
  "وفورقة تخطيط العام الجاي، اللي فوقها قميص مؤطّر موقّع من ليو ميسي، الپينيا كتتعهد بتنظيم كالسوتادا ومسابقة توقعات جديدة ورحلات ودورة پادل وكورة جديدة."
 ],
 "title_arq": "بينيا برشلونة في تشامارتين توعد بالاستحمام في سيبيليس إذا رفع برشلونة دوري الأبطال",
 "summary_arq": "رئيس بينيا برشلونة «إل خاردين دي تشامارتين» في مدريد قال بلي هدف الموسم هو مواصلة النمو ورؤية برشلونة يرفع دوري الأبطال في ميتروبوليتانو، وينتهي باستحمام في نافورة سيبيليس، في بينيا تأسست من عام وموّجهة لأكثر من 130 عضو مرتبط.",
 "body_arq": [
  "بينيا برشلونة «إل خاردين دي تشامارتين» في مدريد تأسست من عام واحد برك، وحطّت هدف واضح: تجاوز 130 عضو مرتبط، والسلاح تاعها أنها الأرخص في المدينة، حسب ما نشرت موندو ديبورتيفو.",
  "البينيا كبرت في عامها الأول بأنشطة للتعريف بيها وتجميع الأعضاء: مشاهدة الماتشات في بار موزارت، ولقاءات مع بينيات أخرى، وسحوبات على قمصان موقعة من اللاعبين، وإنتاج منتجات رسمية، وتوزيع ألعاب النادي، ودورة بادل، وزيد على هذا ظهور في وسائل الإعلام.",
  "وريكي بروفاو، رئيس البينيا، قال: «الهدف الكبير هو نواصلو النمو كبينيا ونشوفو برشلونة يرفع دوري الأبطال في ميتروبوليتانو، والقصة تنتهي باستحمام في سيبيليس».",
  "وتقويم البينيا عليه تاريخ 5 يونيو 2027، وهو الموعد اللي تشير ليه لنهائي دوري الأبطال، والتحدي الكبير باقي هو مواصلة الاحتفال بألقاب النادي.",
  "وفي ورقة تخطيط العام الجاي، اللي فوقها قميص مؤطّر موقّع من ليو ميسي، البينيا تتعهد بتنظيم كالسوتادا ومسابقة توقعات جديدة ورحلات ودورة بادل وكورة جديدة."
 ],
}

d['news'].insert(0, art)
d['photos']['cn370'] = {
 "src": "photos/cn370.jpg",
 "alt": "جماهير برشلونة ترفع الأعلام في المدرجات عام 2006",
 "pos": "50% 45%",
 "who": "جماهير برشلونة في المدرجات عام 2006 (صورة من الأرشيف)",
 "who_en": "Barcelona supporters in the stands in 2006 (archive photo)",
 "who_fr": "Supporters du Barça dans les tribunes en 2006 (photo d'archive)",
 "author": "1997, Wikimedia Commons",
 "author_en": "1997, Wikimedia Commons",
 "license": "CC BY-SA 3.0",
 "page": "https://commons.wikimedia.org/wiki/File:FC_Barcelona_Supporters.JPG",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'], 'updatedAt', d['updatedAt'])
