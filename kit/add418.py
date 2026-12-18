import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "418",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T15:01:00Z",
 "photo": "cn418",
 "source": "«موندو ديبورتيفو» نقلًا عن «بارسا يونيفرسال»",
 "title": "مدرب سوسيداد قبل مواجهة برشلونة: «لازم نصدّق إننا نقدر نفوز»",
 "summary": "ذكر موقع «بارسا يونيفرسال» نقلًا عن «موندو ديبورتيفو» أن بيليغرينو ماتاراتزو، مدرب ريال سوسيداد، طالب لاعبيه بأفضل مستوى فردي وجماعي لمواجهة برشلونة في «سبوتيفاي كامب نو»، وقال إن الفريق يجب أن يؤمن بحظوظه، وإن برشلونة يمتلك جودة كبيرة ويسجل أربعة أهداف في المتوسط كل مباراة في الدوري.",
 "body": [
  "قال بيليغرينو ماتاراتزو، مدرب ريال سوسيداد، في مؤتمر صحافي عشية مواجهة برشلونة في «سبوتيفاي كامب نو» غدًا السبت في ختام 2026، إن فريقه يجب أن يحافظ على هدوئه بعد ثلاث هزائم متتالية في وقت سابق: «علينا أن نحافظ على تماسكنا. الآن بعد أن فزنا بهذه المباريات الثلاث نحن متمسكون بذلك. من المهم أن نرى الأمور بوضوح وأن نحلل أداءنا في كل مباراة».",
  "وأوضح الموقع أن سوسيداد استعاد التوازن بثلاثة انتصارات متتالية على توريينسي وخيتافي وريوس، وأن مدربه طالب لاعبيه بأعلى مستوى فردي وجماعي أمام برشلونة: «عندها فقط ستكون لدينا فرصة. عليك أن تصدق أنك قادر على الفوز، وأن تلتزم تمامًا، وأن تنافس من أجل الفوز. نحتاج من كل لاعب أن يقدم أفضل ما لديه غدًا».",
  "وأضاف ماتاراتزو: «كلما آمنّا بحظوظنا أكثر كبرت. مهما بدت الفرصة صغيرة، كلما رأيناها أكثر وتركزنا عليها أكثر وآمنا بها أكثر كبرت».",
  "وأشاد مدرب سوسيداد ببرشلونة: «لديهم جودة كبيرة، ويسجلون أربعة أهداف في المتوسط كل مباراة في الدوري، وسجلوا في كل مباراة هذا العام»."
 ],
 "title_en": "Real Sociedad coach before facing Barcelona: we have to believe we can win",
 "summary_en": "Barca Universal, citing Mundo Deportivo, reported that Real Sociedad coach Pellegrino Matarazzo demanded the highest individual and collective level from his players against Barcelona at Spotify Camp Nou, saying the team must believe they can win and that Barcelona have a lot of quality and average four goals a game in LaLiga.",
 "body_en": [
  "Real Sociedad coach Pellegrino Matarazzo said in his press conference on the eve of Saturday's meeting with Barcelona at Spotify Camp Nou that closes 2026 that his team must keep their composure after an earlier run of three straight defeats: 'We must maintain our composure. Now that we've won these three games, we're maintaining it. It's important to see things clearly and analyse our performance in each game.'",
  "The site noted that Real Sociedad have steadied with three consecutive wins over Torreense, Getafe and Reus, and that their coach demanded the highest individual and collective level against Barcelona: 'Only then will we have a chance. You have to believe you can win, commit fully, and compete to win. We need every player to give their absolute best tomorrow.'",
  "Matarazzo added: 'The more we believe in our chances, the greater they will be. However small the opportunity may seem, the more we see it, the more we focus on it, and the more we believe in it, the bigger it will become.'",
  "The Real Sociedad coach praised Barcelona: 'They have a lot of quality, average four goals per game in LaLiga, and have scored in every match this year.'"
 ],
 "title_fr": "L'entraîneur de la Real Sociedad avant le Barça : « Nous devons croire que nous pouvons gagner »",
 "summary_fr": "Le site Barca Universal, citant Mundo Deportivo, rapporte que l'entraîneur de la Real Sociedad, Pellegrino Matarazzo, a exigé le meilleur niveau individuel et collectif de ses joueurs face au Barça au Spotify Camp Nou, affirmant que l'équipe doit croire en ses chances et que Barcelone a beaucoup de qualité et marque quatre buts par match en moyenne en Liga.",
 "body_fr": [
  "L'entraîneur de la Real Sociedad, Pellegrino Matarazzo, a déclaré en conférence de presse à la veille du match de samedi contre Barcelone au Spotify Camp Nou qui clôt 2026 que son équipe devait garder son sang-froid après une série de trois défaites : « Nous devons garder notre calme. Maintenant que nous avons gagné ces trois matches, nous le maintenons. Il est important de voir les choses clairement et d'analyser notre performance à chaque match. »",
  "Le site note que la Real Sociedad s'est stabilisée avec trois victoires consécutives contre Torreense, Getafe et Reus, et que son entraîneur a exigé le plus haut niveau individuel et collectif face au Barça : « C'est seulement à cette condition que nous aurons une chance. Il faut croire que l'on peut gagner, s'engager pleinement et se battre pour gagner. Nous avons besoin que chaque joueur donne le meilleur de lui-même demain. »",
  "Matarazzo a ajouté : « Plus nous croyons en nos chances, plus elles grandissent. Aussi petite que paraisse l'occasion, plus nous la voyons, plus nous nous y concentrons et plus nous y croyons, plus elle grandira. »",
  "L'entraîneur de la Real Sociedad a loué Barcelone : « Ils ont beaucoup de qualité, marquent quatre buts par match en moyenne en Liga et ont marqué à chaque rencontre cette année. »"
 ],
 "title_arz": "مدرب سوسيداد قبل ماتش برشلونة: «لازم نصدّق إننا نقدر نفوز»",
 "summary_arz": "موقع «بارسا يونيفرسال» نقلًا عن «موندو ديبورتيفو» قال إن بيليغرينو ماتاراتزو، مدرب ريال سوسيداد، طالب لاعبيه بأحسن مستوى فردي وجماعي قدام برشلونة في «سبوتيفاي كامب نو»، وقال إن الفريق لازم يؤمن بحظوظه، وإن برشلونة عنده جودة كبيرة وبيسجل أربع أهداف في المتوسط كل ماتش في الدوري.",
 "body_arz": [
  "بيليغرينو ماتاراتزو، مدرب ريال سوسيداد، قال في مؤتمر صحافي عشية مواجهة برشلونة في «سبوتيفاي كامب نو» بكرة السبت في ختام 2026، إن فريقه لازم يحافظ على هدوئه بعد تلات هزايم متتالية في وقت سابق: «لازم نحافظ على تماسكنا. دلوقتي بعد ما كسبنا الماتشات التلاتة دي إحنا متمسكين بكده. مهم إننا نشوف الأمور بوضوح ونحلل أداءنا في كل ماتش».",
  "والموقع وضّح إن سوسيداد استعاد توازنه بتلات انتصارات متتالية على توريينسي وخيتافي وريوس، وإن مدربه طالب لاعبيه بأعلى مستوى فردي وجماعي قدام برشلونة: «ساعتها بس هتكون عندنا فرصة. لازم تصدّق إنك قادر تفوز، وتلتزم تمامًا، وتنافس علشان الفوز. محتاجين من كل لاعب يقدم أحسن ما عنده بكرة».",
  "وماتاراتزو زاد: «كل ما نأمن بحظوظنا أكتر تكبر. مهما كانت الفرصة صغيرة، كل ما شفناها أكتر وتركزنا عليها أكتر وأمنا بيها أكتر كبرت».",
  "ومدرب سوسيداد أشاد ببرشلونة: «عندهم جودة كبيرة، وبيسجلوا أربع أهداف في المتوسط كل ماتش في الدوري، وسجلوا في كل ماتش السنة دي»."
 ],
 "title_ary": "مدرب سوسيداد قبل ماتش برشلونة: «خاصنا نآمنو بلي نقدر نربحو»",
 "summary_ary": "موقع «بارسا يونيفرسال» نقلًا على «موندو ديبورتيفو» قال بلي بيليغرينو ماتاراتزو، مدرب ريال سوسيداد، طالب لاعبينو بأحسن مستوى فردي وجماعي قدام برشلونة ف«سبوتيفاي كامب نو»، وقال بلي الفريق خاصو يآمن بحظوظو، وبلي برشلونة عندو جودة كبيرة وكيسجل أربعة أهداف فالمتوسط فكل ماتش فالدوري.",
 "body_ary": [
  "بيليغرينو ماتاراتزو، مدرب ريال سوسيداد، قال فمؤتمر صحافي فالعشية ديال مواجهة برشلونة ف«سبوتيفاي كامب نو» غدا السبت فختام 2026، بلي فريقو خاصو يحافظ على هدوئو من بعد تلاتة هزايم متتالية فشي وقت قبل: «خاصنا نحافظو على تماسكنا. دابا من بعد ما ربحنا هاد التلاتة ماتشات حنا متمسكين بهادشي. مهم نراو الأمور بوضوح ونحللو أداءنا فكل ماتش».",
  "والموقع وضّح بلي سوسيداد استرجع توازنو بتلاتة انتصارات متتالية على توريينسي وخيتافي وريوس، وبلي مدربو طالب لاعبينو بأعلى مستوى فردي وجماعي قدام برشلونة: «تما فقط غادي تكون عندنا فرصة. خاصك تآمن بلي قادر تربح، وتلتزم تمامًا، وتنافس باش تربح. محتاجين من كل لاعب يعطي أحسن ما عندو غدا».",
  "وماتاراتزو زاد: «كل ما كنآمنو بحظوظنا أكثر كتكبر. مهما بانت الفرصة صغيرة، كل ما شفناها أكثر وتركزنا عليها أكثر وآمنا بها أكثر كبرات».",
  "ومدرب سوسيداد أشاد ببرشلونة: «عندهم جودة كبيرة، وكيسجلو أربعة أهداف فالمتوسط فكل ماتش فالدوري، وسجلو فكل ماتش هاد العام»."
 ],
 "title_arq": "مدرب سوسيداد قبل ماتش برشلونة: «خاصنا نآمنو بلي نقدر نربحو»",
 "summary_arq": "موقع «بارسا يونيفرسال» نقلًا على «موندو ديبورتيفو» قال بلي بيليغرينو ماتاراتزو، مدرب ريال سوسيداد، طالب لاعبينو بأحسن مستوى فردي وجماعي قدام برشلونة في «سبوتيفاي كامب نو»، وقال بلي الفريق خاصو يآمن بحظوظو، وبلي برشلونة عندو جودة كبيرة وكيسجل أربعة أهداف في المتوسط في كل ماتش في الدوري.",
 "body_arq": [
  "بيليغرينو ماتاراتزو، مدرب ريال سوسيداد، قال في مؤتمر صحافي في العشية تاع مواجهة برشلونة في «سبوتيفاي كامب نو» غدا السبت في ختام 2026، بلي فريقو خاصو يحافظ على هدوئو من بعد تلاتة هزايم متتالية في شي وقت قبل: «خاصنا نحافظو على تماسكنا. دابا من بعد ما ربحنا هاد التلاتة ماتشات حنا متمسكين بهادشي. مهم نراو الأمور بوضوح ونحللو أداءنا في كل ماتش».",
  "والموقع وضّح بلي سوسيداد استرجع توازنو بتلاتة انتصارات متتالية على توريينسي وخيتافي وريوس، وبلي مدربو طالب لاعبينو بأعلى مستوى فردي وجماعي قدام برشلونة: «تما فقط غادي تكون عندنا فرصة. خاصك تآمن بلي قادر تربح، وتلتزم تمامًا، وتنافس باش تربح. محتاجين من كل لاعب يعطي أحسن ما عندو غدا».",
  "وماتاراتزو زاد: «كل ما نآمنو بحظوظنا أكثر تكبر. مهما بانت الفرصة صغيرة، كل ما شفناها أكثر وتركزنا عليها أكثر وآمنا بها أكثر كبرات».",
  "ومدرب سوسيداد أشاد ببرشلونة: «عندهم جودة كبيرة، ويسجلو أربعة أهداف في المتوسط في كل ماتش في الدوري، وسجلو في كل ماتش هاد العام»."
 ],
}

d['news'].insert(0, art)
d['photos']['cn418'] = {
 "src": "photos/cn418.jpg",
 "alt": "ملعب أنويتا في سان سيباستيان",
 "pos": "50% 50%",
 "who": "ملعب أنويتا في سان سيباستيان",
 "who_en": "Anoeta stadium in San Sebastian",
 "who_fr": "Le stade d’Anoeta à Saint-Sébastien",
 "author": "Bhgh543bgf",
 "author_en": "Bhgh543bgf",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Anoeta_05,_Euskal_Herria.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
