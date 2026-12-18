import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "420",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T16:32:05Z",
 "photo": "cn420",
 "source": "موندو ديبورتيفو",
 "title": "خيخون: «برشلونة كورة قدم شاملة... ومتعة إنك تشوفهم بيلعبوا»",
 "summary": "ذكرت «موندو ديبورتيفو» أن خواكين ألونسو، اللاعب السابق والمسؤول عن العلاقات المؤسسية في سبورتنغ خيخون، قال إن مواجهة برشلونة في ثمن نهائي كأس الملك ستكون «حفلة» وإن استقباله «جائزة»، ووصف أسلوب الفريق بأنه «كورة قدم شاملة» لا يملّ منها، مؤكدًا أن فريقه يفكر في تجاوز الدور رغم صعوبة المهمة.",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن سبورتنغ خيخون مثّله في قرعة ثمن نهائي كأس الملك خواكين ألونسو، اللاعب السابق والمسؤول الحالي عن العلاقات المؤسسية، وأنه تحدث بوضوح عن مواجهة برشلونة.",
  "وقال ألونسو: «نحن سعداء جدًا باستقبالهم، ولدينا سوابق جيدة معهم، بلاعبين لعبوا معهم مثل كيني ولويس إنريكي وأبيلاردو وديفيد فيا. وأول نهائي كأس ملك لعبنا كان أمام برشلونة، في عام 1981، وفاز الفريق الكتالوني 3-1. هم فريق محترم، لكننا بالطبع نفكر في تجاوز الدور، وهذا يمكن أن يحدث دائمًا في كرة القدم، ونحن متحمسون جدًا لأن القرعة أوقعتنا مع برشلونة».",
  "وأضاف أن المباراة في ملعب «إل مولينون-إنريكي كاسترو كيني» ستكون حفلة: «الأجواء ستكون جيدة جدًا، والقاعدة الجماهيرية تتفاعل دائمًا بشكل ممتاز. نحن سعداء بجمهورنا، وبأن نستقبل فريقًا مثل برشلونة هو جائزة. ستكون حفلة، سنستمتع جميعًا، ونفكر أيضًا في أننا نستطيع التأهل».",
  "وتابع: «المفاجآت في كرة القدم موجودة دائمًا. يمكننا المنافسة، لدينا فريق جيد جدًا، ويسعدنا استقبال برشلونة»، مضيفًا: «نقوم بمسابقة رائعة، ووصلنا إلى ثمن النهائي، وفي مباراة واحدة يمكن أن يحدث أي شيء».",
  "وأشاد بالمستوى الفني لبرشلونة: «إنها كورة قدم شاملة، وهم يقومون بذلك بشكل جيد جدًا. حقًا إنها متعة أن تراهم يلعبون، تلك الكثافة وهذا التحكم في اللعب والنتائج التي يحققونها. إنه نادٍ مُقدَّر جدًا في أستورياس وفي خيخون».",
  "وذكّرت الصحيفة بأن برشلونة كان الفريق الوحيد من بين المشاركين الأربعة في كأس السوبر الإسباني الذي لم يواجه فريقًا من الدرجة الأولى الفيدرالية في القرعة."
 ],
 "title_en": "Gijon: Barcelona are total football, it is a pleasure to watch them play",
 "summary_en": "Mundo Deportivo reported that Joaquin Alonso, a former player and now the institutional relations chief at Sporting Gijon, said the Copa del Rey round-of-16 tie with Barcelona will be a party and welcoming them is a prize, describing their football as total football that is a pleasure to watch, while insisting his side are thinking about going through.",
 "body_en": [
  "Mundo Deportivo reported that Sporting Gijon were represented at the Copa del Rey round-of-16 draw by Joaquin Alonso, a former player and the club's current head of institutional relations, who spoke plainly about facing Barcelona.",
  "Alonso said: 'We are delighted to welcome them, and we have good history with them, with players who played for them like Quini, Luis Enrique, Abelardo and David Villa. And the first Copa del Rey final we played was against Barcelona, in 1981, and the Catalan side won 3-1. They are a respected team, but of course we are thinking about getting through the tie, that can always happen in football, and we are very excited that the draw gave us Barcelona.'",
  "He added that the match at the El Molinon-Enrique Castro Quini stadium will be a party: 'The atmosphere will be very good, the fanbase always responds very well. We are delighted with our supporters, our sportinguistas. Being able to welcome a team like Barcelona is a prize. It will be a party, we will all enjoy it, and we are also thinking that we can go through.'",
  "He continued: 'Surprises in football are always there. We can compete, we have a very good team, and we are really delighted to welcome Barcelona', adding: 'We are having a great competition, we are already in the round of 16, and in a single match anything can happen.'",
  "He praised Barcelona's level: 'It is total football, they are doing it very well. The truth is it is a pleasure to watch them play, that intensity, that control of the game, the results they are getting. It is a club that is highly valued in Asturias, in Gijon.'",
  "The newspaper noted that Barcelona were the only one of the four Spanish Super Cup participants not drawn against a Primera RFEF side."
 ],
 "title_fr": "Gijón : « Barcelone, c'est du football total, c'est un plaisir de les voir jouer »",
 "summary_fr": "Mundo Deportivo rapporte que Joaquín Alonso, ancien joueur devenu responsable des relations institutionnelles de Gijón, a déclaré que la confrontation des huitièmes de Coupe du Roi avec Barcelone serait une fête et que les accueillir était un prix, qualifiant leur jeu de football total qu'il est un plaisir de regarder, tout en assurant que son équipe pense à se qualifier.",
 "body_fr": [
  "Mundo Deportivo rapporte que Gijón était représenté au tirage des huitièmes de finale de la Coupe du Roi par Joaquín Alonso, ancien joueur et actuel responsable des relations institutionnelles du club, qui s'est exprimé clairement sur cette confrontation avec Barcelone.",
  "Alonso a déclaré : « Nous sommes ravis de pouvoir les accueillir, et nous avons un bon historique avec eux, avec des joueurs qui ont joué chez eux comme Quini, Luis Enrique, Abelardo et David Villa. Et notre première finale de Coupe du Roi, nous l'avons jouée contre Barcelone, en 1981, et le club catalan a gagné 3-1. C'est une équipe respectée, mais bien sûr nous pensons à passer ce tour, cela peut toujours arriver au football, et nous sommes très enthousiastes que le tirage nous ait donné Barcelone. »",
  "Il a ajouté que le match au stade El Molinón-Enrique Castro Quini sera une fête : « L'ambiance sera très bonne, le public répond toujours très bien. Nous sommes ravis de nos supporters, de nos sportinguistas. Recevoir une équipe comme Barcelone est un prix. Ce sera une fête, nous allons tous en profiter, et nous pensons aussi que nous pouvons passer. »",
  "Il a poursuivi : « Les surprises au football sont toujours là. Nous pouvons rivaliser, nous avons une très bonne équipe, et nous sommes vraiment ravis d'accueillir Barcelone », ajoutant : « Nous faisons une grande compétition, nous sommes déjà en huitièmes, et sur un match unique tout peut arriver. »",
  "Il a loué le niveau du Barça : « C'est du football total, ils le font très bien. Franchement, c'est un plaisir de les voir jouer, cette intensité, cette maîtrise du jeu, les résultats qu'ils obtiennent. C'est un club très apprécié dans les Asturies, à Gijón. »",
  "Le journal note que Barcelone était le seul des quatre participants à la Supercoupe d'Espagne à ne pas affronter une équipe de Primera RFEF."
 ],
 "title_arz": "خيخون: «برشلونة كورة قدم شاملة... ومتعة إنك تشوفهم بيلعبوا»",
 "summary_arz": "«موندو ديبورتيفو» قالت إن خواكين ألونسو، اللاعب السابق والمسؤول عن العلاقات المؤسسية في سبورتنغ خيخون، قال إن مواجهة برشلونة في ثمن نهائي كأس الملك هتكون «حفلة» وإن استقباله «جائزة»، ووصف أسلوب الفريق بإنه «كورة قدم شاملة» مش بتمل، وأكد إن فريقه بيفكر في تجاوز الدور رغم صعوبة المهمة.",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن سبورتنغ خيخون مثّله في قرعة ثمن نهائي كأس الملك خواكين ألونسو، اللاعب السابق والمسؤول الحالي عن العلاقات المؤسسية، وإنه اتكلم بوضوح عن مواجهة برشلونة.",
  "وألونسو قال: «إحنا مبسوطين جدًا باستقبالهم، وعندنا سوابق حلوة معاهم، بلاعيبة لعبوا معاهم زي كيني ولويس إنريكي وأبيلاردو وديفيد فيا. وأول نهائي كأس ملك لعبنا كان قدام برشلونة، في 1981، والفريق الكتالوني كسب 3-1. هما فريق محترم، بس طبعًا إحنا بنفكر نتجاوز الدور، وده ممكن يحصل دايمًا في الكورة، وإحنا متحمسين جدًا إن القرعة حطتنا مع برشلونة».",
  "وزاد إن الماتش في ملعب «إل مولينون-إنريكي كاسترو كيني» هيكون حفلة: «الأجواء هتكون حلوة جدًا، والجمهور دايمًا بيتفاعل بشكل ممتاز. إحنا مبسوطين بجمهورنا، وبإننا نستقبل فريق زي برشلونة ده جائزة. هتكون حفلة، هنستمتع كلنا، وبنفكر كمان إننا نقدر نتأهل».",
  "وكمّل: «المفاجآت في الكورة موجودة دايمًا. نقدر ننافس، عندنا فريق كويس جدًا، وبيسعدنا نستقبل برشلونة»، وزاد: «إحنا بنعمل مسابقة حلوة، ووصلنا لثمن النهائي، وفي ماتش واحد ممكن يحصل أي حاجة».",
  "وأشاد بالمستوى الفني لبرشلونة: «دي كورة قدم شاملة، وهما بيعملوها بشكل كويس جدًا. بجد دي متعة إنك تشوفهم بيلعبوا، الكثافة دي والتحكم ده في اللعب والنتايج اللي بيحققوها. ده نادي مُقدَّر جدًا في أستورياس وفي خيخون».",
  "والصحيفة فكّرت إن برشلونة كان الفريق الوحيد من بين المشاركين الأربعة في كأس السوبر الإسباني اللي ما واجهش فريق من الدرجة الأولى الفيدرالية في القرعة."
 ],
 "title_ary": "خيخون: «برشلونة كورة قدم شاملة... ومتعة منين تشوفهم كيلعبو»",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي خواكين ألونسو، اللاعب السابق والمسؤول على العلاقات المؤسسية فسبورتنغ خيخون، قال بلي مواجهة برشلونة فثمن نهائي كأس الملك غادي تكون «حفلة» وبلي استقبالو «جائزة»، ووصف أسلوب الفريق بلي هو «كورة قدم شاملة» ما كتملش، وأكد بلي فريقو كيفكر يدوز الدور رغم صعوبة المهمة.",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي سبورتنغ خيخون مثّلو فقرعة ثمن نهائي كأس الملك خواكين ألونسو، اللاعب السابق والمسؤول دابا على العلاقات المؤسسية، وبلي هدر بوضوح على مواجهة برشلونة.",
  "وألونسو قال: «حنا فرحانين بزاف باستقبالهم، وعندنا سوابق زوينين معاهم، بلاعبين لعبو معاهم بحال كيني ولويس إنريكي وأبيلاردو وديفيد فيا. وأول نهائي كأس ملك لعبنا كان قدام برشلونة، ف1981، والفريق الكتالوني ربح 3-1. هوما فريق محترم، ولكن طبعًا حنا كيفكر ندوزو الدور، وهادشي ممكن يوقع دايمًا فالكورة، وحنا متحمسين بزاف بلي القرعة حطاتنا مع برشلونة».",
  "وزاد بلي الماتش فملعب «إل مولينون-إنريكي كاسترو كيني» غادي يكون حفلة: «الأجواء غادي تكون زوينة بزاف، والجمهور دايمًا كيتفاعل بشكل ممتاز. حنا فرحانين بجمهورنا، وبلي نستقبلو فريق بحال برشلونة هادي جائزة. غادي تكون حفلة، غادي نستمتعو كاملين، وكنفكرو حتى بلي نقدر ندوزو».",
  "وكمّل: «المفاجآت فالكورة موجودة دايمًا. نقدر ننافسو، عندنا فريق مزيان بزاف، وكيسعدنا نستقبلو برشلونة»، وزاد: «حنا كنديرو مسابقة زوينة، وصلنا لثمن النهائي، وفماتش واحد ممكن يوقع أي شي».",
  "وأشاد بالمستوى الفني لبرشلونة: «هادي كورة قدم شاملة، وهوما كيديروها بشكل مزيان بزاف. بالحق هادي متعة منين تشوفهم كيلعبو، هاد الكثافة وهاد التحكم فاللعب والنتايج اللي كيحققو. هادا نادي مقدَّر بزاف فأستورياس وفخيخون».",
  "والجورنال ذكّرات بلي برشلونة كان الفريق الوحيد من بين المشاركين الربعة فكأس السوبر الإسباني اللي ما واجهش فريق من الدرجة الأولى الفيدرالية فالقرعة."
 ],
 "title_arq": "خيخون: «برشلونة كورة قدم شاملة... ومتعة منين تشوفهم يلعبو»",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي خواكين ألونسو، اللاعب السابق والمسؤول على العلاقات المؤسسية في سبورتنغ خيخون، قال بلي مواجهة برشلونة في ثمن نهائي كأس الملك غادي تكون «حفلة» وبلي استقبالو «جائزة»، ووصف أسلوب الفريق بلي هو «كورة قدم شاملة» ما تملش، وأكد بلي فريقو يفكر يدوز الدور رغم صعوبة المهمة.",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي سبورتنغ خيخون مثّلو في قرعة ثمن نهائي كأس الملك خواكين ألونسو، اللاعب السابق والمسؤول دابا على العلاقات المؤسسية، وبلي هدر بوضوح على مواجهة برشلونة.",
  "وألونسو قال: «حنا فرحانين بزاف باستقبالهم، وعندنا سوابق زوينين معاهم، بلاعبين لعبو معاهم بحال كيني ولويس إنريكي وأبيلاردو وديفيد فيا. وأول نهائي كأس ملك لعبنا كان قدام برشلونة، في 1981، والفريق الكتالوني ربح 3-1. هوما فريق محترم، ولكن طبعًا حنا نفكرو ندوزو الدور، وهادشي ممكن يوقع دايمًا في الكورة، وحنا متحمسين بزاف بلي القرعة حطاتنا مع برشلونة».",
  "وزاد بلي الماتش في ملعب «إل مولينون-إنريكي كاسترو كيني» غادي يكون حفلة: «الأجواء غادي تكون زوينة بزاف، والجمهور دايمًا يتفاعل بشكل ممتاز. حنا فرحانين بجمهورنا، وبلي نستقبلو فريق بحال برشلونة هادي جائزة. غادي تكون حفلة، غادي نستمتعو كاملين، ونفكرو حتى بلي نقدر ندوزو».",
  "وكمّل: «المفاجآت في الكورة موجودة دايمًا. نقدر ننافسو، عندنا فريق مزيان بزاف، ويسعدنا نستقبلو برشلونة»، وزاد: «حنا نديرو مسابقة زوينة، وصلنا لثمن النهائي، وفي ماتش واحد ممكن يوقع أي شي».",
  "وأشاد بالمستوى الفني لبرشلونة: «هادي كورة قدم شاملة، وهوما يديروها بشكل مزيان بزاف. بالحق هادي متعة منين تشوفهم يلعبو، هاد الكثافة وهاد التحكم في اللعب والنتايج اللي يحققو. هادا نادي مقدَّر بزاف في أستورياس وفي خيخون».",
  "والجورنال ذكّرات بلي برشلونة كان الفريق الوحيد من بين المشاركين الربعة في كأس السوبر الإسباني اللي ما واجهش فريق من الدرجة الأولى الفيدرالية في القرعة."
 ],
}

d['news'].insert(0, art)
d['photos']['cn420'] = {
 "src": "photos/cn420.jpg",
 "alt": "ملعب إل مولينون في خيخون",
 "pos": "50% 50%",
 "who": "ملعب إل مولينون في خيخون",
 "who_en": "El Molinon stadium in Gijon",
 "who_fr": "Le stade El Molinon à Gijon",
 "author": "Zarz",
 "author_en": "Zarz",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:El_Molin%C3%B3n_Sporting-Real_Madrid_15-16.JPG",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
