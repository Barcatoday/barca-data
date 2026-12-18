import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "392",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T04:50:00Z",
 "photo": "cn392",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: 29 بطاقة صفراء في 24 مباراة... وثلاث فقط بسبب الاحتجاج",
 "summary": "ذكرت «موندو ديبورتيفو» أن برشلونة بقيادة هانزي فليك من أقل الفرق احتجاجًا على التحكيم، إذ جمع 29 بطاقة صفراء في 24 مباراة (25 في الدوري و3 في دوري الأبطال وواحدة في الكأس)، ثلاث منها فقط بسبب الاحتجاج، رغم طردي فرمين وكانسيلو في أسابيع قليلة.",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن برشلونة شهد في أسابيع قليلة طرد لاعبين اثنين، وكان الطردان بسبب الاحتجاج وكلاهما غريب على طريقته: فرمين كان على مقاعد البدلاء، وحين بحث عنه الحكم هيرنانديز هيرنانديز ليطرده كان اللاعب قد ذهب إلى دورة المياه، والثانية لكانسيلو وإشارته إلى النظارة التي فهمها الحكم كينتيرو غونثاليث على أنها «عدم موافقة» على قرار له.",
  "وأوضحت الصحيفة أن هذين الانفلاتين من لاعبين ساخنين لا يشوهان المسار المهذب لبرشلونة فليك، فهو منذ وصوله يزرع في اللاعبين أن الاحتجاج لا ينفع، بل يجلب بطاقات صفراء قد تؤدي لاحقًا إلى إيقاف.",
  "وأضافت أن رسالة المدرب وصلت إلى حد أن فريق 2026-2027 لا يحطم فقط رقم أقل عدد بطاقات صفراء، بل أيضًا أقل عدد بطاقات بسبب الاحتجاج في هذه المرحلة من الموسم.",
  "وبحسب الصحيفة، جمع برشلونة 29 بطاقة صفراء في 24 مباراة، بمعدل يزيد قليلًا على بطاقة في المباراة: 25 في الدوري و3 في دوري الأبطال وواحدة في الكأس، وثلاث منها فقط كانت احتجاجًا على قرارات الحكام، واحدة لفرمين وأخرى لبيدري في الدوري وواحدة لرافينيا في دوري الأبطال، وكان على البرازيلي أن يتجنبها لأن البطاقات في أوروبا أغلى ثمنًا.",
  "وأشارت إلى أنه في هذه المرحلة من الموسم لم يغب أي لاعب عن مباراة بسبب تراكم البطاقات، وأن هناك حاليًا لاعبين فقط مهددين بأربع بطاقات هما لامين يامال وفرمين، مع ملاحظة أن اللاعب الأكثر تعرضًا للأخطاء هو نفسه الأكثر حصولًا على البطاقات.",
  "وحذّرت الصحيفة من أن فرمين إذا حصل على بطاقة أمام ريال سوسيداد فسيفوّت مباراته المفضلة: ديربي كورنيا."
 ],
 "title_en": "Barcelona: 29 yellow cards in 24 matches, only three of them for protesting",
 "summary_en": "Mundo Deportivo reported that Hansi Flick's Barcelona are among the least complaining sides, with 29 yellow cards in 24 matches (25 in LaLiga, three in the Champions League and one in the Copa), only three of them for protesting, despite the recent red cards for Fermín and Cancelo.",
 "body_en": [
  "Mundo Deportivo reported that Barcelona have had two players sent off in a few weeks, both for protesting and both in unusual fashion: Fermín was on the bench, and by the time referee Hernández Hernández looked for him to show the red card the player had already gone to the showers, while Cancelo's glasses gesture was read by referee Quintero González as disapproval of one of his decisions.",
  "The newspaper said those two outbursts from two hot-headed players do not spoil the well-mannered record of Flick's Barcelona, because since arriving he has drilled into the squad that protesting achieves nothing beyond yellow cards that can later bring a suspension.",
  "It added that the coach's message has landed to the point that the 2026-27 side are not only setting a record for fewest yellow cards but also for the fewest cards for protesting at this stage of a season.",
  "According to the newspaper, Barcelona have collected 29 yellow cards in 24 matches, a little over one per game: 25 in LaLiga, three in the Champions League and one in the Copa, and only three of them were for protesting a decision, one for Fermín and one for Pedri in LaLiga and one for Raphinha in the Champions League, which the Brazilian should have avoided because cards cost more in Europe.",
  "It noted that no player has yet missed a match through accumulated cards this season and that only two are currently on four yellows, Lamine Yamal and Fermín, adding that the most fouled player is also the most booked.",
  "The newspaper warned that a yellow card for Fermín against Real Sociedad would rule him out of his favourite fixture, the Cornellà derby."
 ],
 "title_fr": "Barcelone : 29 cartons jaunes en 24 matches, dont trois seulement pour contestation",
 "summary_fr": "Mundo Deportivo rapporte que le Barça de Hansi Flick est l'une des équipes qui contestent le moins, avec 29 cartons jaunes en 24 matches (25 en Liga, trois en Ligue des champions et un en Coupe), dont seulement trois pour contestation, malgré les récents cartons rouges de Fermín et Cancelo.",
 "body_fr": [
  "Mundo Deportivo rapporte que le Barça a eu deux joueurs expulsés en quelques semaines, les deux pour contestation et de manière insolite : Fermín était sur le banc et, au moment où l'arbitre Hernández Hernández est venu le chercher pour l'expulser, le joueur était déjà parti se doucher, tandis que le geste des lunettes de Cancelo a été interprété par l'arbitre Quintero González comme une désapprobation d'une de ses décisions.",
  "Le journal estime que ces deux débordements de joueurs à sang chaud n'entachent pas le parcours policé du Barça de Flick, car depuis son arrivée il inculque que contester ne sert à rien, sinon à récolter des cartons jaunes qui peuvent ensuite entraîner une suspension.",
  "Il ajoute que le message de l'entraîneur a porté au point que l'équipe 2026-2027 bat non seulement le record du plus faible nombre de cartons jaunes, mais aussi celui des cartons pour contestation à ce stade de la saison.",
  "Selon le journal, le Barça a récolté 29 cartons jaunes en 24 matches, soit un peu plus d'un par rencontre : 25 en Liga, trois en Ligue des champions et un en Coupe, et seulement trois d'entre eux pour contestation, un pour Fermín et un pour Pedri en Liga et un pour Raphinha en Ligue des champions, que le Brésilien aurait dû éviter car les cartons coûtent plus cher en Europe.",
  "Il note qu'aucun joueur n'a manqué un match pour accumulation de cartons cette saison et que seuls deux joueurs sont actuellement à quatre avertissements, Lamine Yamal et Fermín, en soulignant que le joueur le plus fauché est aussi le plus averti.",
  "Le journal prévient qu'un carton jaune pour Fermín contre la Real Sociedad le priverait de son match préféré, le derby de Cornellà."
 ],
 "title_arz": "برشلونة: 29 كارت أصفر في 24 ماتش... وتلاتة بس بسبب الاحتجاج",
 "summary_arz": "«موندو ديبورتيفو» قالت إن برشلونة بقيادة هانزي فليك من أقل الفرق احتجاجًا على التحكيم، لأنه جمع 29 كارت أصفر في 24 ماتش (25 في الدوري و3 في دوري الأبطال وواحد في الكأس)، تلاتة بس منهم بسبب الاحتجاج، رغم طرد فرمين وكانسيلو في أسابيع قليلة.",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن برشلونة شاف في أسابيع قليلة لاعبين اتردوا، والطردين كانوا بسبب الاحتجاج وكل واحد أغرب من التاني: فرمين كان على الدكة، ولما الحكم هيرنانديز هيرنانديز دوره علشان يطرده كان اللاعب راح الحمام، والتاني لكانسيلو وإشارة النظارة اللي الحكم كينتيرو غونثاليث فهمها إنها «رفض» لقرار ليه.",
  "والصحيفة قالت إن الانفلاتين دول من لاعبين ساخنين مش بيشوهوا المسار المؤدب لبرشلونة فليك، لأنه من ما جه وهو بيزرع في اللاعيبة إن الاحتجاج مش بينفع، بالعكس بيجيب كروت صفرا ممكن بعدين تعمل إيقاف.",
  "وزادت إن رسالة المدرب وصلت لحد إن فريق 2026-2027 مش بس بيكسر رقم أقل عدد كروت صفرا، لكن كمان أقل عدد كروت بسبب الاحتجاج في المرحلة دي من الموسم.",
  "وحسب الصحيفة، برشلونة جمع 29 كارت أصفر في 24 ماتش، بمعدل أكتر شوية من كارت في الماتش: 25 في الدوري و3 في دوري الأبطال وواحد في الكأس، وتلاتة بس منهم كانوا احتجاج على قرارات الحكام، واحد لفرمين وواحد لبيدري في الدوري وواحد لرافينيا في دوري الأبطال، وكان على البرازيلي يتجنبه لأن الكروت في أوروبا أغلى.",
  "وأشارت إنه في المرحلة دي من الموسم مفيش لاعب غاب عن ماتش بسبب تراكم الكروت، وإن فيه لاعبين بس دلوقتي عندهم أربع كروت وهم لامين يامال وفرمين، مع ملاحظة إن اللاعب الأكتر تعرضًا للأخطاء هو نفسه الأكتر أخدًا للكروت.",
  "وحذّرت الصحيفة إن فرمين لو أخد كارت قدام ريال سوسيداد هيفوّت ماتشه المفضل: ديربي كورنيا."
 ],
 "title_ary": "برشلونة: 29 كارت أصفر في 24 ماتش... وتلاتة غير بسبب الاحتجاج",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي برشلونة بقيادة هانزي فليك من أقل الفرق احتجاجًا على التحكيم، حيت جمع 29 كارت أصفر في 24 ماتش (25 في الليغا و3 في دوري الأبطال وواحد في الكأس)، وتلاتة غير منهم بسبب الاحتجاج، رغم طرد فرمين وكانسيلو في أسابيع قليلة.",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي برشلونة شاف في أسابيع قليلة جوج لاعبين مطردين، والطردين كانو بسبب الاحتجاج وكل واحد أغرب من الآخر: فرمين كان فالدكة، ومنين الحكم هيرنانديز هيرنانديز قلب عليه باش يطردو كان اللاعب مشى للحمام، والتاني لكانسيلو وإشارة النضاضر اللي الحكم كينتيرو غونثاليث فهمها بلي هي «رفض» لقرار ديالو.",
  "والجورنال قالت بلي هاد الانفلاتين من جوج لاعبين سخونين ما كيشوهوش المسار المؤدب ديال برشلونة فليك، حيت من ما جا وهو كيغرس فاللاعبين بلي الاحتجاج ما كينفعش، بالعكس كيجيب كروت صفرا ممكن من بعد تعطي إيقاف.",
  "وزادت بلي رسالة المدرب وصلات حتى الفريق ديال 2026-2027 ماشي غير كيكسر رقم أقل عدد كروت صفرا، ولكن حتى أقل عدد كروت بسبب الاحتجاج فهاد المرحلة من الموسم.",
  "وحسب الجورنال، برشلونة جمع 29 كارت أصفر في 24 ماتش، بمعدل أكثر شوية من كارت فالماتش: 25 في الليغا و3 في دوري الأبطال وواحد في الكأس، وتلاتة غير منهم كانو احتجاج على قرارات الحكام، واحد لفرمين وواحد لبيدري في الليغا وواحد لرافينيا في دوري الأبطال، وكان على البرازيلي يتجنبو حيت الكروت في أوروبا أغلى.",
  "وأشارت بلي فهاد المرحلة من الموسم ما كاين حتى لاعب غاب على ماتش بسبب تراكم الكروت، وبلي كاين غير جوج لاعبين دابا عندهم ربعة كروت وهوما لامين يامال وفرمين، مع ملاحظة بلي اللاعب اللي كيتعرض للأخطاء أكثر هو نفسه اللي كياخد الكروت أكثر.",
  "وحذرات الجورنال بلي فرمين إلا خد كارت قدام ريال سوسيداد غادي يفوت الماتش المفضل ديالو: ديربي كورنيا."
 ],
 "title_arq": "برشلونة: 29 كارت أصفر في 24 ماتش... وتلاتة غير بسبب الاحتجاج",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي برشلونة بقيادة هانزي فليك من أقل الفرق احتجاجًا على التحكيم، حيت جمع 29 كارت أصفر في 24 ماتش (25 في الليغا و3 في دوري الأبطال وواحد في الكأس)، وتلاتة غير منهم بسبب الاحتجاج، رغم طرد فرمين وكانسيلو في أسابيع قليلة.",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي برشلونة شاف في أسابيع قليلة زوج لاعبين مطردين، والطردين كانو بسبب الاحتجاج وكل واحد أغرب من الآخر: فرمين كان في الدكة، ومنين الحكم هيرنانديز هيرنانديز قلب عليه باش يطردو كان اللاعب مشى للحمام، والتاني لكانسيلو وإشارة النضاضر اللي الحكم كينتيرو غونثاليث فهمها بلي هي «رفض» لقرار تاعو.",
  "والجورنال قالت بلي هاد الانفلاتين من زوج لاعبين سخونين ما كيشوهوش المسار المؤدب تاع برشلونة فليك، حيت من ما جا وهو كيغرس في اللاعبين بلي الاحتجاج ما ينفعش، بالعكس يجيب كروت صفرا ممكن من بعد تعطي إيقاف.",
  "وزادت بلي رسالة المدرب وصلات حتى الفريق تاع 2026-2027 ماشي غير يكسر رقم أقل عدد كروت صفرا، ولكن حتى أقل عدد كروت بسبب الاحتجاج في هاد المرحلة من الموسم.",
  "وحسب الجورنال، برشلونة جمع 29 كارت أصفر في 24 ماتش، بمعدل أكثر شوية من كارت في الماتش: 25 في الليغا و3 في دوري الأبطال وواحد في الكأس، وتلاتة غير منهم كانو احتجاج على قرارات الحكام، واحد لفرمين وواحد لبيدري في الليغا وواحد لرافينيا في دوري الأبطال، وكان على البرازيلي يتجنبو حيت الكروت في أوروبا أغلى.",
  "وأشارت بلي في هاد المرحلة من الموسم ما كاين حتى لاعب غاب على ماتش بسبب تراكم الكروت، وبلي كاين غير زوج لاعبين دابا عندهم ربعة كروت وهوما لامين يامال وفرمين، مع ملاحظة بلي اللاعب اللي يتعرض للأخطاء أكثر هو نفسه اللي ياخد الكروت أكثر.",
  "وحذرات الجورنال بلي فرمين إذا خد كارت قدام ريال سوسيداد غادي يفوت الماتش المفضل تاعو: ديربي كورنيا."
 ],
}

d['news'].insert(0, art)
d['photos']['cn392'] = {
 "src": "photos/cn392.jpg",
 "alt": "حكم يتحدث مع لاعبين خلال مباراة، صورة توضيحية",
 "pos": "50% 50%",
 "who": "حكم يتحدث مع لاعبين خلال مباراة (صورة توضيحية)",
 "who_en": "A referee talking to players during a match (illustrative photo)",
 "who_fr": "Un arbitre s’adressant à des joueurs pendant un match (photo d’illustration)",
 "author": "Ludovic Péron",
 "author_en": "Ludovic Péron",
 "license": "CC BY-SA 3.0",
 "page": "https://commons.wikimedia.org/wiki/File:Referee_-_Lausanne_vs_Sion_02_may_2012.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
