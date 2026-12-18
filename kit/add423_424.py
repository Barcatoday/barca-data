import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

a423 = {
 "id": "423",
 "category": "الإصابات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": now,
 "photo": "cn423",
 "source": "«إي إس بي إن»",
 "title": "فليك: نأمل عودة لامين يامال أمام إسبانيول مطلع يناير",
 "summary": "قال هانسي فليك مدرب برشلونة إن النادي يأمل أن يكون لامين يامال جاهزًا للعودة في ديربي إسبانيول في 2 يناير بعد إصابة في عضلة الفخذ الخلفية أبعدته عن آخر أربع مباريات، وإن اللاعب سيخضع لعمل بدني في أيام الراحة، بينما يغيب عن مواجهة ريال سوسييداد يوم السبت ويشارك بيدرو وتشافي إسبارت.",
 "body": [
  "قال هانسي فليك، مدرب برشلونة، إن النادي يأمل أن يعود لامين يامال للمشاركة في ديربي إسبانيول مطلع يناير، بعد الإصابة التي تعرض لها في عضلة الفخذ الخلفية في الفوز على أتلتيكو مدريد في بداية ديسمبر وأبعدته عن آخر أربع مباريات.",
  "وأوضح فليك، في مؤتمر صحافي الجمعة نقلته «إي إس بي إن»، أن يامال (19 عامًا) سيغيب أيضًا عن مباراة ريال سوسييداد على ملعب سبوتيفاي كامب نو يوم السبت، لكنه يُتوقع أن يكون جاهزًا لمواجهة إسبانيول في 2 يناير، وقال ردًا على سؤال عن جاهزيته بعد العطلة الشتوية: «نأمل ذلك».",
  "وأضاف أن أيام الراحة التي منحها للاعبين لن تكون راحة كاملة للجناح الشاب: «سيعمل بجد في الأيام التي لا يوجد فيها تدريب لأنه لاعب مصاب، لذلك عليه أن يعمل بجد. سننظم كل شيء وسيعمل بجد».",
  "وكان يامال في مستوى لافت قبل الإصابة، إذ سجل 15 هدفًا وقدم 16 تمريرة حاسمة في 19 مباراة، بينما يغيب عن مواجهة السبت أيضًا فرينكي دي يونغ وأندرياس كريستنسن وروني باردغجي، ويعود بيدرو وتشافي إسبارت بعد فترة غياب.",
  "وقال فليك عن العائدين: «بيدرو جاهز، يمكنه اللعب بعض الدقائق بالطبع، مثل تشافي. لقد عادا، وما رأيته في التدريب كان رائعًا، أن يكونا في هذا المستوى مجددًا أمر جيد جدًا».",
  "ويسعى برشلونة إلى تمديد سلسلة انتصاره إلى 12 مباراة متتالية في كل المسابقات، وهي أطول سلسلة له تحت قيادة فليك، بعد أن فاز في 22 من 24 مباراة هذا الموسم ولم يخسر سوى أمام باريس سان جيرمان وريال مدريد في أكتوبر، مع تقدم بثماني نقاط في صدارة الليغا.",
  "وقال المدرب الألماني عن أهداف الموسم: «كل شيء ممكن هذا الموسم، ونعرف أيضًا أنه قد يتغير بسرعة كبيرة. علينا أن نكون دائمًا مركزين وأن نُظهر عقليتنا. حتى الآن هو موسم لا يُصدق بالنسبة لنا، وهدفنا هو الفوز بالألقاب، وكل الألقاب إن كان ذلك ممكنًا»."
 ],
 "title_en": "Flick: we hope Lamine Yamal returns against Espanyol in early January",
 "summary_en": "Hansi Flick said Barcelona hope Lamine Yamal will be fit to return for the Espanyol derby on 2 January after a hamstring injury that has kept him out of the last four games, adding that the winger will work hard during the days off, while he misses Saturday's game against Real Sociedad and Pedri and Xavi Espart are back.",
 "body_en": [
  "Hansi Flick said Barcelona hope Lamine Yamal will return for the Espanyol derby in early January after the hamstring injury he suffered in the win over Atletico Madrid at the start of December, which has kept him out of the team's last four matches.",
  "Speaking at a news conference on Friday, reported by ESPN, Flick said Yamal, 19, will also miss Saturday's La Liga game against Real Sociedad at Spotify Camp Nou but should be available for the trip to Espanyol on 2 January, answering 'we hope so' when asked whether the winger would be fit once Spanish football resumes after the winter break.",
  "He added that the days off he has given his squad will not be a full break for the young winger: 'He will work hard when we have the days off because he's an injured player, so he has to work hard. We will organise everything and he has to work hard.'",
  "Yamal had been in impressive form before the injury, scoring 15 goals and providing 16 assists in 19 appearances. Frenkie de Jong, Andreas Christensen and Roony Bardghji also miss Saturday's match, while Pedri and Xavi Espart return from injury layoffs.",
  "Flick said of the returning pair: 'Pedri is available. Some minutes of course he can play, like Xavi. They are back. What I see in the training was great, to have them back on this level is really good.'",
  "Barcelona are looking to extend their winning run to 12 games in all competitions, which would be their longest streak under Flick, having won 22 of 24 matches this season and lost only to Paris Saint-Germain and Real Madrid in October, with an eight-point lead at the top of La Liga.",
  "The German coach said of the season's targets: 'Everything is possible this season. We also know it could change very fast. We have to be always focused and show our mentality. Until now, it's an unbelievable season for us. Our objective is to win titles. If it's possible, every title.'"
 ],
 "title_fr": "Flick : on espère le retour de Lamine Yamal contre l'Espanyol début janvier",
 "summary_fr": "Hansi Flick a déclaré que Barcelone espère que Lamine Yamal sera disponible pour le derby contre l'Espanyol le 2 janvier après une blessure à l'ischio-jambier qui l'a écarté des quatre derniers matches, ajoutant que l'ailier travaillera pendant les jours de repos, alors qu'il manquera le match de samedi contre la Real Sociedad et que Pedri et Xavi Espart reviennent.",
 "body_fr": [
  "Hansi Flick a déclaré que Barcelone espère le retour de Lamine Yamal pour le derby contre l'Espanyol début janvier, après la blessure à l'ischio-jambier subie lors de la victoire contre l'Atlético Madrid au début de décembre, qui l'a écarté des quatre derniers matches de l'équipe.",
  "S'exprimant en conférence de presse vendredi, selon ESPN, Flick a indiqué que Yamal, 19 ans, manquera aussi le match de Liga de samedi contre la Real Sociedad au Spotify Camp Nou mais devrait être disponible pour le déplacement à l'Espanyol le 2 janvier, répondant « on espère » à la question de savoir s'il serait prêt à la reprise après la trêve hivernale.",
  "Il a ajouté que les jours de repos accordés à son groupe ne seraient pas une vraie pause pour le jeune ailier : « Il va travailler dur pendant les jours de repos parce qu'il est blessé, donc il doit travailler dur. Nous allons tout organiser et il doit travailler dur. »",
  "Yamal était en grande forme avant sa blessure, avec 15 buts et 16 passes décisives en 19 apparitions. Frenkie de Jong, Andreas Christensen et Roony Bardghji manqueront aussi le match de samedi, tandis que Pedri et Xavi Espart reviennent de blessure.",
  "Flick a dit des deux revenants : « Pedri est disponible. Il peut jouer quelques minutes bien sûr, comme Xavi. Ils sont de retour. Ce que je vois à l'entraînement est excellent, les retrouver à ce niveau est vraiment bien. »",
  "Barcelone cherche à porter sa série de victoires à 12 matches toutes compétitions confondues, ce qui serait sa plus longue sous Flick, après avoir gagné 22 de ses 24 matches cette saison et perdu seulement contre le Paris Saint-Germain et le Real Madrid en octobre, avec huit points d'avance en tête de la Liga.",
  "L'entraîneur allemand a déclaré à propos des objectifs : « Tout est possible cette saison. Nous savons aussi que cela peut changer très vite. Nous devons être toujours concentrés et montrer notre mentalité. Jusqu'ici, c'est une saison incroyable pour nous. Notre objectif est de gagner des titres. Si possible, tous les titres. »"
 ],
 "title_arz": "فليك: بنأمل رجوع لامين يامال قدام إسبانيول أول يناير",
 "summary_arz": "هانسي فليك مدرب برشلونة قال إن النادي بيأمل إن لامين يامال يكون جاهز يرجع في ديربي إسبانيول يوم 2 يناير بعد إصابة في عضلة الفخذ الخلفي غيّبته عن آخر أربع ماتشات، وإن اللاعب هيعمل بدني في أيام الراحة، بينما بيغيب عن ماتش ريال سوسييداد السبت وبيرجع بيدرو وتشافي إسبارت.",
 "body_arz": [
  "هانسي فليك، مدرب برشلونة، قال إن النادي بيأمل إن لامين يامال يرجع يلعب في ديربي إسبانيول أول يناير، بعد الإصابة اللي جاله في عضلة الفخذ الخلفي في الكسبان على أتلتيكو مدريد في أول ديسمبر واللي غيّبته عن آخر أربع ماتشات.",
  "وفليك، في مؤتمر صحفي الجمعة نقلته «إي إس بي إن»، قال إن يامال (19 سنة) ه يغيب كمان عن ماتش ريال سوسييداد على ملعب سبوتيفاي كامب نو السبت، بس متوقع يكون جاهز لماتش إسبانيول يوم 2 يناير، وقال لما اتسأل عن جاهزيته بعد العطلة الشتا: «بنأمل كده».",
  "وزاد إن أيام الراحة اللي إداها للاعيبة مش هتكون راحة كاملة للجناح الشاب: «هيعمل بدني في الأيام اللي مفيش فيها تدريب لأنه لاعب مصاب، فعليه يعمل بدني. إحنا هنظّم كل حاجة وهو هيعمل بدني».",
  "ويامال كان في مستوى قوي قبل الإصابة، سجل 15 هدف وقدّم 16 تمريرة حاسمة في 19 ماتش، وفي نفس الوقت بيغيب عن ماتش السبت كمان فرينكي دي يونغ وأندرياس كريستنسن وروني باردغجي، وبيرجع بيدرو وتشافي إسبارت بعد غياب.",
  "وفليك قال عن الراجعين: «بيدرو جاهز، يقدر يلعب شوية دقايق طبعًا، زي تشافي. رجعوا، واللي شفته في التدريب كان جامد، إنهم يرجعوا بالمستوى ده حاجة كويسة جدًا».",
  "وبرشلونة بيدوّر يمدد سلسلة كسبه لـ12 ماتش ورا بعض في كل المسابقات، وده أطول سلسلة تحت قيادة فليك، بعد ما كسب 22 من 24 ماتش الموسم ده وما خسرش غير من باريس سان جيرمان وريال مدريد في أكتوبر، ومعاه تقدّم بتمن نقاط في صدارة الليغا.",
  "والمدرب الألماني قال عن أهداف الموسم: «كل حاجة ممكنة الموسم ده، وإحنا عارفين كمان إنها ممكن تتغير بسرعة كبيرة. لازم نكون دايمًا مركزين ونبيّن عقليتنا. لحد دلوقتي ده موسم ما يتصدقش بالنسبة لنا، وهدفنا نكسب البطولات، وكل البطولات لو ممكن»."
 ],
 "title_ary": "فليك: كنتمناو رجوع لامين يامال قدام إسبانيول فبداية يناير",
 "summary_ary": "هانسي فليك مدرب برشلونة قال بلي النادي كيتمنى يكون لامين يامال واجد باش يرجع فديربي إسبانيول نهار 2 يناير من بعد إصابة فالعضلة الخلفية ديال الفخذ غيّباتو على آخر أربع ماتشات، وزاد بلي اللاعب غادي يخدم بدني فأيام الراحة، بينما غايب على ماتش ريال سوسييداد نهار السبت وكيرجعو بيدرو وتشافي إسبارت.",
 "body_ary": [
  "هانسي فليك، مدرب برشلونة، قال بلي النادي كيتمنى رجوع لامين يامال للعب فديربي إسبانيول فبداية يناير، من بعد الإصابة اللي جاتو فالعضلة الخلفية ديال الفخذ فالفوز على أتلتيكو مدريد فبداية دجنبر واللي غيّباتو على آخر أربع ماتشات.",
  "وفليك، فندوة صحفية نهار الجمعة نقلاتها «إي إس بي إن»، قال بلي يامال (19 عام) غادي يغيب حتى هو على ماتش ريال سوسييداد فملعب سبوتيفاي كامب نو نهار السبت، ولكن متوقع يكون واجد لماتش إسبانيول نهار 2 يناير، وقال ملي تسقّى على جاهزيتو من بعد العطلة الشتوية: «كنتمناو هادشي».",
  "وزاد بلي أيام الراحة اللي عطاها للاعبين ماشي غادي تكون راحة كاملة للجناح الشاب: «غادي يخدم بزاف فأيام اللي ما كاينش فيها تدريب حيت هو لاعب مصاب، عليها خاصو يخدم بزاف. حنا غادي ننظمو كلشي وهو غادي يخدم بزاف».",
  "ويامال كان فمستوى مزيان قبل الإصابة، سجل 15 هدف وقدّم 16 تمريرة حاسمة ف19 ماتش، وفنفس الوقت غايب على ماتش السبت حتى فرينكي دي يونغ وأندرياس كريستنسن وروني باردغجي، وكيرجعو بيدرو وتشافي إسبارت من بعد الغياب.",
  "وفليك قال على الراجعين: «بيدرو واجد، يقدر يلعب شي دقايق بالطبع، بحال تشافي. رجعو، واللي شفت فالتدريب كان زوين، يرجعو بهاد المستوى حاجة مزيانة بزاف».",
  "وبرشلونة كيقلب يمدد سلسلة الربح ديالو ل12 ماتش متتالي فكل المسابقات، وهادشي غادي يكون أطول سلسلة تحت قيادة فليك، من بعد ما ربح 22 من 24 ماتش هاد الموسم وما خسرش غير من باريس سان جيرمان وريال مدريد فأكتوبر، ومعاه تقدم بتمن نقط فصدارة الليغا.",
  "والمدرب الألماني قال على أهداف الموسم: «كلشي ممكن هاد الموسم، وحنا عارفين حتى بلي ممكن يتبدل بزربة كبيرة. خاصنا نكونو دايمًا مركّزين ونبيّنو العقلية ديالنا. حتى دابا هاد الموسم ما يتصدقش عندنا، وهدفنا نربحو البطولات، وكل البطولات إلا كان ممكن»."
 ],
 "title_arq": "فليك: نتمناو رجوع لامين يامال قدام إسبانيول في بداية يناير",
 "summary_arq": "هانسي فليك مدرب برشلونة قال بلي النادي يتمنى يكون لامين يامال واجد باش يرجع في ديربي إسبانيول نهار 2 يناير من بعد إصابة في العضلة الخلفية تاع الفخذ غيّباتو على آخر أربع ماتشات، وزاد بلي اللاعب غادي يخدم بدني في أيام الراحة، بينما غايب على ماتش ريال سوسييداد نهار السبت وكيرجعو بيدرو وتشافي إسبارت.",
 "body_arq": [
  "هانسي فليك، مدرب برشلونة، قال بلي النادي يتمنى رجوع لامين يامال للعب في ديربي إسبانيول في بداية يناير، من بعد الإصابة اللي جاتو في العضلة الخلفية تاع الفخذ في الفوز على أتلتيكو مدريد في بداية ديسمبر واللي غيّباتو على آخر أربع ماتشات.",
  "وفليك، في ندوة صحفية نهار الجمعة نقلاتها «إي إس بي إن»، قال بلي يامال (19 عام) غادي يغيب حتى هو على ماتش ريال سوسييداد في ملعب سبوتيفاي كامب نو نهار السبت، ولكن متوقع يكون واجد لماتش إسبانيول نهار 2 يناير، وقال كي تسقّى على جاهزيتو من بعد العطلة الشتوية: «نتمناو هادشي».",
  "وزاد بلي أيام الراحة اللي عطاها للاعبين ماشي غادي تكون راحة كاملة للجناح الشاب: «غادي يخدم بزاف في الأيام اللي ما كاينش فيها تدريب حيت هو لاعب مصاب، عليها خاصو يخدم بزاف. حنا غادي ننظمو كلشي وهو غادي يخدم بزاف».",
  "ويامال كان في مستوى مزيان قبل الإصابة، سجل 15 هدف وقدّم 16 تمريرة حاسمة في 19 ماتش، وفي نفس الوقت غايب على ماتش السبت حتى فرينكي دي يونغ وأندرياس كريستنسن وروني باردغجي، وكيرجعو بيدرو وتشافي إسبارت من بعد الغياب.",
  "وفليك قال على الراجعين: «بيدرو واجد، يقدر يلعب شي دقايق بالطبع، بحال تشافي. رجعو، واللي شفت في التدريب كان زوين، يرجعو بهاد المستوى حاجة مزيانة بزاف».",
  "وبرشلونة كيقلب يمدد سلسلة الربح تاعو ل12 ماتش متتالي في كل المسابقات، وهادشي غادي يكون أطول سلسلة تحت قيادة فليك، من بعد ما ربح 22 من 24 ماتش هاد الموسم وما خسرش غير من باريس سان جيرمان وريال مدريد في أكتوبر، ومعاه تقدم بتمن نقط في صدارة الليغا.",
  "والمدرب الألماني قال على أهداف الموسم: «كلشي ممكن هاد الموسم، وحنا عارفين حتى بلي ممكن يتبدل بزربة كبيرة. خاصنا نكونو دايمًا مركّزين ونبيّنو العقلية تاعنا. حتى دابا هاد الموسم ما يتصدقش عندنا، وهدفنا نربحو البطولات، وكل البطولات إلا كان ممكن»."
 ],
}

