import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

a403 = {
 "id": "403",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T10:54:21Z",
 "photo": "cn403",
 "source": "موندو ديبورتيفو",
 "evidence": "training",
 "title": "برشلونة: بيدري وإسبارت يقتربان من التأهيل الطبي قبل مواجهة سوسيداد",
 "summary": "ذكرت «موندو ديبورتيفو» أن تشافي إسبارت (حصة ثالثة) وبيدري (يوم ثانٍ متتالٍ مع المجموعة) يقتربان من الحصول على التأهيل الطبي يوم السبت ودخول قائمة برشلونة أمام ريال سوسيداد، وأن هانزي فليك استعان مجددًا بلاعبي الفريق الثاني بينهم أوريان غورين، وأن الفوز سيجعل الفارق مع ريال مدريد 11 نقطة في الليلة.",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن هانزي فليك سيكسب لاعبين جديدين لمباراته الأخيرة في 2026، فتشابي إسبارت يتدرب للمرة الثالثة وبيدري يكرر العمل مع المجموعة لليوم الثاني على التوالي، وكلاهما يقترب من الحصول على التأهيل الطبي يوم السبت ودخول القائمة أمام ريال سوسيداد في «سبوتيفاي كامب نو» عند التاسعة مساءً بتوقيت إسبانيا.",
  "وأوضحت الصحيفة أنه بعد جلسة الفيديو الداخلية، ظهرت في الدقائق الخمس عشرة المفتوحة للإعلام محادثة قصيرة بين رافينيا وهانزي فليك قبل بداية التدريب.",
  "وأضافت أن المدرب الألماني استعان مجددًا بعدد من لاعبي الفريق الثاني: الحارس ماكس بونفيل (أربعة حراس يعملون دائمًا في تدريبات ما قبل المباريات)، والمدافع أليكس كامبوس، ولاعب الوسط أوريان غورين، والجناح جيسي بيسيو، في آخر حصة قبل عطلة عيد الميلاد، بينما لم يشارك وصيفا بطل العالم تحت 17 عامًا إبراهيما تونكارا وجوردي بيسكير.",
  "وأشارت إلى أنه مع عودة بيدري وإسبارت سيظهر ما إذا كان فليك سيستغني عن أحد لاعبي الأكاديمية أمام سوسيداد.",
  "وذكّرت الصحيفة بأن برشلونة يبحث عن ثلاث نقاط تحافظ على فارق الثماني نقاط على الأقل عن ريال مدريد، وأن الفوز سيجعله ينام على فارق 11 نقطة، لأن ريال مدريد سيختم الجولة يوم الأحد بمواجهة ديبورتيفو في «رياثور» عند التاسعة مساءً."
 ],
 "title_en": "Barcelona: Pedri and Espart close to medical clearance before Real Sociedad",
 "summary_en": "Mundo Deportivo reported that Xavi Espart, in his third session, and Pedri, working with the group for a second straight day, are close to being cleared on Saturday and joining Barcelona's squad against Real Sociedad, that Hansi Flick again called on B-team players including Orian Goren, and that a win would leave them 11 points clear of Real Madrid overnight.",
 "body_en": [
  "Mundo Deportivo reported that Hansi Flick will gain two players for his last match of 2026, with Xavi Espart training for the third time and Pedri working with the group for a second consecutive day, both close to medical clearance on Saturday and a place in the squad against Real Sociedad at Spotify Camp Nou at 9pm Spanish time.",
  "The newspaper said that after the internal video session, a brief conversation between Raphinha and Flick was visible in the 15 minutes open to the media before training began.",
  "It added that the German coach again used several B-team players: goalkeeper Max Bonfill (four keepers always work in pre-match sessions), centre-back Álex Campos, midfielder Orian Goren and winger Jesse Bisiwu, in the last session before the Christmas break, while the Under-17 World Cup runners-up Ebrima Tunkara and Jordi Pesquer did not take part.",
  "It noted that with Pedri and Espart back it remains to be seen whether Flick leaves out one of the academy players against Sociedad.",
  "The newspaper recalled that Barcelona are chasing three points to keep at least their eight-point lead over Real Madrid, and that a win would leave them 11 clear overnight, because Real Madrid close the round on Sunday against Deportivo at Riazor at 9pm."
 ],
 "title_fr": "Barcelone : Pedri et Espart proches du feu vert médical avant la Real Sociedad",
 "summary_fr": "Mundo Deportivo rapporte que Xavi Espart, à son troisième entraînement, et Pedri, avec le groupe pour un deuxième jour consécutif, sont proches d'être déclarés aptes samedi et d'intégrer le groupe contre la Real Sociedad, que Hansi Flick a de nouveau fait appel à des joueurs de l'équipe B dont Orian Goren, et qu'une victoire laisserait le Barça à 11 points du Real Madrid.",
 "body_fr": [
  "Mundo Deportivo rapporte que Hansi Flick gagnera deux joueurs pour son dernier match de 2026 : Xavi Espart s'entraîne pour la troisième fois et Pedri travaille avec le groupe pour un deuxième jour consécutif, tous deux proches d'un feu vert médical samedi et d'une place dans le groupe contre la Real Sociedad au Spotify Camp Nou à 21 heures.",
  "Le journal précise qu'après la séance vidéo interne, une brève conversation entre Raphinha et Flick a été visible dans les quinze minutes ouvertes aux médias avant l'entraînement.",
  "Il ajoute que l'entraîneur allemand a de nouveau utilisé plusieurs joueurs de l'équipe B : le gardien Max Bonfill (quatre gardiens travaillent toujours lors des séances d'avant-match), le défenseur Álex Campos, le milieu Orian Goren et l'ailier Jesse Bisiwu, lors de la dernière séance avant la trêve de Noël, tandis que les finalistes du Mondial U17 Ebrima Tunkara et Jordi Pesquer n'ont pas participé.",
  "Il note qu'avec le retour de Pedri et d'Espart, il faudra voir si Flick se passe de l'un des jeunes de l'académie contre la Real.",
  "Le journal rappelle que le Barça cherche trois points pour conserver au moins ses huit points d'avance sur le Real Madrid, et qu'une victoire le laisserait à 11 points, le Real clôturant la journée dimanche contre le Deportivo à Riazor à 21 heures."
 ],
 "title_arz": "برشلونة: بيدري وإسبارت قرب التأهيل الطبي قبل ماتش سوسيداد",
 "summary_arz": "«موندو ديبورتيفو» قالت إن تشافي إسبارت (حصة تالتة) وبيدري (يوم تاني على التوالي مع المجموعة) قرب ياخدوا التأهيل الطبي يوم السبت ويدخلوا قائمة برشلونة قدام ريال سوسيداد، وإن هانزي فليك استعان تاني بلاعيبة الفريق التاني ومنهم أوريان غورين، وإن الفوز هيخلي الفارق مع ريال مدريد 11 نقطة في الليلة.",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن هانزي فليك هيكسب لاعبين جداد لآخر ماتش ليه في 2026، لأن تشافي إسبارت بيتمرن للمرة التالتة وبيدري بيكرر الشغل مع المجموعة لليوم التاني على التوالي، وكل واحد فيهم قرب ياخد التأهيل الطبي يوم السبت ويدخل القائمة قدام ريال سوسيداد في «سبوتيفاي كامب نو» الساعة 9 بالليل بتوقيت إسبانيا.",
  "والصحيفة قالت إنه بعد جلسة الفيديو الداخلية، ظهرت في الـ15 دقيقة المفتوحة للإعلام كلام قصير بين رافينيا وهانزي فليك قبل بداية التمرين.",
  "وزادت إن المدرب الألماني استعان تاني بعدد من لاعيبة الفريق التاني: الحارس ماكس بونفيل (أربعة حراس بيشتغلوا دايمًا في تمارين ما قبل الماتشات)، والمدافع أليكس كامبوس، ولاعب الوسط أوريان غورين، والجناح جيسي بيسيو، في آخر حصة قبل عطلة الكريسماس، بينما ما شاركش وصيفي بطل العالم تحت 17 سنة إبراهيما تونكارا وجوردي بيسكير.",
  "وأشارت إنه مع رجوع بيدري وإسبارت هيبان إذا كان فليك هيستغنى عن واحد من لاعيبة الأكاديمية قدام سوسيداد.",
  "والصحيفة فكّرت إن برشلونة بيدور على تلات نقاط تحافظ على فارق التمانية نقاط على الأقل عن ريال مدريد، وإن الفوز هيخليه ينام على فارق 11 نقطة، لأن ريال مدريد هيقفل الجولة يوم الأحد قدام ديبورتيفو في «رياثور» الساعة 9 بالليل."
 ],
 "title_ary": "برشلونة: بيدري وإسبارت قريبين من التأهيل الطبي قبل ماتش سوسيداد",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي تشافي إسبارت (حصة تالتة) وبيدري (يوم تاني على التوالي مع المجموعة) قريبين ياخدو التأهيل الطبي نهار السبت ويدخلو لائحة برشلونة قدام ريال سوسيداد، وبلي هانزي فليك عوّل مرة أخرى على لاعبين من الفريق الثاني منهم أوريان غورين، وبلي الفوز غادي يخلي الفارق مع ريال مدريد 11 نقطة فالليلة.",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي هانزي فليك غادي يكسب لاعبين جداد لآخر ماتش ليه ف2026، حيت تشافي إسبارت كيتمرن للمرة التالتة وبيدري كيكرر الشغل مع المجموعة لليوم التاني على التوالي، وكل واحد فيهم قريب ياخد التأهيل الطبي نهار السبت ويدخل اللائحة قدام ريال سوسيداد ف«سبوتيفاي كامب نو» فالساعة 9 دالليل بتوقيت إسبانيا.",
  "والجورنال قالت بلي من بعد جلسة الفيديو الداخلية، بانت فـ15 دقيقة المفتوحة للإعلام هدرة قصيرة بين رافينيا وهانزي فليك قبل بداية التمرين.",
  "وزادت بلي المدرب الألماني عوّل مرة أخرى على عدد من لاعبين الفريق الثاني: الحارس ماكس بونفيل (ربعة حراس كيخدمو دايمًا فتمارين ما قبل الماتشات)، والمدافع أليكس كامبوس، ولاعب الوسط أوريان غورين، والجناح جيسي بيسيو، فآخر حصة قبل عطلة عيد الميلاد، بينما ما شاركوش وصيفي بطل العالم تحت 17 عام إبراهيما تونكارا وجوردي بيسكير.",
  "وأشارت بلي مع رجوع بيدري وإسبارت غادي يبان واش فليك غادي يستغنى على واحد من لاعبين الأكاديمية قدام سوسيداد.",
  "والجورنال ذكّرات بلي برشلونة كيقلب على ثلاثة نقط تحافظ على فارق التمانية نقط على الأقل على ريال مدريد، وبلي الفوز غادي يخليه يعس على فارق 11 نقطة، حيت ريال مدريد غادي يسد الدورة نهار الأحد قدام ديبورتيفو ف«رياثور» فالساعة 9 دالليل."
 ],
 "title_arq": "برشلونة: بيدري وإسبارت قريبين من التأهيل الطبي قبل ماتش سوسيداد",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي تشافي إسبارت (حصة تالتة) وبيدري (يوم تاني على التوالي مع المجموعة) قريبين ياخدو التأهيل الطبي نهار السبت ويدخلو لائحة برشلونة قدام ريال سوسيداد، وبلي هانزي فليك عوّل مرة أخرى على لاعبين من الفريق الثاني منهم أوريان غورين، وبلي الفوز غادي يخلي الفارق مع ريال مدريد 11 نقطة في الليلة.",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي هانزي فليك غادي يكسب لاعبين جداد لآخر ماتش ليه في 2026، حيت تشافي إسبارت يتمرن للمرة التالتة وبيدري يكرر الشغل مع المجموعة لليوم التاني على التوالي، وكل واحد فيهم قريب ياخد التأهيل الطبي نهار السبت ويدخل اللائحة قدام ريال سوسيداد في «سبوتيفاي كامب نو» في الساعة 9 تاع الليل بتوقيت إسبانيا.",
  "والجورنال قالت بلي من بعد جلسة الفيديو الداخلية، بانت في 15 دقيقة المفتوحة للإعلام هدرة قصيرة بين رافينيا وهانزي فليك قبل بداية التمرين.",
  "وزادت بلي المدرب الألماني عوّل مرة أخرى على عدد من لاعبين الفريق الثاني: الحارس ماكس بونفيل (ربعة حراس يخدمو دايمًا في تمارين ما قبل الماتشات)، والمدافع أليكس كامبوس، ولاعب الوسط أوريان غورين، والجناح جيسي بيسيو، في آخر حصة قبل عطلة عيد الميلاد، بينما ما شاركوش وصيفي بطل العالم تحت 17 عام إبراهيما تونكارا وجوردي بيسكير.",
  "وأشارت بلي مع رجوع بيدري وإسبارت غادي يبان واش فليك غادي يستغنى على واحد من لاعبين الأكاديمية قدام سوسيداد.",
  "والجورنال ذكّرات بلي برشلونة يقلب على ثلاثة نقط تحافظ على فارق التمانية نقط على الأقل على ريال مدريد، وبلي الفوز غادي يخليه يعس على فارق 11 نقطة، حيت ريال مدريد غادي يسد الدورة نهار الأحد قدام ديبورتيفو في «رياثور» في الساعة 9 تاع الليل."
 ],
}

