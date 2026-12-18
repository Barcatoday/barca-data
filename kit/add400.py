import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "400",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T09:00:00Z",
 "photo": "cn400",
 "source": "بارسا يونيفرسال",
 "title": "برشلونة: بويان كركيتش يتوقع أن يصبح الظهور الأول في سن 15 أمرًا عاديًا",
 "summary": "ذكر موقع «بارسا يونيفرسال» أن بويان كركيتش، المنسق الكروي في برشلونة، قال في مقابلة إن الظهور الأول مع الفريق الأول في سن 15 سيصبح قريبًا أمرًا عاديًا، وإن التعامل مع الشبان يحتاج مقاربة فردية لأن لكل لاعب شخصية وحساسية مختلفة، محذرًا من أن تقليد حالتي لامين يامال وكوبارسي بدل اعتبارهما استثناءين فيه خطر.",
 "body": [
  "قال بويان كركيتش، المنسق الكروي في برشلونة، في مقابلة إن الظهور الأول مع الفريق الأول في سن 15 سيصبح قريبًا أمرًا عاديًا، بحسب ما نقله موقع «بارسا يونيفرسال».",
  "وأوضح بويان أن التعامل مع الشبان يحتاج مقاربة فردية: «لكل لاعب شخصية وحساسية مختلفة. عليك أن تفهم كيف يتكيف مع التغييرات حتى ترشده في الانتقال إلى كرة القدم الاحترافية»، مضيفًا: «لا يجب أن نحدّ من اللاعبين في سنوات تكوينهم».",
  "وكانت السن التي يظهر بها لاعبو لا ماسيا مع الفريق الأول تتراجع في السنوات الأخيرة، وآخرهم أوريان غورين الذي لعب الشوط الثاني كاملًا أمام ريال سرقسطة في كأس الملك، وأصبح اللاعب السابع عشر من أكاديمية النادي الذي يظهر مع الفريق الأول في عهد هانزي فليك، بعد لامين يامال الذي ظهر في سن 15 ووصل إلى 100 مباراة مع الفريق الأول قبل أن يتم 18 عامًا.",
  "وذكّر التقرير بأن بويان نفسه خاض 48 مباراة مع الفريق الأول في موسمه الأول تحت قيادة فرانك ريكارد وهو في سن 17، لكن مسيرته لم تنطلق بعد ذلك، إذ تحوّلت الضغوط والتوقعات الكبيرة عليه إلى عبء حدّ من مسيرته في القمة.",
  "وتوقع بويان أن تتراجع السن أكثر في السنوات المقبلة: «قبل 20 عامًا لم يكن شائعًا أن تظهر مع الفريق الأول في هذه السن المبكرة. قريبًا سيكون عاديًا أن تظهر في سن 15»، مضيفًا: «اليوم تُعطى الأولوية لأشياء مختلفة، القدرات البدنية صارت أهم». وأشار التقرير إلى أن إبراهيما تونكارا (16 عامًا) قريب من الظهور الأول، لكنه حذّر من أن اعتبار حالتي لامين وكوبارسي قاعدة بدل استثناءين قد يضر بتكوين اللاعبين."
 ],
 "title_en": "Barcelona: Bojan Krkic expects a debut at 15 to become normal",
 "summary_en": "Barca Universal reported that Barcelona football coordinator Bojan Krkic said in an interview that a first-team debut at 15 will soon be normal, that working with young players needs an individual approach because every player has a different personality and sensitivity, and warned that treating Lamine Yamal and Cubarsí as the norm rather than exceptions carries risk.",
 "body_en": [
  "Barcelona football coordinator Bojan Krkic said in an interview that a first-team debut at 15 will soon become normal, according to Barca Universal.",
  "Bojan explained that working with young players needs an individual approach: 'Every player has a different personality and sensitivity. You have to understand how they adapt to changes in order to guide them through the transition to professional football', adding: 'We shouldn't limit players during their developmental years.'",
  "The age at which La Masia players reach the first team has been falling in recent seasons, the latest being Orian Goren, who played the whole second half against Real Zaragoza in the Copa del Rey and became the 17th academy player to debut under Hansi Flick, after Lamine Yamal, who debuted at 15 and reached 100 first-team appearances before turning 18.",
  "The report recalled that Bojan himself made 48 first-team appearances in his breakthrough season under Frank Rijkaard at 17, but his career did not take off afterwards, as the pressure and expectations placed on him became a burden that limited his time at the top.",
  "Bojan predicted the age will fall further: '20 years ago, it wasn't common to make your first-team debut at such a young age. Soon, it'll be normal to debut at 15', adding: 'Nowadays, different things are prioritised. Physical abilities are more important.' The report noted that Ebrima Tunkara, 16, is close to a debut, but warned that treating Lamine and Cubarsí as the norm rather than exceptions could harm players' development."
 ],
 "title_fr": "Barcelone : Bojan Krkic s'attend à ce qu'un premier match à 15 ans devienne normal",
 "summary_fr": "Barca Universal rapporte que le coordinateur football du Barça, Bojan Krkic, a déclaré dans un entretien qu'un premier match avec l'équipe première à 15 ans deviendra bientôt normal, que le travail avec les jeunes exige une approche individuelle car chaque joueur a sa personnalité et sa sensibilité, et mis en garde contre le fait de prendre Lamine Yamal et Cubarsí pour la norme plutôt que pour des exceptions.",
 "body_fr": [
  "Le coordinateur football du Barça, Bojan Krkic, a déclaré dans un entretien qu'un premier match avec l'équipe première à 15 ans deviendra bientôt normal, selon Barca Universal.",
  "Bojan explique que le travail avec les jeunes exige une approche individuelle : « Chaque joueur a une personnalité et une sensibilité différentes. Il faut comprendre comment il s'adapte aux changements pour l'accompagner dans la transition vers le football professionnel », ajoutant : « Nous ne devons pas limiter les joueurs pendant leurs années de formation. »",
  "L'âge auquel les joueurs de La Masia atteignent l'équipe première baisse ces dernières saisons, le dernier en date étant Orian Goren, qui a joué toute la seconde période contre le Real Saragosse en Coupe du Roi et est devenu le 17e joueur de l'académie à débuter sous Hansi Flick, après Lamine Yamal, lancé à 15 ans et auteur de 100 matches avec l'équipe première avant ses 18 ans.",
  "Le site rappelle que Bojan lui-même a disputé 48 matches avec l'équipe première lors de sa saison de révélation sous Frank Rijkaard à 17 ans, mais que sa carrière n'a pas décollé ensuite, la pression et les attentes pesant sur lui devenant un fardeau qui a limité son temps au plus haut niveau.",
  "Bojan prédit que l'âge baissera encore : « Il y a 20 ans, il n'était pas courant de débuter avec l'équipe première à un âge aussi jeune. Bientôt, ce sera normal de débuter à 15 ans », ajoutant : « Aujourd'hui, d'autres choses sont prioritaires. Les capacités physiques comptent davantage. » Le site note qu'Ebrima Tunkara, 16 ans, est proche d'un premier match, mais avertit que prendre Lamine et Cubarsí pour la norme plutôt que pour des exceptions pourrait nuire à la formation des joueurs."
 ],
 "title_arz": "برشلونة: بويان كركيتش بيتوقع إن الظهور الأول في سن 15 يبقى عادي",
 "summary_arz": "موقع «بارسا يونيفرسال» قال إن بويان كركيتش، المنسق الكروي في برشلونة، قال في مقابلة إن الظهور الأول مع الفريق الأول في سن 15 هيكون قريب عادي، وإن التعامل مع الشبان محتاج مقاربة فردية لأن كل لاعب عنده شخصية وحساسية مختلفة، وحذّر من إن اعتبار حالتي لامين يامال وكوبارسي قاعدة بدل استثناءين فيه خطر.",
 "body_arz": [
  "بويان كركيتش، المنسق الكروي في برشلونة، قال في مقابلة إن الظهور الأول مع الفريق الأول في سن 15 هيكون قريب عادي، حسب ما نقله موقع «بارسا يونيفرسال».",
  "وبويان وضّح إن التعامل مع الشبان محتاج مقاربة فردية: «كل لاعب عنده شخصية وحساسية مختلفة. لازم تفهم إزاي بيتكيف مع التغييرات علشان ترشده في الانتقال لكورة القدم الاحترافية»، وزاد: «ما ينفعش نحد من اللاعيبة في سنين تكوينهم».",
  "والسن اللي بيظهر بيها لاعيبة لا ماسيا مع الفريق الأول بقت بتنزل في السنين الأخيرة، وآخرهم أوريان غورين اللي لعب الشوط التاني كله قدام ريال سرقسطة في كأس الملك، وبقى اللاعب الـ17 من أكاديمية النادي اللي بيظهر مع الفريق الأول في عهد هانزي فليك، بعد لامين يامال اللي ظهر في سن 15 ووصل لـ100 ماتش مع الفريق الأول قبل ما يتم 18 سنة.",
  "والتقرير فكّر إن بويان نفسه لعب 48 ماتش مع الفريق الأول في موسمه الأول تحت قيادة فرانك ريكارد وهو عنده 17 سنة، بس مسيرته ما انطلقتش بعد كده، لأن الضغوط والتوقعات الكبيرة عليه بقت عبء حدّ من مسيرته في القمة.",
  "وبويان توقع إن السن تنزل أكتر في السنين الجاية: «قبل 20 سنة ما كانش شائع إنك تظهر مع الفريق الأول في السن المبكرة دي. قريب هيبقى عادي إنك تظهر في سن 15»، وزاد: «النهاردة فيه حاجات تانية بتاخد الأولوية، القدرات البدنية بقت أهم». والتقرير أشار إن إبراهيما تونكارا (16 سنة) قريب من الظهور الأول، بس حذّر إن اعتبار حالتي لامين وكوبارسي قاعدة بدل استثناءين ممكن يضر بتكوين اللاعيبة."
 ],
 "title_ary": "برشلونة: بويان كركيتش كيتوقع بلي الظهور الأول فسن 15 غادي يولي عادي",
 "summary_ary": "موقع «بارسا يونيفرسال» قال بلي بويان كركيتش، المنسق الكروي فبرشلونة، قال فمقابلة بلي الظهور الأول مع الفريق الأول فسن 15 غادي يولي قريب عادي، وبلي التعامل مع الشبان كيحتاج مقاربة فردية حيت كل لاعب عندو شخصية وحساسية مختلفة، وحذّر من بلي اعتبار حالتي لامين يامال وكوبارسي قاعدة بدل استثناءات فيه خطر.",
 "body_ary": [
  "بويان كركيتش، المنسق الكروي فبرشلونة، قال فمقابلة بلي الظهور الأول مع الفريق الأول فسن 15 غادي يولي قريب عادي، حسب ما نقلو موقع «بارسا يونيفرسال».",
  "وبويان وضّح بلي التعامل مع الشبان كيحتاج مقاربة فردية: «كل لاعب عندو شخصية وحساسية مختلفة. خاصك تفهم كيفاش كيتكيف مع التغييرات باش ترشدو فالانتقال لكورة القدم الاحترافية»، وزاد: «ما ينفعش نحدو من اللاعبين فسنين التكوين ديالهم».",
  "والسن اللي كيظهرو بيه لاعبين لا ماسيا مع الفريق الأول بقا كينزل فالسنين الأخيرة، وآخرهم أوريان غورين اللي لعب الشوط الثاني كامل قدام ريال سرقسطة فكأس الملك، وولّى اللاعب الـ17 من أكاديمية النادي اللي كيظهر مع الفريق الأول فعهد هانزي فليك، من بعد لامين يامال اللي ظهر فسن 15 ووصل ل100 ماتش مع الفريق الأول قبل ما يتم 18 عام.",
  "والتقرير ذكّر بلي بويان نفسو لعب 48 ماتش مع الفريق الأول فموسمو الأول تحت قيادة فرانك ريكارد وهو عندو 17 عام، ولكن مسيرتو ما انطلقاتش من بعد، حيت الضغوط والتوقعات الكبيرة عليه ولات عبء حدّ من مسيرتو فالقمة.",
  "وبويان توقع بلي السن تنزل أكثر فالسنين الجاية: «قبل 20 عام ما كانش شائع بلي تظهر مع الفريق الأول فهاد السن المبكرة. قريب غادي يولي عادي بلي تظهر فسن 15»، وزاد: «اليوم كاين حوايج أخرى كتاخد الأولوية، القدرات البدنية ولات أهم». والتقرير أشار بلي إبراهيما تونكارا (16 عام) قريب من الظهور الأول، ولكن حذّر بلي اعتبار حالتي لامين وكوبارسي قاعدة بدل استثناءات ممكن يضر بتكوين اللاعبين."
 ],
 "title_arq": "برشلونة: بويان كركيتش يتوقع بلي الظهور الأول في سن 15 غادي يولي عادي",
 "summary_arq": "موقع «بارسا يونيفرسال» قال بلي بويان كركيتش، المنسق الكروي في برشلونة، قال في مقابلة بلي الظهور الأول مع الفريق الأول في سن 15 غادي يولي قريب عادي، وبلي التعامل مع الشبان يحتاج مقاربة فردية حيت كل لاعب عندو شخصية وحساسية مختلفة، وحذّر من بلي اعتبار حالتي لامين يامال وكوبارسي قاعدة بدل استثناءات فيه خطر.",
 "body_arq": [
  "بويان كركيتش، المنسق الكروي في برشلونة، قال في مقابلة بلي الظهور الأول مع الفريق الأول في سن 15 غادي يولي قريب عادي، حسب ما نقلو موقع «بارسا يونيفرسال».",
  "وبويان وضّح بلي التعامل مع الشبان يحتاج مقاربة فردية: «كل لاعب عندو شخصية وحساسية مختلفة. لازم تفهم كيفاش يتكيف مع التغييرات باش ترشدو في الانتقال لكورة القدم الاحترافية»، وزاد: «ما ينفعش نحدو من اللاعبين في سنين التكوين تاعهم».",
  "والسن اللي يظهرو بيه لاعبين لا ماسيا مع الفريق الأول بقا ينزل في السنين الأخيرة، وآخرهم أوريان غورين اللي لعب الشوط الثاني كامل قدام ريال سرقسطة في كأس الملك، وولّى اللاعب الـ17 من أكاديمية النادي اللي يظهر مع الفريق الأول في عهد هانزي فليك، من بعد لامين يامال اللي ظهر في سن 15 ووصل ل100 ماتش مع الفريق الأول قبل ما يتم 18 عام.",
  "والتقرير ذكّر بلي بويان نفسو لعب 48 ماتش مع الفريق الأول في موسمه الأول تحت قيادة فرانك ريكارد وهو عندو 17 عام، ولكن مسيرتو ما انطلقاتش من بعد، حيت الضغوط والتوقعات الكبيرة عليه ولات عبء حدّ من مسيرتو في القمة.",
  "وبويان توقع بلي السن تنزل أكثر في السنين الجاية: «قبل 20 عام ما كانش شائع بلي تظهر مع الفريق الأول في هاد السن المبكرة. قريب غادي يولي عادي بلي تظهر في سن 15»، وزاد: «اليوم كاين حوايج أخرى تاخد الأولوية، القدرات البدنية ولات أهم». والتقرير أشار بلي إبراهيما تونكارا (16 عام) قريب من الظهور الأول، ولكن حذّر بلي اعتبار حالتي لامين وكوبارسي قاعدة بدل استثناءات ممكن يضر بتكوين اللاعبين."
 ],
}

d['news'].insert(0, art)
d['photos']['cn400'] = {
 "src": "photos/cn400.jpg",
 "alt": "المدينة الرياضية خوان غامبر وملعب يوهان كرويف، صورة توضيحية",
 "pos": "50% 50%",
 "who": "المدينة الرياضية خوان غامبر وملعب يوهان كرويف (صورة توضيحية)",
 "who_en": "The Joan Gamper training base and the Johan Cruyff stadium (illustrative photo)",
 "who_fr": "Le centre d’entraînement Joan Gamper et le stade Johan Cruyff (photo d’illustration)",
 "author": "Enric",
 "author_en": "Enric",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:010_Ciutat_Esportiva_Joan_Gamper_(Sant_Joan_Desp%C3%AD),_camp_de_gespa_i_estadi_Johan_Cruyff.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