a424 = {
 "id": "424",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": now,
 "photo": "cn424",
 "source": "«بارسا يونيفيرسال»",
 "title": "إيقاف كانسيلو مباراتين بعد البطاقة الحمراء أمام ريال سرقسطة",
 "summary": "أعلن القاضي الوحيد للمسابقات غير الاحترافية في الاتحاد الإسباني لكرة القدم إيقاف جواو كانسيلو مباراتين في كأس الملك، بعد إشارة باليدين إلى مستوى العينين محاكيًا نظارة أمام الحكم أليخاندرو كينتيرو في مباراة برشلونة وريال سرقسطة، وفق المادة 124 من قانون العقوبات.",
 "body": [
  "أعلن القاضي الوحيد للمسابقات غير الاحترافية في الاتحاد الإسباني لكرة القدم، الجمعة، إيقاف البرتغالي جواو كانسيلو مباراتين، بعد طرده في فوز برشلونة على ريال سرقسطة في كأس الملك، على ما ذكر موقع «بارسا يونيفيرسال».",
  "وذكر الموقع أن العقوبة ستُنفَّذ في المسابقة نفسها، بعد أن رأى القاضي أن إشارة الظهير البرتغالي (32 عامًا) تجاه الحكم أليخاندرو كينتيرو تُعدّ سلوكًا يفتقر إلى الاحترام، مشيرًا إلى أن العقوبة تستند إلى المادة 124 من قانون العقوبات، التي تعاقب على مخاطبة الحكام أو المسؤولين أو السلطات الرياضية بعبارات أو مواقف تنطوي على احتقار أو قلة تقدير بعقوبة تتراوح بين مباراتين وثلاث.",
  "وكان كانسيلو بدأ المباراة على ملعب إيبيركاخا في سرقسطة كلاعب في الجناح وقدم ثلاث تمريرات حاسمة في أمسية قوية، قبل أن يُطرد مباشرة في الدقيقة 66 بسبب اعتراضه على قرار للحكم.",
  "وجاء في تقرير الحكم الرسمي أن اللاعب رفع يديه إلى مستوى عينيه محاكيًا نظارة، في إشارة إلى اعتراضه على أحد قرارات الحكم، وهو ما اعتُبر إخلالًا بالاحترام الواجب تجاه الحكم.",
  "وتعني العقوبة أن كانسيلو سيغيب عن مباراتين في كأس الملك، وهو ما قد يشمل مواجهة دور الستة عشر التي أوقعت برشلونة أمام سبورتنغ خيخون، في وقت يعتمد فيه فليك على البرتغالي في أكثر من مركز هذا الموسم."
 ],
 "title_en": "Cancelo given two-match ban after red card against Real Zaragoza",
 "summary_en": "The RFEF's single judge for non-professional competitions confirmed a two-match ban for Joao Cancelo in the Copa del Rey after he raised both hands to eye level imitating glasses at referee Alejandro Quintero in Barcelona's win over Real Zaragoza, under Article 124 of the disciplinary code.",
 "body_en": [
  "The Spanish Football Federation's single judge for non-professional competitions on Friday handed Joao Cancelo a two-match suspension after his dismissal in Barcelona's Copa del Rey win over Real Zaragoza, Barca Universal reported.",
  "The report said the ban will be served in the same competition, after the judge ruled that the gesture made by the 32-year-old Portugal full-back towards referee Alejandro Quintero constituted an act of disrespect. The sanction rests on Article 124 of the RFEF disciplinary code, which punishes addressing referees, officials or sporting authorities with terms or attitudes of contempt or a lack of consideration with a suspension of two to three matches.",
  "Cancelo started the game at the Ibercaja Estadio in Zaragoza as a winger and registered three assists in a strong evening, before being shown a direct red card in the 66th minute for questioning a decision.",
  "The referee's official match report stated that the player made a gesture with both hands raised to the level of his eyes, mimicking glasses, to express his disagreement with one of the official's decisions, which was treated as a lack of respect towards the referee.",
  "The sanction means Cancelo will miss two Copa del Rey matches, which could include the round of 16 tie that paired Barcelona with Sporting Gijon, at a time when Flick has relied on the Portuguese in more than one position this season."
 ],
 "title_fr": "Cancelo suspendu deux matches après son carton rouge contre le Real Saragosse",
 "summary_fr": "Le juge unique des compétitions non professionnelles de la Fédération espagnole a confirmé une suspension de deux matches pour Joao Cancelo en Coupe du Roi, après qu'il a levé les deux mains au niveau des yeux en imitant des lunettes face à l'arbitre Alejandro Quintero lors de la victoire de Barcelone contre le Real Saragosse, en vertu de l'article 124 du code disciplinaire.",
 "body_fr": [
  "Le juge unique des compétitions non professionnelles de la Fédération espagnole de football a infligé vendredi deux matches de suspension à Joao Cancelo après son exclusion lors de la victoire de Barcelone contre le Real Saragosse en Coupe du Roi, selon le site Barca Universal.",
  "Le site précise que la sanction sera purgée dans la même compétition, le juge ayant estimé que le geste du latéral portugais de 32 ans envers l'arbitre Alejandro Quintero constituait un manque de respect. La décision s'appuie sur l'article 124 du code disciplinaire, qui punit le fait de s'adresser aux arbitres, officiels ou autorités sportives avec des termes ou des attitudes de mépris ou de manque de considération par deux à trois matches de suspension.",
  "Cancelo avait débuté la rencontre à l'Ibercaja Estadio de Saragosse comme ailier et avait délivré trois passes décisives lors d'une soirée aboutie, avant d'être expulsé directement à la 66e minute pour contestation d'une décision.",
  "Le rapport officiel de l'arbitre indique que le joueur a levé les deux mains au niveau des yeux en imitant des lunettes pour exprimer son désaccord avec une décision, ce qui a été considéré comme un manque de respect envers l'arbitre.",
  "La sanction signifie que Cancelo manquera deux matches de Coupe du Roi, ce qui pourrait inclure le huitième de finale qui oppose Barcelone au Sporting Gijon, alors que Flick a utilisé le Portugais à plusieurs postes cette saison."
 ],
 "title_arz": "إيقاف كانسيلو ماتشين بعد الكارت الأحمر قدام ريال سرقسطة",
 "summary_arz": "القاضي الوحيد للمسابقات غير الاحترافية في الاتحاد الإسباني لكرة القدم قرر إيقاف جواو كانسيلو ماتشين في كأس الملك، بعد إشارة بيديه على مستوى عينيه عامل فيها نفسه لابس نضارة قدام الحكم أليخاندرو كينتيرو في ماتش برشلونة وريال سرقسطة، على المادة 124 من قانون العقوبات.",
 "body_arz": [
  "القاضي الوحيد للمسابقات غير الاحترافية في الاتحاد الإسباني لكرة القدم قرر، الجمعة، إيقاف البرتغالي جواو كانسيلو ماتشين، بعد طرده في كسبان برشلونة على ريال سرقسطة في كأس الملك، على ما ذكر موقع «بارسا يونيفيرسال».",
  "والموقع ذكر إن العقوبة هتتنفّذ في نفس المسابقة، بعد ما شاف القاضي إن إشارة الظهير البرتغالي (32 سنة) ناحية الحكم أليخاندرو كينتيرو تعتبر سلوك مش محترم، مشيرًا إن العقوبة على المادة 124 من قانون العقوبات اللي بتحاسب على مخاطبة الحكام أو المسؤولين أو السلطات الرياضية بعبارات أو مواقف فيها احتقار أو قلة تقدير بإيقاف من ماتشين لتلاتة.",
  "وكانسيلو بدأ الماتش على ملعب إيبيركاخا في سرقسطة كلاعب جناح وقدّم تلات تمريرات حاسمة في ليلة قوية، قبل ما يتطرد مباشرة في الدقيقة 66 بسبب اعتراضه على قرار للحكم.",
  "وفي تقرير الحكم الرسمي إن اللاعب رفع إيديه على مستوى عينيه عامل فيها نفسه لابس نضارة، في إشارة لاعتراضه على واحد من قرارات الحكم، وده اتعتبر قلة احترام للحكم.",
  "والعقوبة معناها إن كانسيلو هيغيب عن ماتشين في كأس الملك، وده ممكن يشمل ماتش دور الـ16 اللي وقّع فيه برشلونة مع سبورتنغ خيخون، في وقت فليك بيعتمد على البرتغالي في أكتر من مركز الموسم ده."
 ],
 "title_ary": "إيقاف كانسيلو جوج ماتشات من بعد الكارطة الحمرا قدام ريال سرقسطة",
 "summary_ary": "القاضي الوحيد للمسابقات غير الاحترافية فالاتحاد الإسباني لكرة القدم قرر إيقاف جواو كانسيلو جوج ماتشات فكأس الملك، من بعد إشارة بيديه على مستوى عينيه بحال اللي كيلبس نضاضر قدام الحكم أليخاندرو كينتيرو فماتش برشلونة وريال سرقسطة، على المادة 124 من قانون العقوبات.",
 "body_ary": [
  "القاضي الوحيد للمسابقات غير الاحترافية فالاتحاد الإسباني لكرة القدم قرر، نهار الجمعة، إيقاف البرتغالي جواو كانسيلو جوج ماتشات، من بعد الطرد ديالو فربح برشلونة على ريال سرقسطة فكأس الملك، على ما ذكر موقع «بارسا يونيفيرسال».",
  "والموقع ذكر بلي العقوبة غادي تتنفّذ فنفس المسابقة، من بعد ما شاف القاضي بلي إشارة الظهير البرتغالي (32 عام) فجهة الحكم أليخاندرو كينتيرو كتعتبر سلوك بلا احترام، مشير بلي العقوبة على المادة 124 من قانون العقوبات اللي كتحاسب على مخاطبة الحكام ولا المسؤولين ولا السلطات الرياضية بعبارات ولا مواقف فيها احتقار ولا قلة تقدير بإيقاف من جوج لتلاتة ماتشات.",
  "وكانسيلو بدا الماتش فملعب إيبيركاخا فسرقسطة كلاعب جناح وقدّم تلات تمريرات حاسمة فليلة قوية، قبل ما يتطرد مباشرة فالدقيقة 66 بسبب اعتراضو على قرار للحكم.",
  "وفتقرير الحكم الرسمي بلي اللاعب رفع يديه على مستوى عينيه بحال اللي كيلبس نضاضر، فإشارة لاعتراضو على واحد من قرارات الحكم، وهادشي تعتبر قلة احترام للحكم.",
  "والعقوبة كتعني بلي كانسيلو غادي يغيب على جوج ماتشات فكأس الملك، وهادشي ممكن يشمل ماتش دور 16 اللي وقّع فيه برشلونة مع سبورتنغ خيخون، فوقت فليك كيعتمد على البرتغالي فأكثر من مركز هاد الموسم."
 ],
 "title_arq": "إيقاف كانسيلو زوج ماتشات من بعد الكارطة الحمرا قدام ريال سرقسطة",
 "summary_arq": "القاضي الوحيد للمسابقات غير الاحترافية في الاتحاد الإسباني لكرة القدم قرر إيقاف جواو كانسيلو زوج ماتشات في كأس الملك، من بعد إشارة بيديه على مستوى عينيه بحال اللي يلبس نضاضر قدام الحكم أليخاندرو كينتيرو في ماتش برشلونة وريال سرقسطة، على المادة 124 من قانون العقوبات.",
 "body_arq": [
  "القاضي الوحيد للمسابقات غير الاحترافية في الاتحاد الإسباني لكرة القدم قرر، نهار الجمعة، إيقاف البرتغالي جواو كانسيلو زوج ماتشات، من بعد الطرد تاعو في ربح برشلونة على ريال سرقسطة في كأس الملك، على ما ذكر موقع «بارسا يونيفيرسال».",
  "والموقع ذكر بلي العقوبة غادي تتنفّذ في نفس المسابقة، من بعد ما شاف القاضي بلي إشارة الظهير البرتغالي (32 عام) في جهة الحكم أليخاندرو كينتيرو كتعتبر سلوك بلا احترام، مشير بلي العقوبة على المادة 124 من قانون العقوبات اللي كتحاسب على مخاطبة الحكام ولا المسؤولين ولا السلطات الرياضية بعبارات ولا مواقف فيها احتقار ولا قلة تقدير بإيقاف من زوج لتلاتة ماتشات.",
  "وكانسيلو بدا الماتش في ملعب إيبيركاخا في سرقسطة كلاعب جناح وقدّم تلات تمريرات حاسمة في ليلة قوية، قبل ما يتطرد مباشرة في الدقيقة 66 بسبب اعتراضو على قرار للحكم.",
  "وفي تقرير الحكم الرسمي بلي اللاعب رفع يديه على مستوى عينيه بحال اللي يلبس نضاضر، في إشارة لاعتراضو على واحد من قرارات الحكم، وهادشي تعتبر قلة احترام للحكم.",
  "والعقوبة كتعني بلي كانسيلو غادي يغيب على زوج ماتشات في كأس الملك، وهادشي ممكن يشمل ماتش دور 16 اللي وقّع فيه برشلونة مع سبورتنغ خيخون، في وقت فليك كيعتمد على البرتغالي في أكثر من مركز هاد الموسم."
 ],
}

