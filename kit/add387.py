import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "387",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-17T23:30:00Z",
 "photo": "cn387",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: كيف يحلّ فليك مشاكله بالتنويع... 13 لاعبًا من 22 في أكثر من مركز",
 "summary": "ذكرت «موندو ديبورتيفو» أن هانزي فليك اعتمد على تعدد المراكز بعدما فشل النادي في التعاقد مع مهاجم صريح، فوضع رافينيا في قلب الهجوم، وأن 13 لاعبًا من 22 لاعبًا ميدانيًا خاضوا أكثر من مركز هذا الموسم، ستة منهم في ثلاثة مراكز واثنان في أربعة، مع إريك غارسيا وكانسيلو وتشافي إسبارت ودو يونغ في المقدمة.",
 "body": [
  "كان أحد أهداف الإدارة الرياضية في برشلونة في الصيف الماضي التعاقد مع مهاجم صريح بعد نهاية دورة روبرت ليفاندوفسكي ورحيل فيران توريس، وبعد أن لم يصل أحد اختار هانزي فليك فكرة كانت تراوده: الاعتماد على رافينيا في قلب الهجوم، بحسب ما ذكرته «موندو ديبورتيفو».",
  "وأوضحت الصحيفة أن البرازيلي، الذي تصفه بأنه المهاجم الصريح الأكثر جاهزية في العالم الآن، لعب أيضًا في الجناح الأيسر والأيمن وفي مركز صانع الألعاب، وأنه المثال الأبرز على طريقة بناء فليك للتشكيلة: من بين 22 لاعبًا ميدانيًا، خاض 13 لاعبًا أكثر من مركز، وستة في ثلاثة مراكز، واثنان في أربعة.",
  "وفي الدفاع، جرّب ستة من ثمانية مدافعين مراكز مختلفة، وكان إريك غارسيا وكانسيلو وتشافي إسبارت الأكثر تنقلًا. بدأ إريك الموسم ظهيرًا أيمن أساسيًا ولعب أيضًا قلب دفاع ومحورًا، وعودته إلى قلب الدفاع دفعت جيرارد مارتين إلى الطريق المعاكس من القلب إلى الظهير. أما كانسيلو فبدأ ظهيرًا أيسر ولعب على اليمين ثم جناحًا في الجهة اليسرى، وقدّم ثلاث تمريرات حاسمة في سرقسطة.",
  "وأضافت الصحيفة أن بالدي لعب ظهيرًا وجناحًا، وأن كوندي لعب ظهيرًا أيمن وقلب دفاع، وأن تشافي إسبارت تثبّت في الجهة اليسرى ولعب على اليمين في أدائه الكبير في باريس، ثم في وسط الملعب وهو مركزه الأصلي أمام أتلتيك، وأنه يتدرّب الآن مع المجموعة وقد يؤثر عودته في تركيبة الفريق. ولم يبقَ في مركزه سوى كريستنسن وكوبارسي، مع تبديل في شكل اللعب.",
  "وفي الوسط، حافظ رودري وبيدري وبرنال على مراكزهم، وكذلك فرمين في الأمام، بينما كان دو يونغ الأكثر تحريكًا: لعب في الوسط وظهيرًا في الميتروبوليتانو وقلب دفاع وصانع ألعاب في الكلاسيكو. ولعب أولمو صانع ألعاب وأعمق قليلًا ومهاجمًا وهميًا، وتقدّم غافي في بعض الأحيان.",
  "وفي الهجوم، بدأ أنتوني غوردون أساسيًا في الجناح الأيسر ولعب في الجهة المقابلة وفي مركز المهاجم، وكذلك أدييمي ورافينيا الذي لعب أيضًا صانع ألعاب، بينما لعب لامين يامال وغابرييل جيسوس في مركزيهما الطبيعيين لكن فليك يراهما في مواقع أخرى، وقد لعب يامال الموسم الماضي خلف المهاجم، وألمح المدرب إلى إمكان استخدام جيسوس في مركز صانع الألعاب."
 ],
 "title_en": "Barcelona: how Flick solves his problems by shuffling - 13 of 22 players in more than one position",
 "summary_en": "Mundo Deportivo reported that Hansi Flick turned to versatility after the club failed to sign an out-and-out striker, putting Raphinha through the middle, and that 13 of his 22 outfield players have played more than one position this season, six of them in three positions and two in four, with Eric García, Cancelo, Xavi Espart and De Jong the most moved.",
 "body_en": [
  "One of Barcelona's sporting department's aims last summer was to sign an out-and-out striker after Robert Lewandowski's cycle ended and Ferran Torres left, and with nobody arriving Hansi Flick chose an idea he had been mulling: using Raphinha through the middle, according to Mundo Deportivo.",
  "The newspaper said the Brazilian, whom it calls the most in-form number nine on the planet right now, has also played on the left wing, the right wing and as an attacking midfielder, and that he is the clearest example of how Flick builds his side: of 22 outfield players, 13 have played more than one position, six in three positions and two in four.",
  "In defence, six of eight defenders have tried different roles, with Eric García, Cancelo and Xavi Espart the most mobile. Eric began the season as the first-choice right-back and has also played centre-back and holding midfield, and his return to centre-back pushed Gerard Martín the other way, from the middle to full-back. Cancelo started at left-back, played on the right and more recently as a left winger, and provided three assists in Zaragoza.",
  "Balde has played full-back and winger, Koundé right-back and centre-back, and Xavi Espart settled at left-back, played on the right in his big performance in Paris and then in midfield, his original position, against Athletic, the newspaper added. He is now training with the group and his return could change the puzzle. Only Christensen and Cubarsí have stayed in their positions, while swapping sides.",
  "In midfield, Rodri, Pedri and Bernal have kept their positions, as has Fermín further forward, while De Jong has been moved most: he has played in midfield, at full-back at the Metropolitano, at centre-back and as an attacking midfielder in the Clásico. Olmo has played as an attacking midfielder, slightly deeper and as a false nine, and Gavi has occasionally pushed forward.",
  "In attack, Anthony Gordon started on the left wing and has played on the opposite flank and through the middle, as have Adeyemi and Raphinha, who has also played as an attacking midfielder, while Lamine Yamal and Gabriel Jesus have played in their natural positions but are also seen elsewhere: Lamine played behind the striker last season and Flick hinted at using Jesus as an attacking midfielder."
 ],
 "title_fr": "Barcelone : comment Flick résout ses problèmes en déplaçant ses joueurs — 13 joueurs sur 22 à plus d'un poste",
 "summary_fr": "Mundo Deportivo rapporte que Hansi Flick a misé sur la polyvalence après l'échec du recrutement d'un avant-centre, en plaçant Raphinha dans l'axe, et que 13 de ses 22 joueurs de champ ont évolué à plus d'un poste cette saison, six à trois postes et deux à quatre, Eric García, Cancelo, Xavi Espart et De Jong étant les plus déplacés.",
 "body_fr": [
  "L'un des objectifs de la direction sportive du Barça l'été dernier était de recruter un avant-centre après la fin du cycle de Robert Lewandowski et le départ de Ferran Torres ; personne n'étant arrivé, Hansi Flick a choisi une idée qui le trottait dans la tête : utiliser Raphinha dans l'axe, selon Mundo Deportivo.",
  "Le journal précise que le Brésilien, qu'il présente comme le numéro neuf le plus en forme de la planète, a aussi joué à gauche, à droite et en meneur de jeu, et qu'il est l'exemple le plus net de la façon dont Flick construit son équipe : sur 22 joueurs de champ, 13 ont évolué à plus d'un poste, six à trois postes et deux à quatre.",
  "En défense, six des huit défenseurs ont essayé différents rôles, Eric García, Cancelo et Xavi Espart étant les plus mobiles. Eric a commencé la saison comme latéral droit titulaire et a aussi joué dans l'axe et en sentinelle ; son retour dans l'axe a poussé Gerard Martín dans l'autre sens, du centre vers le couloir. Cancelo a débuté à gauche, joué à droite puis en ailier gauche, avec trois passes décisives à Saragosse.",
  "Balde a joué latéral et ailier, Koundé latéral droit et dans l'axe, et Xavi Espart s'est installé à gauche, a joué à droite lors de sa grande performance à Paris puis au milieu, son poste d'origine, contre l'Athletic, ajoute le journal. Il s'entraîne désormais avec le groupe et son retour pourrait changer le puzzle. Seuls Christensen et Cubarsí sont restés à leur poste, en échangeant les profils.",
  "Au milieu, Rodri, Pedri et Bernal ont gardé leur poste, comme Fermín plus haut, tandis que De Jong a été le plus déplacé : milieu, latéral au Metropolitano, défenseur central et meneur lors du Clásico. Olmo a joué meneur, un peu plus bas et en faux neuf, et Gavi est parfois monté d'un cran.",
  "En attaque, Anthony Gordon a débuté à gauche et a joué à droite et dans l'axe, comme Adeyemi et Raphinha, ce dernier ayant même joué meneur, tandis que Lamine Yamal et Gabriel Jesus ont évolué à leur poste naturel mais sont aussi vus ailleurs : Lamine a joué derrière l'attaquant la saison passée et Flick a laissé entendre qu'il pourrait utiliser Jesus en meneur."
 ],
 "title_arz": "برشلونة: إزاي فليك بيحل مشاكله بتغيير المراكز... 13 لاعب من 22 في أكتر من مركز",
 "summary_arz": "«موندو ديبورتيفو» قالت إن هانزي فليك اعتمد على تعدد المراكز بعد ما النادي ما جابلوش مهاجم صريح، فحط رافينيا في قلب الهجوم، وإن 13 لاعب من 22 لاعب ميداني لعبوا أكتر من مركز الموسم ده، ستة منهم في تلات مراكز واتنين في أربعة، وإريك غارسيا وكانسيلو وتشافي إسبارت ودو يونغ أكتر الناس اللي اتحركوا.",
 "body_arz": [
  "من أهداف الإدارة الرياضية في برشلونة الصيف اللي فات كان إنها تجيب مهاجم صريح بعد نهاية دورة روبرت ليفاندوفسكي ومشية فيران توريس، وبعد ما محدش جه هانزي فليك اختار فكرة كان بيفكر فيها: إن رافينيا يلعب في قلب الهجوم، حسب ما قالت «موندو ديبورتيفو».",
  "والصحيفة قالت إن البرازيلي، اللي بتوصفه بأنه المهاجم الصريح الأكتر جاهزية في العالم دلوقتي، لعب كمان في الشمال واليمين وفي مركز صانع الألعاب، وإنه أوضح مثال على طريقة فليك في بناء التشكيلة: من 22 لاعب ميداني، 13 لعبوا أكتر من مركز، وستة في تلات مراكز، واتنين في أربعة.",
  "وفي الدفاع، ستة من تمانية مدافعين جربوا مراكز مختلفة، وإريك غارسيا وكانسيلو وتشافي إسبارت كانوا الأكتر حركة. إريك بدأ الموسم ظهير يمين أساسي ولعب كمان قلب دفاع ومحور، ورجوعه لقلب الدفاع دفع جيرارد مارتين في الاتجاه العكسي من القلب للظهير. وكانسيلو بدأ ظهير شمال ولعب على اليمين وبعدين جناح على الشمال، وعمل تلات تمريرات حاسمة في سرقسطة.",
  "وبالدي لعب ظهير وجناح، وكوندي لعب ظهير يمين وقلب دفاع، وتشافي إسبارت ثبت في الشمال ولعب على اليمين في أدائه الكبير في باريس، وبعدين في وسط الملعب وهو مركزه الأصلي قدام أتلتيك، وإنه دلوقتي بيتمرن مع المجموعة ورجوعه ممكن يغير تركيبة الفريق، حسب الصحيفة. ومحدش فضل في مركزه غير كريستنسن وكوبارسي، مع تبديل في شكل اللعب.",
  "وفي الوسط، رودري وبيدري وبرنال فضلوا في مراكزهم، وكمان فرمين في الأمام، لكن دو يونغ كان الأكتر تحريكًا: لعب في الوسط وظهير في الميتروبوليتانو وقلب دفاع وصانع ألعاب في الكلاسيكو. وأولمو لعب صانع ألعاب وأعمق شوية ومهاجم وهمي، وغافي طلع قدام في بعض الأوقات.",
  "وفي الهجوم، أنتوني غوردون بدأ أساسي في الشمال ولعب في الجهة التانية وفي مركز المهاجم، وكمان أدييمي ورافينيا اللي لعب كمان صانع ألعاب، ولامين يامال وغابرييل جيسوس لعبوا في مراكزهم الطبيعية بس فليك شايفهم في مواقع تانية، ولامين لعب الموسم اللي فات ورا المهاجم، والمدرب لمّح إنه ممكن يستخدم جيسوس صانع ألعاب."
 ],
 "title_ary": "برشلونة: كيفاش فليك كيحل المشاكل ديالو بالتنويع... 13 لاعب من 22 فأكثر من مركز",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي هانزي فليك عوّل على تعدد المراكز من بعد ما النادي ما جابش مهاجم صريح، فحط رافينيا فقلب الهجوم، وبلي 13 لاعب من 22 لاعب ميداني لعبو أكثر من مركز هاد الموسم، ستة منهم فثلاثة مراكز وجوج فأربعة، وإريك غارسيا وكانسيلو وتشافي إسبارت ودو يونغ هوما اللي تحركو أكثر.",
 "body_ary": [
  "من أهداف الإدارة الرياضية فبرشلونة الصيف اللي فات كانت تجيب مهاجم صريح من بعد نهاية دورة روبرت ليفاندوفسكي ومشية فيران توريس، ومن بعد ما جا حتى واحد، هانزي فليك اختار فكرة كانت كتدور فريتو: رافينيا فقلب الهجوم، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال قالت بلي البرازيلي، اللي كتوصفو بلي هو المهاجم الصريح الأكثر جاهزية فالعالم دابا، لعب حتى فاليسار واليمين وفمركز صانع الألعاب، وبلي هو أوضح مثال على طريقة فليك فبناء التشكيلة: من 22 لاعب ميداني، 13 لعبو أكثر من مركز، وستة فثلاثة مراكز، وجوج فأربعة.",
  "وفالدفاع، ستة من تمانية مدافعين جربو مراكز مختلفة، وإريك غارسيا وكانسيلو وتشافي إسبارت هوما اللي تحركو أكثر. إريك بدا الموسم ظهير يمين أساسي ولعب حتى قلب دفاع ومحور، ورجوعو لقلب الدفاع دفع جيرارد مارتين فالطريق العكسي من القلب للظهير. وكانسيلو بدا ظهير يسار ولعب على اليمين ومن بعد جناح فاليسار، وعطى ثلاثة تمريرات حاسمة فسرقسطة.",
  "وبالدي لعب ظهير وجناح، وكوندي لعب ظهير يمين وقلب دفاع، وتشافي إسبارت تثبت فاليسار ولعب على اليمين فأداءو الكبير فباريس، ومن بعد فوسط الملعب وهو مركزو الأصلي قدام أتلتيك، وبلي دابا كيتمرن مع المجموعة ورجوعو ممكن يبدل التركيبة، حسب الجورنال. وما بقى فمركزو غير كريستنسن وكوبارسي، مع تبديل فشكل اللعب.",
  "وفالوسط، رودري وبيدري وبرنال بقاو فمراكزهم، وكذلك فرمين قدام، ولكن دو يونغ هو اللي تحرك أكثر: لعب فالوسط وظهير فالميتروبوليتانو وقلب دفاع وصانع ألعاب فالكلاسيكو. وأولمو لعب صانع ألعاب وأعمق شوية ومهاجم وهمي، وغافي طلع قدام فبعض المرات.",
  "وفالهجوم، أنتوني غوردون بدا أساسي فاليسار ولعب فالجهة الأخرى وفمركز المهاجم، وكذلك أدييمي ورافينيا اللي لعب حتى صانع ألعاب، ولامين يامال وغابرييل جيسوس لعبو فمراكزهم الطبيعية ولكن فليك كيشوفهم فمواقع أخرى، ولامين لعب الموسم اللي فات ورا المهاجم، والمدرب لمّح بلي ممكن يستعمل جيسوس صانع ألعاب."
 ],
 "title_arq": "برشلونة: كيفاش فليك يحل المشاكل تاعو بالتنويع... 13 لاعب من 22 في أكثر من مركز",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي هانزي فليك عوّل على تعدد المراكز من بعد ما النادي ما جابش مهاجم صريح، فحط رافينيا في قلب الهجوم، وبلي 13 لاعب من 22 لاعب ميداني لعبو أكثر من مركز هاد الموسم، ستة منهم في ثلاثة مراكز وزوج في أربعة، وإريك غارسيا وكانسيلو وتشافي إسبارت ودو يونغ هوما اللي تحركو أكثر.",
 "body_arq": [
  "من أهداف الإدارة الرياضية في برشلونة الصيف اللي فات كانت تجيب مهاجم صريح من بعد نهاية دورة روبرت ليفاندوفسكي ومشية فيران توريس، ومن بعد ما جا حتى واحد، هانزي فليك اختار فكرة كانت تدور في راسو: رافينيا في قلب الهجوم، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال قالت بلي البرازيلي، اللي توصفو بلي هو المهاجم الصريح الأكثر جاهزية في العالم دابا، لعب حتى في اليسار واليمين وفي مركز صانع الألعاب، وبلي هو أوضح مثال على طريقة فليك في بناء التشكيلة: من 22 لاعب ميداني، 13 لعبو أكثر من مركز، وستة في ثلاثة مراكز وزوج في أربعة.",
  "وفي الدفاع، ستة من تمانية مدافعين جربو مراكز مختلفة، وإريك غارسيا وكانسيلو وتشافي إسبارت هوما اللي تحركو أكثر. إريك بدا الموسم ظهير يمين أساسي ولعب حتى قلب دفاع ومحور، ورجوعو لقلب الدفاع دفع جيرارد مارتين في الطريق العكسي من القلب للظهير. وكانسيلو بدا ظهير يسار ولعب على اليمين ومن بعد جناح في اليسار، وعطى ثلاثة تمريرات حاسمة في سرقسطة.",
  "وبالدي لعب ظهير وجناح، وكوندي لعب ظهير يمين وقلب دفاع، وتشافي إسبارت تثبت في اليسار ولعب على اليمين في أداءو الكبير في باريس، ومن بعد في وسط الملعب وهو مركزو الأصلي قدام أتلتيك، وبلي دابا يتمرن مع المجموعة ورجوعو ممكن يبدل التركيبة، حسب الجورنال. وما بقى في مركزو غير كريستنسن وكوبارسي، مع تبديل في شكل اللعب.",
  "وفي الوسط، رودري وبيدري وبرنال بقاو في مراكزهم، وكذلك فرمين قدام، ولكن دو يونغ هو اللي تحرك أكثر: لعب في الوسط وظهير في الميتروبوليتانو وقلب دفاع وصانع ألعاب في الكلاسيكو. وأولمو لعب صانع ألعاب وأعمق شوية ومهاجم وهمي، وغافي طلع قدام في بعض المرات.",
  "وفي الهجوم، أنتوني غوردون بدا أساسي في اليسار ولعب في الجهة الأخرى وفي مركز المهاجم، وكذلك أدييمي ورافينيا اللي لعب حتى صانع ألعاب، ولامين يامال وغابرييل جيسوس لعبو في مراكزهم الطبيعية ولكن فليك يشوفهم في مواقع أخرى، ولامين لعب الموسم اللي فات ورا المهاجم، والمدرب لمّح بلي ممكن يستعمل جيسوس صانع ألعاب."
 ],
}

d['news'].insert(0, art)
d['photos']['cn387'] = {
 "src": "photos/cn387.jpg",
 "alt": "هانزي فليك في مؤتمر صحافي مع برشلونة، صورة من أبريل 2025",
 "pos": "50% 50%",
 "who": "هانزي فليك في مؤتمر صحافي مع برشلونة (صورة من أبريل 2025)",
 "who_en": "Hansi Flick at a Barcelona press conference (photo from April 2025)",
 "who_fr": "Hansi Flick lors d’une conférence de presse du Barça (photo d’avril 2025)",
 "author": "JaflaumS05",
 "author_en": "JaflaumS05",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Hans-Dieter_Flick_during_a_press_conference_in_April_2025_at_FC_Barcelona.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
