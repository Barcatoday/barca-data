import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

a414 = {
 "id": "414",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T14:13:34Z",
 "photo": "cn414",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة أخرج سبورتنغ خيخون في تسع مواجهات كأسية من تسع... ولم يخسر نهائي 1981",
 "summary": "ذكرت «موندو ديبورتيفو» أن برشلونة أخرج سبورتنغ خيخون في كل المواجهات الكأسية التسع التي جمعتهما، وأنه فاز بالنهائي الوحيد بينهما في موسم 1980-1981 بنتيجة 3-1، وأن آخر لقاء رسمي بين الفريقين كان في 1 مارس 2017 حين فاز برشلونة 6-1 في «سبوتيفاي كامب نو».",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن قرعة ثمن نهائي كأس الملك أوقعت برشلونة مع سبورتنغ خيخون من الدرجة الثانية، وهو فريق لم يواجهه برشلونة منذ نحو عشر سنوات في الدوري، لكنه أخرجه في كل المواجهات الكأسية التسع التي جمعتهما.",
  "وأوضحت الصحيفة أن الفريقين لعبا نهائيًا واحدًا في موسم 1980-1981، وفاز فيه برشلونة 3-1 في ملعب «بيثينتي كالديرون».",
  "وأضافت أن المباراة ستُقام بين الثلاثاء 5 والخميس 7 يناير على ملعب «إل مولينون-إنريكي كاسترو كيني» الذي يتسع لنحو 30 ألف متفرج، وأن سبورتنغ خيخون بقيادة مدربه نيكولاس لاركامون بلغ ثمن النهائي بعد إخراجه غيخويلو (3-1) وساباديل (3-0) وقادش 4-2 بعد التمديد ليلة الخميس، وأنه سجل تسعة أهداف ولم يستقبل أي هدف في هذه الأدوار.",
  "وذكّرت بأن آخر لقاء رسمي بين الفريقين كان في 1 مارس 2017 حين فاز برشلونة 6-1 في «سبوتيفاي كامب نو»، وأن آخر مواجهة في «إل مولينون» كانت في 24 سبتمبر 2016."
 ],
 "title_en": "Barcelona have knocked Sporting Gijon out in all nine cup ties, and won the only final in 1981",
 "summary_en": "Mundo Deportivo reported that Barcelona have eliminated Sporting Gijon in all nine cup ties between them, that they won the only final between the two in 1980-81 by 3-1, and that the last official meeting was on 1 March 2017 when Barcelona won 6-1 at Spotify Camp Nou.",
 "body_en": [
  "Mundo Deportivo reported that the Copa del Rey round-of-16 draw paired Barcelona with second-tier Sporting Gijon, a side Barcelona have not faced in the league for about ten years but have eliminated in all nine cup ties between them.",
  "The newspaper noted that the two clubs met in one final, in 1980-81, which Barcelona won 3-1 at the Vicente Calderon.",
  "It added that the tie will be played between Tuesday 5 and Thursday 7 January at the El Molinon-Enrique Castro Quini stadium, which holds around 30,000, and that Sporting, coached by Nicolas Larcamon, reached the last 16 by eliminating Guijuelo (3-1), Sabadell (3-0) and Cadiz 4-2 after extra time on Thursday night, scoring nine goals and conceding none in those rounds.",
  "It recalled that the last official meeting between the sides was on 1 March 2017 when Barcelona won 6-1 at Spotify Camp Nou, and that the last meeting at El Molinon was on 24 September 2016."
 ],
 "title_fr": "Barcelone a éliminé Gijón lors de ses neuf confrontations de Coupe, et a gagné la seule finale de 1981",
 "summary_fr": "Mundo Deportivo rapporte que Barcelone a éliminé Gijón lors des neuf confrontations de Coupe entre les deux clubs, qu'il a gagné l'unique finale entre eux en 1980-1981 sur le score de 3-1, et que le dernier match officiel remonte au 1er mars 2017, une victoire 6-1 au Spotify Camp Nou.",
 "body_fr": [
  "Mundo Deportivo rapporte que le tirage des huitièmes de la Coupe du Roi a opposé Barcelone à Gijón, club de deuxième division qu'il n'a pas affronté en championnat depuis une dizaine d'années mais qu'il a éliminé lors des neuf confrontations de Coupe entre les deux équipes.",
  "Le journal précise que les deux clubs ont disputé une finale, en 1980-1981, remportée 3-1 par le Barça au stade Vicente Calderón.",
  "Il ajoute que la confrontation se jouera entre le mardi 5 et le jeudi 7 janvier au stade El Molinón-Enrique Castro Quini, d'une capacité d'environ 30 000 places, et que Gijón, entraîné par Nicolás Larcamón, s'est qualifié en éliminant Guijuelo (3-1), Sabadell (3-0) et Cadix 4-2 après prolongation jeudi soir, avec neuf buts marqués et aucun encaissé sur ces tours.",
  "Il rappelle que le dernier match officiel entre les deux équipes date du 1er mars 2017, une victoire 6-1 du Barça au Spotify Camp Nou, et que la dernière rencontre à El Molinón a eu lieu le 24 septembre 2016."
 ],
 "title_arz": "برشلونة أخرج سبورتنغ خيخون في 9 مواجهات كأسية من 9... وكسب نهائي 1981",
 "summary_arz": "«موندو ديبورتيفو» قالت إن برشلونة أخرج سبورتنغ خيخون في كل المواجهات الكأسية التسعة اللي جمعتهم، وإنه كسب النهائي الوحيد بينهم في موسم 1980-1981 بنتيجة 3-1، وإن آخر لقاء رسمي بين الفريقين كان في 1 مارس 2017 لما كسب برشلونة 6-1 في «سبوتيفاي كامب نو».",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن قرعة ثمن نهائي كأس الملك حطت برشلونة قدام سبورتنغ خيخون من الدرجة التانية، وهو فريق برشلونة ما واجهوش من حوالي عشر سنين في الدوري، بس أخرجه في كل المواجهات الكأسية التسعة اللي جمعتهم.",
  "والصحيفة وضّحت إن الفريقين لعبوا نهائي واحد في موسم 1980-1981، وكسبه برشلونة 3-1 في ملعب «بيثينتي كالديرون».",
  "وزادت إن الماتش هيتلعب بين التلات 5 والخميس 7 يناير على ملعب «إل مولينون-إنريكي كاسترو كيني» اللي بياخد حوالي 30 ألف متفرج، وإن سبورتنغ خيخون بقيادة مدربه نيكولاس لاركامون وصل لثمن النهائي بعد ما أخرج غيخويلو (3-1) وساباديل (3-0) وقادش 4-2 بعد التمديد ليلة الخميس، وإنه سجل تسعة أهداف وما استقبلش ولا هدف في الأدوار دي.",
  "وفكّرت إن آخر لقاء رسمي بين الفريقين كان في 1 مارس 2017 لما كسب برشلونة 6-1 في «سبوتيفاي كامب نو»، وإن آخر مواجهة في «إل مولينون» كانت في 24 سبتمبر 2016."
 ],
 "title_ary": "برشلونة خرّج سبورتنغ خيخون ف9 مواجهات كأسية من 9... وربح نهائي 1981",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي برشلونة خرّج سبورتنغ خيخون فكل المواجهات الكأسية التسعة اللي جمعتهم، وبلي ربح النهائي الوحيد بينهم فموسم 1980-1981 بنتيجة 3-1، وبلي آخر لقاء رسمي بين الفريقين كان ف1 مارس 2017 منين ربح برشلونة 6-1 ف«سبوتيفاي كامب نو».",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي قرعة ثمن نهائي كأس الملك حطات برشلونة قدام سبورتنغ خيخون من الدرجة الثانية، وهو فريق برشلونة ما واجهوش من حوالي عشر سنين فالدوري، ولكن خرّجو فكل المواجهات الكأسية التسعة اللي جمعتهم.",
  "والجورنال وضّحت بلي الفريقين لعبو نهائي واحد فموسم 1980-1981، وربحو برشلونة 3-1 فملعب «بيثينتي كالديرون».",
  "وزادت بلي الماتش غادي يتلعب بين التلات 5 والخميس 7 يناير فملعب «إل مولينون-إنريكي كاسترو كيني» اللي كياخد حوالي 30 ألف متفرج، وبلي سبورتنغ خيخون تحت قيادة مدربو نيكولاس لاركامون وصل لثمن النهائي من بعد ما خرّج غيخويلو (3-1) وساباديل (3-0) وقادش 4-2 من بعد التمديد ليلة الخميس، وبلي سجل تسعة أهداف وما استقبلش حتى هدف فهاد الأدوار.",
  "وذكّرات بلي آخر لقاء رسمي بين الفريقين كان ف1 مارس 2017 منين ربح برشلونة 6-1 ف«سبوتيفاي كامب نو»، وبلي آخر مواجهة ف«إل مولينون» كانت ف24 شتنبر 2016."
 ],
 "title_arq": "برشلونة خرّج سبورتنغ خيخون في 9 مواجهات كأسية من 9... وربح نهائي 1981",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي برشلونة خرّج سبورتنغ خيخون في كل المواجهات الكأسية التسعة اللي جمعتهم، وبلي ربح النهائي الوحيد بينهم في موسم 1980-1981 بنتيجة 3-1، وبلي آخر لقاء رسمي بين الفريقين كان في 1 مارس 2017 منين ربح برشلونة 6-1 في «سبوتيفاي كامب نو».",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي قرعة ثمن نهائي كأس الملك حطات برشلونة قدام سبورتنغ خيخون من الدرجة الثانية، وهو فريق برشلونة ما واجهوش من حوالي عشر سنين في الدوري، ولكن خرّجو في كل المواجهات الكأسية التسعة اللي جمعتهم.",
  "والجورنال وضّحت بلي الفريقين لعبو نهائي واحد في موسم 1980-1981، وربحو برشلونة 3-1 في ملعب «بيثينتي كالديرون».",
  "وزادت بلي الماتش غادي يتلعب بين التلات 5 والخميس 7 يناير في ملعب «إل مولينون-إنريكي كاسترو كيني» اللي ياخد حوالي 30 ألف متفرج، وبلي سبورتنغ خيخون تحت قيادة مدربو نيكولاس لاركامون وصل لثمن النهائي من بعد ما خرّج غيخويلو (3-1) وساباديل (3-0) وقادش 4-2 من بعد التمديد ليلة الخميس، وبلي سجل تسعة أهداف وما استقبلش حتى هدف في هاد الأدوار.",
  "وذكّرات بلي آخر لقاء رسمي بين الفريقين كان في 1 مارس 2017 منين ربح برشلونة 6-1 في «سبوتيفاي كامب نو»، وبلي آخر مواجهة في «إل مولينون» كانت في 24 سبتمبر 2016."
 ],
}