d['news'].insert(0, a424)
d['news'].insert(0, a423)

d['photos']['cn423'] = {
 "src": "photos/cn423.jpg",
 "alt": "لامين يامال مع إسبانيا في مونديال 2026",
 "pos": "50% 30%",
 "who": "لامين يامال مع إسبانيا أمام فرنسا في مونديال 2026",
 "who_en": "Lamine Yamal with Spain against France at the 2026 World Cup",
 "who_fr": "Lamine Yamal avec l'Espagne contre la France au Mondial 2026",
 "author": "Bryan Berlin",
 "author_en": "Bryan Berlin",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Lamine_Yamal_France_v_Spain_7.24.26-092.jpg",
}
d['photos']['cn424'] = {
 "src": "photos/cn424.jpg",
 "alt": "جواو كانسيلو مع البرتغال أمام كرواتيا في مونديال 2026",
 "pos": "50% 35%",
 "who": "جواو كانسيلو (رقم 20) مع البرتغال أمام كرواتيا في مونديال 2026",
 "who_en": "Joao Cancelo (20) with Portugal against Croatia at the 2026 World Cup",
 "who_fr": "Joao Cancelo (20) avec le Portugal contre la Croatie au Mondial 2026",
 "author": "Bryan Berlin",
 "author_en": "Bryan Berlin",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Joao_Cancelo_Mateo_Kovacic_Croatia_v_Portugal_2_July_2026-180.jpg",
}

d['updatedAt'] = now
json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'ids', d['news'][0]['id'], d['news'][1]['id'])