a404 = {
 "id": "404",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T10:32:51Z",
 "photo": "cn404",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: قافلة رافينيا الخيرية تنطلق غدًا في بورتو أليغري... واللاعب يشارك بصورته",
 "summary": "ذكرت «موندو ديبورتيفو» أن رافينيا حوّل مبادرة خيرية في مدينته بورتو أليغري إلى تقليد سنوي في أعياد الميلاد، وأن قافلة خيرية ستنطلق غدًا السبت بين الخامسة والسابعة مساءً من حي فيلا ماريا دا كونسيساو، وأن اللاعب لن يحضر بسبب مباراة سوسيداد لكن صورته ستظهر بزي بابا نويل على شاحنة تحمل شعار «هدف من الحب».",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن رافينيا، مهاجم برشلونة الذي أتم للتو 30 عامًا، حوّل مبادرة خيرية ينظمها في مدينته بورتو أليغري إلى تقليد سنوي في أعياد الميلاد، موجّه خصوصًا إلى الأقل حظًا، وأنه لا ينسى أصوله المتواضعة ويشارك في التنظيم مع شريكته تايا بيلولي.",
  "وأوضحت الصحيفة أن هذه المرة ستكون «قافلة خيرية» تسير غدًا السبت 19 ديسمبر بين الخامسة والسابعة مساءً في شوارع بورتو أليغري، بانطلاق من حي فيلا ماريا دا كونسيساو، ولن يتمكن رافينيا من الحضور لأنه يلعب في التاسعة مساءً ضد ريال سوسيداد في «سبوتيفاي كامب نو»، ويتولى متعاونوه تنظيم الحدث.",
  "وأضافت أن صورة اللاعب ستكون حاضرة بزي بابا نويل على شاحنة كبيرة تسير بالفعل نحو بورتو أليغري بشعار «هدف من الحب»، ويمكن رؤيته فيها أيضًا بقميص برشلونة وهو يقبّل الشعار.",
  "وأشارت إلى أنه بعد مباراة برشلونة وسوسيداد سيبدأ رافينيا عطلته في أعياد الميلاد ويلتقي بأهله."
 ],
 "title_en": "Barcelona: Raphinha's charity convoy sets off in Porto Alegre on Saturday, with the player there in image",
 "summary_en": "Mundo Deportivo reported that Raphinha has turned a charity event in his hometown Porto Alegre into an annual Christmas tradition, that a convoy will set off on Saturday between 5pm and 7pm from the Vila Maria da Conceição neighbourhood, and that the player will not be there because of the Real Sociedad match but his image will appear dressed as Santa on a truck carrying the slogan 'a goal of love'.",
 "body_en": [
  "Mundo Deportivo reported that Raphinha, the Barcelona forward who has just turned 30, has turned a charity event in his hometown Porto Alegre into an annual Christmas tradition, aimed especially at the least fortunate, and that he does not forget his humble origins, organising it with his partner Taia Belloli.",
  "The newspaper said this time it will be a charity convoy running on Saturday 19 December between 5pm and 7pm through the streets of Porto Alegre, starting from the Vila Maria da Conceição neighbourhood, and that Raphinha will not be able to attend because he plays Real Sociedad at 9pm at Spotify Camp Nou, with his collaborators organising the event.",
  "It added that the player will be present in image, dressed as Santa on a large truck already on its way to Porto Alegre carrying the slogan 'Um gol de Amor', and that he can also be seen in it in the Barcelona shirt kissing the crest.",
  "The newspaper noted that after the Barcelona-Sociedad match Raphinha will begin his Christmas holiday and reunite with his family."
 ],
 "title_fr": "Barcelone : le convoi solidaire de Raphinha démarre samedi à Porto Alegre, le joueur présent en image",
 "summary_fr": "Mundo Deportivo rapporte que Raphinha a fait d'une action solidaire dans sa ville natale de Porto Alegre une tradition annuelle de Noël, qu'un convoi partira samedi entre 17 et 19 heures depuis le quartier Vila Maria da Conceição, et que le joueur, absent à cause du match contre la Real Sociedad, sera présent en image habillé en Père Noël sur un camion portant le slogan « un but d'amour ».",
 "body_fr": [
  "Mundo Deportivo rapporte que Raphinha, l'attaquant du Barça qui vient d'avoir 30 ans, a transformé une action solidaire dans sa ville natale de Porto Alegre en tradition annuelle de Noël, destinée en particulier aux plus démunis, et qu'il n'oublie pas ses origines modestes, l'organisant avec sa compagne Taia Belloli.",
  "Le journal précise qu'il s'agira cette fois d'un convoi solidaire qui circulera samedi 19 décembre entre 17 et 19 heures dans les rues de Porto Alegre, au départ du quartier Vila Maria da Conceição, et que Raphinha ne pourra pas y assister car il joue à 21 heures contre la Real Sociedad au Spotify Camp Nou, ses collaborateurs organisant l'événement.",
  "Il ajoute que le joueur sera présent en image, habillé en Père Noël sur un grand camion déjà en route vers Porto Alegre et portant le slogan « Um gol de Amor », et qu'on peut aussi l'y voir en maillot du Barça embrassant l'écusson.",
  "Le journal note qu'après le match Barça-Real Sociedad, Raphinha commencera ses vacances de Noël et retrouvera les siens."
 ],
 "title_arz": "برشلونة: قافلة رافينيا الخيرية بتنطلق بكرة في بورتو أليغري... واللاعب حاضر بصورته",
 "summary_arz": "«موندو ديبورتيفو» قالت إن رافينيا حوّل مبادرة خيرية في مدينته بورتو أليغري لتقليد سنوي في الكريسماس، وإن قافلة خيرية هتنطلق بكرة السبت بين 5 و7 بالليل من حي فيلا ماريا دا كونسيساو، وإن اللاعب مش هيحضر بسبب ماتش سوسيداد بس صورته هتظهر بلبس بابا نويل على شاحنة شايلة شعار «هدف من الحب».",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن رافينيا، مهاجم برشلونة اللي تم ليه 30 سنة، حوّل مبادرة خيرية بينظمها في مدينته بورتو أليغري لتقليد سنوي في الكريسماس، موجّه بالأخص للأقل حظًا، وإنه ما بينساش أصوله المتواضعة وبيشارك في التنظيم مع شريكته تايا بيلولي.",
  "والصحيفة قالت إن المرة دي هتكون «قافلة خيرية» بتمشي بكرة السبت 19 ديسمبر بين 5 و7 بالليل في شوارع بورتو أليغري، بانطلاق من حي فيلا ماريا دا كونسيساو، وإن رافينيا مش هيعرف يحضر لأنه بيلعب 9 بالليل قدام ريال سوسيداد في «سبوتيفاي كامب نو»، ومتعاونينه هما اللي بينظموا الحدث.",
  "وزادت إن صورة اللاعب هتكون موجودة بلبس بابا نويل على شاحنة كبيرة ماشية فعلًا ناحية بورتو أليغري بشعار «هدف من الحب»، وإنه ممكن يتشاف فيها كمان بقميص برشلونة وهو بيبوس الشعار.",
  "وأشارت إنه بعد ماتش برشلونة وسوسيداد هتبدأ عطلة رافينيا في الكريسماس وهيلاقي أهله."
 ],
 "title_ary": "برشلونة: قافلة رافينيا الخيرية كتنطلق غدا في بورتو أليغري... واللاعب حاضر بالصورة ديالو",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي رافينيا حوّل مبادرة خيرية فمدينتو بورتو أليغري لتقليد سنوي فعيد الميلاد، وبلي قافلة خيرية غادي تنطلق غدا السبت بين 5 و7 دالليل من حي فيلا ماريا دا كونسيساو، وبلي اللاعب ماشي غادي يحضر حيت عندو ماتش سوسيداد ولكن الصورة ديالو غادي تبان بلباس بابا نويل على كاميون شايلة شعار «هدف من الحب».",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي رافينيا، مهاجم برشلونة اللي تم ليه 30 عام، حوّل مبادرة خيرية كينظمها فمدينتو بورتو أليغري لتقليد سنوي فعيد الميلاد، موجّه بالأخص للأقل حظًا، وبلي ما كينساش أصولو المتواضعة وكيشارك فالتنظيم مع شريكتو تايا بيلولي.",
  "والجورنال قالت بلي المرة هادي غادي تكون «قافلة خيرية» كتمشي غدا السبت 19 دجنبر بين 5 و7 دالليل فشوارع بورتو أليغري، بانطلاق من حي فيلا ماريا دا كونسيساو، وبلي رافينيا ما غادي يقدرش يحضر حيت كيلعب 9 دالليل قدام ريال سوسيداد ف«سبوتيفاي كامب نو»، ومتعاونينو هوما اللي كينظمو الحدث.",
  "وزادت بلي صورة اللاعب غادي تكون حاضرة بلباس بابا نويل على كاميون كبير ماشي فعلًا ناحية بورتو أليغري بشعار «هدف من الحب»، وبلي ممكن يتشاف فيها حتى هو بقميص برشلونة وهو كيبوس الشعار.",
  "وأشارت بلي من بعد ماتش برشلونة وسوسيداد غادي تبدا عطلة رافينيا فعيد الميلاد وغادي يلاقي عائltو."
 ],
 "title_arq": "برشلونة: قافلة رافينيا الخيرية تنطلق غدا في بورتو أليغري... واللاعب حاضر بالصورة تاعو",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي رافينيا حوّل مبادرة خيرية في مدينتو بورتو أليغري لتقليد سنوي في عيد الميلاد، وبلي قافلة خيرية غادي تنطلق غدا السبت بين 5 و7 تاع الليل من حي فيلا ماريا دا كونسيساو، وبلي اللاعب ماشي غادي يحضر حيت عندو ماتش سوسيداد ولكن الصورة تاعو غادي تبان بلباس بابا نويل على كاميون شايلة شعار «هدف من الحب».",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي رافينيا، مهاجم برشلونة اللي تم ليه 30 عام، حوّل مبادرة خيرية ينظمها في مدينتو بورتو أليغري لتقليد سنوي في عيد الميلاد، موجّه بالأخص للأقل حظًا، وبلي ما ينساش أصولو المتواضعة ويشارك في التنظيم مع شريكتو تايا بيلولي.",
  "والجورنال قالت بلي المرة هادي غادي تكون «قافلة خيرية» تمشي غدا السبت 19 ديسمبر بين 5 و7 تاع الليل في شوارع بورتو أليغري، بانطلاق من حي فيلا ماريا دا كونسيساو، وبلي رافينيا ما غادي يقدرش يحضر حيت يلعب 9 تاع الليل قدام ريال سوسيداد في «سبوتيفاي كامب نو»، ومتعاونينو هوما اللي ينظمو الحدث.",
  "وزادت بلي صورة اللاعب غادي تكون حاضرة بلباس بابا نويل على كاميون كبير ماشي فعلًا ناحية بورتو أليغري بشعار «هدف من الحب»، وبلي ممكن يتشاف فيها حتى هو بقميص برشلونة وهو يبوس الشعار.",
  "وأشارت بلي من بعد ماتش برشلونة وسوسيداد غادي تبدا عطلة رافينيا في عيد الميلاد وغادي يلاقي عائلتو."
 ],
}