a415 = {
 "id": "415",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T14:15:09Z",
 "photo": "cn415",
 "source": "موندو ديبورتيفو",
 "title": "ثلاثة من أبناء لا ماسيا في سبورتنغ خيخون... أحدهم ظهر لأول مرة مع فليك",
 "summary": "ذكرت «موندو ديبورتيفو» أن قائمة سبورتنغ خيخون، منافس برشلونة في ثمن نهائي كأس الملك، تضم ثلاثة لاعبين سابقين في برشلونة: أندريس كوينكا الذي ظهر مع الفريق الأول في عهد هانزي فليك، وكونراد دي لا فوينتي الذي لعب ثلاث مباريات مع رونالد كومان، وأليكس كوريديرا الذي فاز بأول دوري شباب أوروبي في تاريخ النادي.",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن سبورتنغ خيخون، منافس برشلونة في ثمن نهائي كأس الملك، يضم في صفوفه ثلاثة لاعبين سابقين في النادي الكتالوني، أولهم أندريس كوينكا.",
  "وأوضحت الصحيفة أن كوينكا، المولود في أداموث بقرطبة والمنتقل إلى لا ماسيا في 2019 من إشبيلية، ظهر لأول مرة مع الفريق الأول في 1 أكتوبر 2024 وهو في سن 17، حين أشركه هانزي فليك في الدقائق الأخيرة من مباراة دوري أبطال أوروبا أمام يونغ بويز السويسري التي انتهت 5-0 في «سبوتيفاي كامب نو»، ودخل بدلًا من إينيغو مارتينيث في الدقيقة 84، لكن المدرب الألماني لم يعتمد عليه بعد ذلك.",
  "وأضافت أن المدافع (19 عامًا) بيع إلى كومو بقيادة سيسك فابريغاس ويُلعب حاليًا معارًا في سبورتنغ خيخون عادة في مركز الظهير الأيسر، وأن برشلونة يحتفظ بنسبة من قيمة أي بيع مستقبلي له.",
  "وأشارت إلى أن اللاعب الثاني هو الأميركي كونراد دي لا فوينتي (25 عامًا)، الجناح السريع الذي جاء من «دام» في الصغر ولعب ثلاث مباريات مع الفريق الأول في موسم 2020-2021 تحت قيادة رونالد كومان، اثنتين في دوري الأبطال (4-0 على دينامو كييف و3-0 على فيرينتسفاروش) وواحدة في الكأس (2-0 في «كورنيا» بعد التمديد)، قبل أن يرحل إلى مارسيليا مقابل ثلاثة ملايين يورو ويُعار إلى أولمبياكوس وإيبار ثم يُباع للوزان ويُعار إلى سبتة، وهو الآن ملك لسبورتنغ لكنه يعاني إصابة.",
  "وذكرت أن الثالث هو أليكس كوريديرا (30 عامًا)، لاعب الوسط الأيسر صاحب الجودة العالية والذي ساعد في الفوز بأول دوري شباب أوروبي في تاريخ برشلونة في موسم 2013-2014، وأنه بعد مرحلته مع الشبان لعب في فرق ديبورتيفو وألميريا وفالنسيا ب ثم في فرق مرسيا وباداخوث وتينيريفي وكيمكي الروسي قبل أن ينتقل إلى سبورتنغ في صيف 2025، وهو أيضًا يتعافى من إصابة."
 ],
 "title_en": "Three La Masia graduates at Sporting Gijon, one of them handed his debut by Flick",
 "summary_en": "Mundo Deportivo reported that Sporting Gijon, Barcelona's opponents in the Copa del Rey round of 16, have three former Barcelona players in their squad: Andres Cuenca, who made his first-team debut under Hansi Flick, Konrad de la Fuente, who played three games under Ronald Koeman, and Alex Corredera, who won the club's first UEFA Youth League.",
 "body_en": [
  "Mundo Deportivo reported that Sporting Gijon, Barcelona's opponents in the Copa del Rey round of 16, have three former Barcelona players in their ranks, the first being Andres Cuenca.",
  "The newspaper said Cuenca, born in Adamuz in Cordoba and who joined La Masia in 2019 from Sevilla, made his first-team debut on 1 October 2024 aged 17, when Hansi Flick sent him on in the closing minutes of the 5-0 Champions League win over Young Boys at Spotify Camp Nou, replacing Inigo Martinez in the 84th minute, though the German coach did not call on him again.",
  "It added that the defender, now 19, was sold to Como under Cesc Fabregas and is on loan at Sporting Gijon, usually playing at left-back, and that Barcelona retain a percentage of any future sale.",
  "It said the second is the American Konrad de la Fuente, 25, the rapid winger who came through Damm and played three first-team games in 2020-21 under Ronald Koeman, two in the Champions League (4-0 against Dynamo Kyiv and 3-0 against Ferencvaros) and one in the Copa (2-0 at Cornella after extra time), before leaving for Marseille for three million euros, being loaned to Olympiacos and Eibar, sold to Lausanne and loaned to Ceuta, and is now owned by Sporting but injured.",
  "It noted that the third is Alex Corredera, 30, the left-footed midfielder of real quality who helped win Barcelona's first UEFA Youth League in 2013-14, and who after his youth spell passed through the B teams of Deportivo, Almeria and Valencia and the senior sides of Murcia, Badajoz, Tenerife and Kimki in Russia before joining Sporting in summer 2025, and is also recovering from injury."
 ],
 "title_fr": "Trois anciens de La Masia à Gijón, dont un lancé par Flick",
 "summary_fr": "Mundo Deportivo rapporte que Gijón, adversaire du Barça en huitièmes de la Coupe du Roi, compte trois anciens joueurs de Barcelone : Andrés Cuenca, qui a débuté avec l'équipe première sous Hansi Flick, Konrad de la Fuente, qui a joué trois matches sous Ronald Koeman, et Àlex Corredera, vainqueur de la première Youth League du club.",
 "body_fr": [
  "Mundo Deportivo rapporte que Gijón, adversaire du Barça en huitièmes de finale de la Coupe du Roi, compte trois anciens joueurs du club catalan, le premier étant Andrés Cuenca.",
  "Le journal précise que Cuenca, né à Adamuz (Cordoue) et arrivé à La Masia en 2019 en provenance de Séville, a débuté avec l'équipe première le 1er octobre 2024 à 17 ans, lorsque Hansi Flick l'a fait entrer dans les dernières minutes du succès 5-0 en Ligue des champions contre Young Boys au Spotify Camp Nou, remplaçant Iñigo Martínez à la 84e minute, sans être rappelé ensuite par l'entraîneur allemand.",
  "Il ajoute que le défenseur, aujourd'hui âgé de 19 ans, a été vendu à Côme, entraîné par Cesc Fàbregas, et est prêté à Gijón, où il joue le plus souvent arrière gauche, le Barça conservant un pourcentage d'une éventuelle vente future.",
  "Il indique que le deuxième est l'Américain Konrad de la Fuente, 25 ans, ailier rapide passé par Damm qui a joué trois matches avec l'équipe première en 2020-2021 sous Ronald Koeman, deux en Ligue des champions (4-0 contre le Dynamo Kiev et 3-0 contre Ferencváros) et un en Coupe (2-0 à Cornellà après prolongation), avant de partir à Marseille pour trois millions d'euros, d'être prêté à l'Olympiacos et à Eibar, vendu à Lausanne puis prêté à Ceuta ; il appartient désormais à Gijón mais est blessé.",
  "Il note que le troisième est Àlex Corredera, 30 ans, milieu gauche de grande qualité qui a contribué à la première Youth League de l'histoire du Barça en 2013-2014, et qui, après sa formation, est passé par les équipes B de La Corogne, Almeria et Valence puis par Murcie, Badajoz, Tenerife et Kimki en Russie avant de rejoindre Gijón à l'été 2025 ; il se remet aussi d'une blessure."
 ],
 "title_arz": "تلاتة من ولاد لا ماسيا في سبورتنغ خيخون... واحد فيهم ظهر أول مرة مع فليك",
 "summary_arz": "«موندو ديبورتيفو» قالت إن قائمة سبورتنغ خيخون، منافس برشلونة في ثمن نهائي كأس الملك، فيها تلات لاعيبة سابقين في برشلونة: أندريس كوينكا اللي ظهر مع الفريق الأول في عهد هانزي فليك، وكونراد دي لا فوينتي اللي لعب تلات ماتشات مع رونالد كومان، وأليكس كوريديرا اللي كسب أول دوري شباب أوروبي في تاريخ النادي.",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن سبورتنغ خيخون، منافس برشلونة في ثمن نهائي كأس الملك، عنده في صفوفه تلات لاعيبة سابقين في النادي الكتالوني، أولهم أندريس كوينكا.",
  "والصحيفة وضّحت إن كوينكا، المولود في أداموث بقرطبة والمنتقل للا ماسيا في 2019 من إشبيلية، ظهر أول مرة مع الفريق الأول في 1 أكتوبر 2024 وهو عنده 17 سنة، لما هانزي فليك دخّله في الدقايق الأخيرة من ماتش دوري أبطال أوروبا قدام يونغ بويز السويسري اللي خلص 5-0 في «سبوتيفاي كامب نو»، ودخل بدل إينيغو مارتينيث في الدقيقة 84، بس المدرب الألماني ما اعتمدش عليه بعد كده.",
  "وزادت إن المدافع (19 سنة) اتباع لكومو بقيادة سيسك فابريغاس وملعوب حاليًا معار في سبورتنغ خيخون عادة في مركز الظهير الشمال، وإن برشلونة محتفظ بنسبة من قيمة أي بيع مستقبلي ليه.",
  "وأشارت إن اللاعب التاني هو الأميركي كونراد دي لا فوينتي (25 سنة)، الجناح السريع اللي جه من «دام» وهو صغير ولعب تلات ماتشات مع الفريق الأول في موسم 2020-2021 تحت قيادة رونالد كومان، اتنين في دوري الأبطال (4-0 على دينامو كييف و3-0 على فيرينتسفاروش) وواحدة في الكأس (2-0 في «كورنيا» بعد التمديد)، قبل ما يمشي لمارسيليا مقابل تلات مليون يورو ويتعار لأولمبياكوس وإيبار وبعدها يتباع للوزان ويتعار لسبتة، ودلوقتي هو ملك لسبورتنغ بس بيعاني إصابة.",
  "وذكرت إن التالت هو أليكس كوريديرا (30 سنة)، لاعب الوسط الشمال صاحب الجودة العالية واللي ساعد في الفوز بأول دوري شباب أوروبي في تاريخ برشلونة في موسم 2013-2014، وإنه بعد مرحلته مع الشبان لعب في فرق ديبورتيفو وألميريا وفالنسيا ب وبعدها في فرق مرسيا وباداخوث وتينيريفي وكيمكي الروسي قبل ما ينتقل لسبورتنغ في صيف 2025، وهو كمان بيتعافى من إصابة."
 ],
 "title_ary": "تلاتة من ولاد لا ماسيا فسبورتنغ خيخون... واحد فيهم ظهر أول مرة مع فليك",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي لائحة سبورتنغ خيخون، منافس برشلونة فثمن نهائي كأس الملك، فيها تلاتة لاعبين سابقين فبرشلونة: أندريس كوينكا اللي ظهر مع الفريق الأول فعهد هانزي فليك، وكونراد دي لا فوينتي اللي لعب تلاتة ماتشات مع رونالد كومان، وأليكس كوريديرا اللي ربح أول دوري شباب أوروبي فتاريخ النادي.",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي سبورتنغ خيخون، منافس برشلونة فثمن نهائي كأس الملك، عندو فصفوفو تلاتة لاعبين سابقين فالنادي الكتالوني، أولهم أندريس كوينكا.",
  "والجورنال وضّحت بلي كوينكا، المولود فأداموث بقرطبة والمنتقل للا ماسيا ف2019 من إشبيلية، ظهر أول مرة مع الفريق الأول ف1 أكتوبر 2024 وهو عندو 17 عام، منين هانزي فليك دخّلو فالدقايق الأخيرة من ماتش دوري أبطال أوروبا قدام يونغ بويز السويسري اللي سد 5-0 ف«سبوتيفاي كامب نو»، ودخل بدل إينيغو مارتينيث فالدقيقة 84، ولكن المدرب الألماني ما عوّلش عليه من بعد.",
  "وزادت بلي المدافع (19 عام) اتباع لكومو تحت قيادة سيسك فابريغاس وملعوب دابا معار فسبورتنغ خيخون عادة فالظهير اليسار، وبلي برشلونة محتفظ بنسبة من قيمة أي بيع مستقبلي ليه.",
  "وأشارت بلي اللاعب التاني هو الأميركي كونراد دي لا فوينتي (25 عام)، الجناح السريع اللي جا من «دام» وهو صغير ولعب تلاتة ماتشات مع الفريق الأول فموسم 2020-2021 تحت قيادة رونالد كومان، جوج فدوري الأبطال (4-0 على دينامو كييف و3-0 على فيرينتسفاروش) وواحدة فالكأس (2-0 ف«كورنيا» من بعد التمديد)، قبل ما يمشي لمارسيليا مقابل تلاتة مليون يورو ويتعار لأولمبياكوس وإيبار ومن بعد يتباع للوزان ويتعار لسبتة، ودابا هو ملك لسبورتنغ ولكن كيعاني إصابة.",
  "وذكرت بلي التالت هو أليكس كوريديرا (30 عام)، لاعب الوسط اليسار صاحب الجودة العالية واللي عاون فالفوز بأول دوري شباب أوروبي فتاريخ برشلونة فموسم 2013-2014، وبلي من بعد مرحلتو مع الشبان لعب ففرق ديبورتيفو وألميريا وفالنسيا ب ومن بعد ففرق مرسيا وباداخوث وتينيريفي وكيمكي الروسي قبل ما ينتقل لسبورتنغ فصيف 2025، وهو حتى هو كيتعافى من إصابة."
 ],
 "title_arq": "تلاتة من ولاد لا ماسيا في سبورتنغ خيخون... واحد فيهم ظهر أول مرة مع فليك",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي لائحة سبورتنغ خيخون، منافس برشلونة في ثمن نهائي كأس الملك، فيها تلاتة لاعبين سابقين في برشلونة: أندريس كوينكا اللي ظهر مع الفريق الأول في عهد هانزي فليك، وكونراد دي لا فوينتي اللي لعب تلاتة ماتشات مع رونالد كومان، وأليكس كوريديرا اللي ربح أول دوري شباب أوروبي في تاريخ النادي.",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي سبورتنغ خيخون، منافس برشلونة في ثمن نهائي كأس الملك، عندو في صفوفو تلاتة لاعبين سابقين في النادي الكتالوني، أولهم أندريس كوينكا.",
  "والجورنال وضّحت بلي كوينكا، المولود في أداموث بقرطبة والمنتقل للا ماسيا في 2019 من إشبيلية، ظهر أول مرة مع الفريق الأول في 1 أكتوبر 2024 وهو عندو 17 عام، منين هانزي فليك دخّلو في الدقايق الأخيرة من ماتش دوري أبطال أوروبا قدام يونغ بويز السويسري اللي سد 5-0 في «سبوتيفاي كامب نو»، ودخل بدل إينيغو مارتينيث في الدقيقة 84، ولكن المدرب الألماني ما عوّلش عليه من بعد.",
  "وزادت بلي المدافع (19 عام) اتباع لكومو تحت قيادة سيسك فابريغاس وملعوب دابا معار في سبورتنغ خيخون عادة في الظهير اليسار، وبلي برشلونة محتفظ بنسبة من قيمة أي بيع مستقبلي ليه.",
  "وأشارت بلي اللاعب التاني هو الأميركي كونراد دي لا فوينتي (25 عام)، الجناح السريع اللي جا من «دام» وهو صغير ولعب تلاتة ماتشات مع الفريق الأول في موسم 2020-2021 تحت قيادة رونالد كومان، زوج في دوري الأبطال (4-0 على دينامو كييف و3-0 على فيرينتسفاروش) وواحدة في الكأس (2-0 في «كورنيا» من بعد التمديد)، قبل ما يمشي لمارسيليا مقابل تلاتة مليون يورو ويتعار لأولمبياكوس وإيبار ومن بعد يتباع للوزان ويتعار لسبتة، ودابا هو ملك لسبورتنغ ولكن كيعاني إصابة.",
  "وذكرت بلي التالت هو أليكس كوريديرا (30 عام)، لاعب الوسط اليسار صاحب الجودة العالية واللي عاون في الفوز بأول دوري شباب أوروبي في تاريخ برشلونة في موسم 2013-2014، وبلي من بعد مرحلتو مع الشبان لعب في فرق ديبورتيفو وألميريا وفالنسيا ب ومن بعد في فرق مرسيا وباداخوث وتينيريفي وكيمكي الروسي قبل ما ينتقل لسبورتنغ في صيف 2025، وهو حتى هو يتعافى من إصابة."
 ],
}

d['news'][0:0] = [a414, a415]
d['photos']['cn414'] = {
 "src": "photos/cn414.jpg",
 "alt": "كأس الملك في متحف النادي، صورة توضيحية",
 "pos": "50% 40%",
 "who": "كأس الملك في متحف النادي (صورة توضيحية)",
 "who_en": "The Copa del Rey trophy in the club museum (illustrative photo)",
 "who_fr": "Le trophée de la Coupe du Roi au musée du club (photo d’illustration)",
 "author": "Ank Kumar",
 "author_en": "Ank Kumar",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_Experience_(_Ank_Kumar,_INFOSYS_Limited_)_22.jpg",
}
d['photos']['cn415'] = {
 "src": "photos/cn415.jpg",
 "alt": "مدخل كامب نو، صورة توضيحية",
 "pos": "50% 50%",
 "who": "مدخل كامب نو (صورة توضيحية)",
 "who_en": "A Camp Nou entrance (illustrative photo)",
 "who_fr": "Une entrée du Camp Nou (photo d’illustration)",
 "author": "CAPTAIN RAJU",
 "author_en": "CAPTAIN RAJU",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_in_2021.06.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first ids', [n['id'] for n in d['news'][:3]])
