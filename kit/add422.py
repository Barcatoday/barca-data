import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "422",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
 "photo": "cn422",
 "source": "«موندو ديبورتيفو»",
 "title": "18 ديسمبر 2010: خماسية برشلونة الأولى في ملعب إسبانيول",
 "summary": "في 18 ديسمبر 2010 فاز برشلونة على إسبانيول 1-5 في الجولة السادسة عشرة من الليغا على ملعب كورنيا-إل برات، وهي المرة الأولى التي يسجل فيها الفريق خمسة أهداف في ملعب البيريكوس، بأهداف بيدرو (هدفين) ودفيد فيا (هدفين) وتشافي، في مباراة لم يكن فيها إسبانيول قد خسر أي نقطة على أرضه ذلك الموسم.",
 "body": [
  "في مثل هذا اليوم من عام 2010 حقق برشلونة ما لم يكن قد حققه قبل ذلك في ملعب إسبانيول: الفوز في الديربي بخمسة أهداف. المباراة، التي أقيمت في 18 ديسمبر 2010 على ملعب كورنيا-إل برات ضمن الجولة السادسة عشرة من الليغا، انتهت بنتيجة 1-5، وكانت قيمتها مضاعفة لأن إسبانيول لم يكن قد خسر أي نقطة أمام جمهوره في ذلك الموسم ولم يكن قد استقبل سوى هدفين على ملعبه حتى ذلك الحين.",
  "افتتح بيدرو التسجيل في الدقيقة 18 بلمسة أنهى بها تمريرة ليونيل ميسي، وقلّده تشافي بعد إحدى عشرة دقيقة بعد خطأ نصفي من داني ألفيش أتاح له تجاوز الحارس كارلوس كاميني، ثم عاد بيدرو في الشوط الثاني واستغل ارتداد كاميني ليسجل الثالث. وبعد هدف إسبانيول الوحيد أكمل دفيد فيا الخماسية بهدفين، الأول بتمريرة من ميسي والثاني في الدقائق الأخيرة بتمريرة من تشافي.",
  "وكتبت كرونيكو «موندو ديبورتيفو» لهذه المباراة، بتوقيع فرانسيسك أغيلار، أن بيدرو «حقق تتويجه النهائي كلاعب كرة شامل، وكان حاسمًا بالكرة وبمن دونها، ولم يكن لعمله وهدفيْه ثمن».",
  "وكان الفوز في كورنيا تاسع انتصار متتالٍ لبرشلونة خارج أرضه، وثبّت الفريق في صدارة الليغا في ذلك الموسم، في واحدة من أكثر أسابيع ديسمبر إنتاجًا لهجومه.",
  "فقبل ستة أيام من الديربي، وتحديدًا على ملعب كامب نو، كان فريق المدرب بيب غوارديولا قد سجل خماسية أخرى، هذه المرة في مرمى ريال سوسييداد بأهداف ميسي (هدفين) وفيا وإنييستا وبويان، ليكون رصيد الفريق عشرة أهداف مقابل هدف واحد في ستة أيام فقط.",
  "ويبقى ذلك الانتصار مرجعًا في تاريخ مواجهات الفريقين، إذ يجمع بين رقم غير مسبوق في ملعب الخصم وأداء فردي جماعي وصفته الصحافة الكتالونية بأنه من أفضل ما قدّمه ذلك الجيل في الديربي."
 ],
 "title_en": "18 December 2010: Barcelona's first five-goal haul at Espanyol's ground",
 "summary_en": "On 18 December 2010 Barcelona beat Espanyol 1-5 in La Liga matchday 16 at Cornella-El Prat, the first time they scored five at the Pericos' stadium, with goals from Pedro (two), David Villa (two) and Xavi, in a game where Espanyol had not yet dropped a home point that season.",
 "body_en": [
  "On this day in 2010 Barcelona achieved what they had never done before at Espanyol's ground: winning the derby with five goals on the scoreboard. The match, played on 18 December 2010 at Cornella-El Prat on La Liga matchday 16, finished 1-5, and its value was doubled because Espanyol had not lost a single point in front of their own fans that season and had conceded only two goals at home until then.",
  "Pedro opened the scoring in the 18th minute by finishing a Lionel Messi pass, and Xavi followed him eleven minutes later after a half-mistake by Dani Alves let him beat goalkeeper Carlos Kameni, before Pedro struck again after the break from a Kameni rebound to make it three. After Espanyol's only goal, David Villa completed the five with two of his own, the first from a Messi pass and the second late on from a Xavi pass.",
  "Mundo Deportivo's match report, written by Francesc Aguilar, said Pedro had 'achieved his definitive coronation as a total footballer. He was decisive with and without the ball, and his work and his two goals were priceless.'",
  "The win at Cornella was Barcelona's ninth consecutive away victory and consolidated the team at the top of La Liga that season, in one of the most productive December weeks for their attack.",
  "Six days before the derby, at Camp Nou, Pep Guardiola's side had scored another five, this time against Real Sociedad through Messi (two), Villa, Iniesta and Bojan, giving them ten goals for and one against in six days.",
  "That victory remains a reference point in the history of the fixture, combining an unprecedented scoreline at the opponent's ground with an individual and collective performance the Catalan press rated among the best that generation produced in the derby."
 ],
 "title_fr": "18 décembre 2010 : le premier quintuplé du Barça sur la pelouse de l'Espanyol",
 "summary_fr": "Le 18 décembre 2010, Barcelone a battu l'Espanyol 1-5 lors de la 16e journée de Liga à Cornellà-El Prat, la première fois que le club inscrivait cinq buts au stade des Pericos, grâce à Pedro (deux buts), David Villa (deux) et Xavi, dans un match où l'Espanyol n'avait encore perdu aucun point à domicile cette saison.",
 "body_fr": [
  "Ce jour-là en 2010, Barcelone a réalisé ce qu'il n'avait jamais fait sur la pelouse de l'Espanyol : remporter le derby avec cinq buts au tableau d'affichage. Le match, disputé le 18 décembre 2010 à Cornellà-El Prat lors de la 16e journée de Liga, s'est terminé 1-5, et sa valeur était double car l'Espanyol n'avait perdu aucun point devant son public cette saison-là et n'avait encaissé que deux buts à domicile jusque-là.",
  "Pedro a ouvert le score à la 18e minute en concluant une passe de Lionel Messi, et Xavi l'a imité onze minutes plus tard après une demi-erreur de Dani Alves qui lui a permis de battre le gardien Carlos Kameni, avant que Pedro ne frappe de nouveau après la pause sur un rebond de Kameni pour porter le score à trois. Après l'unique but de l'Espanyol, David Villa a complété le quintuplé de deux réalisations, la première sur une passe de Messi et la seconde en fin de match sur une passe de Xavi.",
  "La chronique de Mundo Deportivo, signée Francesc Aguilar, estimait que Pedro avait « atteint sa consécration définitive comme footballeur total. Il a été décisif avec et sans le ballon, et son travail comme ses deux buts n'avaient pas de prix ».",
  "Le succès à Cornellà était la neuvième victoire consécutive du Barça à l'extérieur et a consolidé l'équipe en tête de la Liga cette saison-là, au cours d'une des semaines de décembre les plus prolifiques de son attaque.",
  "Six jours avant le derby, au Camp Nou, l'équipe de Pep Guardiola avait déjà inscrit cinq buts, cette fois contre la Real Sociedad grâce à Messi (deux), Villa, Iniesta et Bojan, portant son total à dix buts pour un encaissé en six jours.",
  "Cette victoire reste une référence dans l'histoire de la confrontation, associant un score inédit chez l'adversaire à une performance individuelle et collective que la presse catalane classait parmi les meilleures produites par cette génération dans le derby."
 ],
 "title_arz": "18 ديسمبر 2010: أول خماسية لبرشلونة في ملعب إسبانيول",
 "summary_arz": "في 18 ديسمبر 2010 كسب برشلونة إسبانيول 5-1 في الجولة الـ16 من الليغا على ملعب كورنيا-إل برات، وده أول مرة يسجل خمسة أهداف في ملعب البيريكوس، بأهداف بيدرو (هدفين) ودفيد فيا (هدفين) وتشافي، في ماتش إسبانيول ما كانش خسر ولا نقطة على أرضه الموسم ده.",
 "body_arz": [
  "في اليوم ده سنة 2010 عمل برشلونة حاجة ما عملهاش قبل كده في ملعب إسبانيول: كسب الديربي بخمسة أهداف. الماتش، اللي اتلعب في 18 ديسمبر 2010 على ملعب كورنيا-إل برات في الجولة الـ16 من الليغا، خلص 5-1، وقيمته كانت مضاعفة لأن إسبانيول ما كانش خسر ولا نقطة قدام جمهوره الموسم ده وما كانش استقبل غير هدفين على ملعبه لحد ساعتها.",
  "بيدرو فتح التسجيل في الدقيقة 18 بلمسة خلّص بيها تمريرة ليونيل ميسي، وتشافي عمل زييه بعد حداشر دقيقة بعد غلطة نص نص من داني ألفيش خلتّه يعدّي الحارس كارلوس كاميني، وبعدها رجع بيدرو في الشوط التاني واستغل ارتداد كاميني وسجل التالت. وبعد هدف إسبانيول الوحيد كمّل دفيد فيا الخماسية بهدفين، الأول بتمريرة من ميسي والتاني في الدقايق الأخيرة بتمريرة من تشافي.",
  "وكتبت كرونيكو «موندو ديبورتيفو» للماتش ده، بتوقيع فرانسيسك أغيلار، إن بيدرو «عمل تتويجه النهائي كلاعب كرة شامل، وكان حاسم بالكورة ومن غيرها، وشغله وهدفيه ما كانلهمش تمن».",
  "والفوز في كورنيا كان تاسع كسب متتالي لبرشلونة برّه أرضه، وثبّت الفريق في صدارة الليغا الموسم ده، في واحد من أكتر أسابيع ديسمبر إنتاجًا لهجومه.",
  "وقبل الديربي بستة أيام، على ملعب كامب نو، كان فريق المدرب بيب غوارديولا سجل خماسية تانية، المرة دي في مرمى ريال سوسييداد بأهداف ميسي (هدفين) وفيا وإنييستا وبويان، عشان يبقى رصيد الفريق عشرة أهداف مقابل هدف واحد في ستة أيام بس.",
  "والكسب ده فضل مرجع في تاريخ ماتشات الفريقين، لأنه بيجمع بين رقم ما حصلش قبل كده في ملعب الخصم وأداء فردي وجماعي وصفته الصحافة الكتالونية بأنه من أحسن اللي قدّمه الجيل ده في الديربي."
 ],
 "title_ary": "18 دجنبر 2010: أول خماسية لبرشلونة فملعب إسبانيول",
 "summary_ary": "ف18 دجنبر 2010 ربح برشلونة إسبانيول 5-1 فالدورة 16 من الليغا فملعب كورنيا-إل برات، وهاد أول مرة كيسجل خمسة أهداف فملعب البيريكوس، بأهداف بيدرو (جوج) ودفيد فيا (جوج) وتشافي، فماتش كان فيها إسبانيول ما خسر حتى نقطة فأرضو داك الموسم.",
 "body_ary": [
  "فهاد النهار من 2010 دار برشلونة شي حاجة ما دارهاش قبل هادشي فملعب إسبانيول: ربح الديربي بخمسة أهداف. الماتش، اللي تلعب ف18 دجنبر 2010 فملعب كورنيا-إل برات فالدورة 16 من الليغا، سالا 5-1، وقيمتو كانت مضاعفة حيت إسبانيول ما كانش خسر حتى نقطة قدام جمهورو داك الموسم وما كانش استقبل غير جوج أهداف فملعبو حتى ديك الساعة.",
  "بيدرو فتح التسجيل فالدقيقة 18 بلمسة سالا بيها تمريرة ليونيل ميسي، وتشافي دار بحالو من بعد حداش دقيقة من بعد غلطة نص نص من داني ألفيش خلاتو يعدي الحارس كارلوس كاميني، ومن بعد رجع بيدرو فالشوط التاني واستغل ارتداد كاميني وسجل التالت. ومن بعد هدف إسبانيول الوحيد كمّل دفيد فيا الخماسية بجوج أهداف، الأول بتمريرة من ميسي والتاني فالدقايق الأخيرة بتمريرة من تشافي.",
  "وكتبت كرونيكو «موندو ديبورتيفو» لهاد الماتش، بتوقيع فرانسيسك أغيلار، بلي بيدرو «دار تتويجو النهائي كلاعب كورة شامل، وكان حاسم بالكورة وبلاها، وشغلو وجوج أهدافو ما كانش ليهم تمن».",
  "والفوز فكورنيا كان تاسع ربح متتالي لبرشلونة برا أرضو، وثبّت الفريق فصدارة الليغا داك الموسم، فواحد من أكتر أسابيع دجنبر إنتاجًا لهجومو.",
  "وقبل الديربي بستة أيام، فملعب كامب نو، كان فريق المدرب بيب غوارديولا سجل خماسية أخرى، هاد المرة فمرمى ريال سوسييداد بأهداف ميسي (جوج) وفيا وإنييستا وبويان، باش يبقى رصيد الفريق عشرة أهداف مقابل هدف واحد فستة أيام.",
  "والربح داكشي بقى مرجع فتاريخ ماتشات الفريقين، حيت كيجمع بين رقم ما وقعش قبل هادشي فملعب الخصم وأداء فردي وجماعي وصفاتو الصحافة الكتالونية بلي من أحسن اللي قدّم داك الجيل فالديربي."
 ],
 "title_arq": "18 ديسمبر 2010: أول خماسية لبرشلونة في ملعب إسبانيول",
 "summary_arq": "في 18 ديسمبر 2010 ربح برشلونة إسبانيول 5-1 في الجولة 16 من الليغا في ملعب كورنيا-إل برات، وهي أول مرة يسجل خمسة أهداف في ملعب البيريكوس، بأهداف بيدرو (زوج) ودفيد فيا (زوج) وتشافي، في ماتش كان فيها إسبانيول ما خسر حتى نقطة في أرضو ذاك الموسم.",
 "body_arq": [
  "في هذا النهار من 2010 دار برشلونة شي حاجة ما دارهاش قبل هذاك في ملعب إسبانيول: ربح الديربي بخمسة أهداف. الماتش، اللي تلعب في 18 ديسمبر 2010 في ملعب كورنيا-إل برات في الجولة 16 من الليغا، سالا 5-1، وقيمتو كانت مضاعفة حيت إسبانيول ما كانش خسر حتى نقطة قدام جمهورو ذاك الموسم وما كانش استقبل غير زوج أهداف في ملعبو حتى ذيك الساعة.",
  "بيدرو فتح التسجيل في الدقيقة 18 بلمسة سالا بيها تمريرة ليونيل ميسي، وتشافي دار بحالو من بعد حداش دقيقة من بعد غلطة نص نص من داني ألفيش خلاتو يعدي الحارس كارلوس كاميني، ومن بعد رجع بيدرو في الشوط الثاني واستغل ارتداد كاميني وسجل الثالث. ومن بعد هدف إسبانيول الوحيد كمّل دفيد فيا الخماسية بزوج أهداف، الأول بتمريرة من ميسي والثاني في الدقايق الأخيرة بتمريرة من تشافي.",
  "وكتبت كرونيكو «موندو ديبورتيفو» لهذا الماتش، بتوقيع فرانسيسك أغيلار، بلي بيدرو «دار تتويجو النهائي كلاعب كورة شامل، وكان حاسم بالكورة وبلاها، وشغلو وزوج أهدافو ما كانش ليهم تمن».",
  "والفوز في كورنيا كان تاسع ربح متتالي لبرشلونة برا أرضو، وثبّت الفريق في صدارة الليغا ذاك الموسم، في واحد من أكثر أسابيع ديسمبر إنتاجًا لهجومو.",
  "وقبل الديربي بستة أيام، في ملعب كامب نو، كان فريق المدرب بيب غوارديولا سجل خماسية أخرى، هذي المرة في مرمى ريال سوسييداد بأهداف ميسي (زوج) وفيا وإنييستا وبويان، باش يبقى رصيد الفريق عشرة أهداف مقابل هدف واحد في ستة أيام.",
  "والربح ذاك بقى مرجع في تاريخ ماتشات الفريقين، حيت يجمع بين رقم ما وقعش قبل هذاك في ملعب الخصم وأداء فردي وجماعي وصفاتو الصحافة الكتالونية بلي من أحسن اللي قدّم ذاك الجيل في الديربي."
 ],
}

d['news'].insert(0, art)
d['photos']['cn422'] = {
 "src": "photos/cn422.jpg",
 "alt": "ملعب إسبانيول (ستيج فرونت) من الداخل",
 "pos": "50% 45%",
 "who": "ملعب إسبانيول في برشلونة، صورة توضيحية للملعب الذي احتضن الديربي",
 "who_en": "Espanyol's stadium in Barcelona, an illustrative photo of the ground that hosted the derby",
 "who_fr": "Le stade de l'Espanyol à Barcelone, photo d'illustration de l'enceinte qui a accueilli le derby",
 "author": "RCD Espanyol de Barcelona",
 "author_en": "RCD Espanyol de Barcelona",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Stage_Front_Stadium.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