d['news'][0:0] = [a403, a404]
d['photos']['cn403'] = {
 "src": "photos/cn403.jpg",
 "alt": "شعار النادي على ملعب يوهان كرويف، صورة توضيحية",
 "pos": "50% 50%",
 "who": "شعار النادي على ملعب يوهان كرويف (صورة توضيحية)",
 "who_en": "The club crest at the Johan Cruyff stadium (illustrative photo)",
 "who_fr": "L’écusson du club au stade Johan Cruyff (photo d’illustration)",
 "author": "Enric",
 "author_en": "Enric",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:067_Ciutat_Esportiva_Joan_Gamper,_Futbol_Club_Barcelona_(Sant_Joan_Desp%C3%AD),_estadi_Johan_Cruyff.jpg",
}
d['photos']['cn404'] = {
 "src": "photos/cn404.jpg",
 "alt": "مدينة بورتو أليغري ليلًا، صورة توضيحية",
 "pos": "50% 50%",
 "who": "مدينة بورتو أليغري ليلًا (صورة توضيحية)",
 "who_en": "Porto Alegre at night (illustrative photo)",
 "who_fr": "Porto Alegre de nuit (photo d’illustration)",
 "author": "Felipe Valduga",
 "author_en": "Felipe Valduga",
 "license": "CC BY 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:Porto_Alegre_-_Brazil_Landscape-Night.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first ids', [n['id'] for n in d['news'][:3]])
