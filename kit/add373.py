import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "373",
 "category": "الفريق",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T14:20:00Z",
 "photo": "cn373",
 "source": "بارسا يونيفرسال",
 "title": "برايان فارينياس يلعب ظهيرًا مع فليك... ومدربه السابق يشرح سبب تغيير مركزه",
 "summary": "شرح أوسكار لوبيز، المدرب السابق لبرايان فارينياس في خوفينيل أ، كيف تحوّل اللاعب من وسط مهاجم وجناح داخلي إلى ظهير مع هانسي فليك، معتبرًا أن المنافسة في وسط ميدان برشلونة تفسّر القرار، بعد أن بدأ فارينياس (19 عامًا) فوز برشلونة 3-0 على سرقسطة في كأس الملك.",
 "body": [
  "بدأ برايان فارينياس مباراة برشلونة أمام ريال سرقسطة في كأس الملك، التي انتهت 3-0، في مركز مختلف عن الذي نشأ فيه، في خطوة يشرحها أحد مدربيه السابقين في لا ماسيا، بحسب ما نشره موقع بارسا يونيفرسال.",
  "وكان فارينياس، 19 عامًا، بدأ مسيرته في الفئات الصغرى كلاعب وسط مهاجم، واستخدمه أوسكار لوبيز، مدربه في خوفينيل أ في موسم 2022-23، كجناح داخلي، في فريق ضمّ أيضًا لامين يامال وفيرمين لوبيز وباو كوبارسي.",
  "ويتذكر لوبيز، بحسب التقرير، لاعبًا يمكن الاعتماد عليه في إدارة نفسه دون تدخل مستمر من الجهاز الفني، ويشير إلى أن مساهمته وقتها كانت هجومية بالدرجة الأولى، إذ كانت تحركاته وقدرته على صناعة الفرص أبرز من أهدافه.",
  "وبعد فترة قضاها في وسط الميدان، تحوّل فارينياس إلى ظهير تحت إشراف هانسي فليك، وهو تغيير يراه لوبيز جزءًا مألوفًا من التحدي الذي يواجه الشبان الساعين إلى تثبيت أنفسهم في برشلونة، ويعتقد أن المنافسة في وسط الميدان تساعد في تفسير القرار.",
  "ويقوم اعتماد فليك على فارينياس على تنوّع مراكزه، على غرار تشافي إسبارت الذي بدأ لاعب وسط وأصبح ظهيرًا أيسر، إذ يُفترض أن يساعده فهمه لوسط الميدان على التأقلم مع متطلبات مركز الظهير، خصوصًا حين يبني برشلونة هجماته ويطلب من المدافعين التحرك إلى الداخل.",
  "ويرى لوبيز أن طبع اللاعب سيكون مهمًا بقدر موهبته الفنية عندما تأتي الفرص، وأن بدايته أمام سرقسطة كانت فرصة قوية لإظهار هذه المرونة."
 ],
 "title_en": "Brian Farinas plays at full-back under Flick, and his former coach explains the positional change",
 "summary_en": "Oscar Lopez, Brian Farinas's former coach in Juvenil A, explained how the player moved from attacking midfielder and inside forward to full-back under Hansi Flick, seeing competition in Barcelona's midfield as the reason, after the 19-year-old started the 3-0 Copa del Rey win over Zaragoza.",
 "body_en": [
  "Brian Farinas started Barcelona's Copa del Rey match against Real Zaragoza, which ended 3-0, in a position different from the one he grew up in, a step explained by one of his former coaches at La Masia, according to Barca Universal.",
  "Farinas, 19, began in the youth ranks as an attacking midfielder, and Oscar Lopez, his coach in Juvenil A in the 2022-23 season, used him as an inside forward in a team that also included Lamine Yamal, Fermin Lopez and Pau Cubarsi.",
  "Lopez remembers a player who could be trusted to manage himself without constant intervention from the staff, and points out that his contribution at the time was mainly attacking, with his movement and ability to create chances more noticeable than his goalscoring.",
  "After a spell in central midfield, Farinas was converted into a full-back under Hansi Flick, a change Lopez sees as a familiar part of the challenge facing young players trying to establish themselves at Barcelona, and he believes competition in midfield helps explain the decision.",
  "Flick's willingness to use Farinas rests on his range of positions, much like Xavi Espart, who began as a midfielder and is now a left-back, with his understanding of midfield expected to help him adapt to the demands of full-back, especially when Barcelona build attacks and ask defenders to move inside.",
  "Lopez believes the player's temperament will matter as much as his technical ability when chances come, and that his start against Zaragoza was a strong opportunity to show that flexibility."
 ],
 "title_fr": "Brian Farinas joue arrière avec Flick, et son ancien entraîneur explique ce changement de poste",
 "summary_fr": "Oscar Lopez, ancien entraîneur de Brian Farinas en Juvenil A, a expliqué comment le joueur est passé de milieu offensif et intérieur à arrière sous Hansi Flick, voyant dans la concurrence au milieu du Barça la raison de ce choix, après que le joueur de 19 ans a débuté le succès 3-0 en Coupe du Roi contre Saragosse.",
 "body_fr": [
  "Brian Farinas a débuté le match de Coupe du Roi contre le Real Saragosse, remporté 3-0, à un poste différent de celui dans lequel il a grandi, une évolution expliquée par l'un de ses anciens entraîneurs à La Masia, selon Barca Universal.",
  "Farinas, 19 ans, a commencé dans les catégories de jeunes comme milieu offensif, et Oscar Lopez, son entraîneur en Juvenil A lors de la saison 2022-23, l'utilisait comme intérieur dans une équipe qui comptait aussi Lamine Yamal, Fermin Lopez et Pau Cubarsi.",
  "Lopez se souvient d'un joueur à qui l'on pouvait faire confiance pour se gérer seul, sans intervention permanente du staff, et souligne que sa contribution à l'époque était surtout offensive, ses déplacements et sa capacité à créer des occasions étant plus visibles que ses buts.",
  "Après une période au milieu de terrain, Farinas a été converti en arrière sous Hansi Flick, un changement que Lopez voit comme une étape habituelle du défi des jeunes qui cherchent à s'imposer au Barça, et il estime que la concurrence au milieu aide à expliquer la décision.",
  "La confiance de Flick envers Farinas repose sur sa polyvalence, à l'image de Xavi Espart, milieu devenu arrière gauche, sa compréhension du milieu devant l'aider à s'adapter aux exigences du poste d'arrière, surtout quand le Barça construit ses attaques et demande aux défenseurs de rentrer à l'intérieur.",
  "Lopez estime que le tempérament du joueur comptera autant que sa qualité technique quand les occasions viendront, et que sa titularisation contre Saragosse était une belle occasion de montrer cette souplesse."
 ],
 "title_arz": "برايان فارينياس بيلعب ظهير مع فليك... ومدربه القديم بيشرح سبب تغيير مركزه",
 "summary_arz": "أوسكار لوبيز، المدرب القديم لبرايان فارينياس في خوفينيل أ، شرح إزاي اللاعب اتحوّل من وسط مهاجم وجناح داخلي لظهير مع هانسي فليك، وشايف إن المنافسة في وسط برشلونة هي اللي تفسّر القرار، بعد ما فارينياس (19 سنة) بدأ ماتش الفوز 3-0 على سرقسطة في كأس الملك.",
 "body_arz": [
  "برايان فارينياس بدأ ماتش برشلونة قدام ريال سرقسطة في كأس الملك، اللي خلص 3-0، في مركز مختلف عن اللي اتربى فيه، وده خطوة بيشرحها واحد من مدربيه القديمين في لا ماسيا، زي ما نشر موقع بارسا يونيفرسال.",
  "وفارينياس، 19 سنة، بدأ مشواره في الفئات الصغيرة كلاعب وسط مهاجم، وأوسكار لوبيز، مدربه في خوفينيل أ في موسم 2022-23، كان بيستخدمه جناح داخلي، في فريق كان فيه كمان لامين يامال وفيرمين لوبيز وباو كوبارسي.",
  "ولوبيز فاكر، حسب التقرير، لاعب ينفع تعتمد عليه إنه يدير نفسه من غير تدخل دايم من الجهاز الفني، وبيشير إن مساهمته وقتها كانت هجومية بالدرجة الأولى، لأن تحركاته وقدرته على صناعة الفرص كانت أبين من أهدافه.",
  "وبعد فترة في وسط الملعب، فارينياس اتحوّل لظهير تحت إشراف هانسي فليك، وده تغيير لوبيز شايفه جزء مألوف من التحدي اللي بيواجه الشباب اللي عايزين يثبتوا نفسهم في برشلونة، وشايف إن المنافسة في وسط الملعب بتساعد تفسّر القرار.",
  "واعتماد فليك على فارينياس قايم على تنوّع مراكزه، زي تشافي إسبارت اللي بدأ لاعب وسط وبقى ظهير شمال، وفهمه لوسط الملعب المفروض يساعده يتأقلم مع متطلبات مركز الظهير، خصوصًا لما برشلونة يبني هجماته ويطلب من المدافعين يتحركوا لجوه.",
  "ولوبيز شايف إن طبع اللاعب هيكون مهم قد موهبته الفنية لما الفرص تيجي، وإن بدايته قدام سرقسطة كانت فرصة قوية يبيّن فيها المرونة دي."
 ],
 "title_ary": "برايان فارينياس كيلعب ظهير مع فليك... ومدربو القديم كيشرح علاش بدّل المركز",
 "summary_ary": "أوسكار لوپيز، المدرب القديم ديال برايان فارينياس فخوفينيل أ، شرح كيفاش اللاعب تحوّل من وسط مهاجم وجناح داخلي لظهير مع هانسي فليك، وكيشوف بلي المنافسة فوسط برشلونة كتفسّر القرار، من بعد ما فارينياس (19 عام) بدا ماتش الفوز 3-0 على سرقسطة فكأس الملك.",
 "body_ary": [
  "برايان فارينياس بدا ماتش برشلونة قدام ريال سرقسطة فكأس الملك، اللي سالا 3-0، فمركز مختلف على اللي تربى فيه، وهي خطوة كيشرحها واحد من المدربين القدام ديالو فلاماسيا، حسب ما نشر موقع بارسا يونيفرسال.",
  "وفارينياس، 19 عام، بدا المسار ديالو فالفئات الصغيرة كلاعب وسط مهاجم، وأوسكار لوپيز، المدرب ديالو فخوفينيل أ فموسم 2022-23، كان كيستعملو جناح داخلي، ففريق كان فيه حتى لامين يامال وفيرمين لوپيز وباو كوبارسي.",
  "ولوپيز كيتفكّر لاعب كان يمكن تتكل عليه يدبّر راسو بلا تدخّل دايم من الطاقم التقني، وكيشير بلي المساهمة ديالو ديك الساعة كانت هجومية بالدرجة الأولى، حيت التحركات ديالو والقدرة على صناعة الفرص كانو باينين كثر من الأهداف.",
  "ومن بعد فترة فوسط الميدان، فارينياس تحوّل لظهير تحت إشراف هانسي فليك، وهو تغيير لوپيز كيشوفو جزء مألوف من التحدي اللي كيواجه الشباب اللي باغيين يثبتو راسهم فبرشلونة، وكيشوف بلي المنافسة فوسط الميدان كتساعد تفسّر القرار.",
  "واعتماد فليك على فارينياس كيقوم على تنوّع المراكز ديالو، بحال تشافي إسبارت اللي بدا لاعب وسط وولى ظهير يسار، وفهمو لوسط الميدان المفروض يساعدو يتأقلم مع متطلبات مركز الظهير، خصوصًا ملي برشلونة كيبني الهجمات وكيطلب من المدافعين يتحركو للداخل.",
  "ولوپيز كيشوف بلي الطبع ديال اللاعب غادي يكون مهم بقدر الموهبة التقنية ديالو ملي تجيو الفرص، وبلي البداية ديالو قدام سرقسطة كانت فرصة قوية باش يوري هاد المرونة."
 ],
 "title_arq": "برايان فارينياس يلعب ظهير مع فليك... ومدربو القديم يشرح علاش بدّل المركز",
 "summary_arq": "أوسكار لوپيز، المدرب القديم تاع برايان فارينياس في خوفينيل أ، شرح كيفاش اللاعب تحوّل من وسط مهاجم وجناح داخلي لظهير مع هانسي فليك، ويشوف بلي المنافسة في وسط برشلونة هي اللي تفسّر القرار، بعد ما فارينياس (19 سنة) بدا ماتش الفوز 3-0 على سرقسطة في كأس الملك.",
 "body_arq": [
  "برايان فارينياس بدا ماتش برشلونة قدام ريال سرقسطة في كأس الملك، اللي كمل 3-0، في مركز مختلف على اللي تربى فيه، وهي خطوة يشرحها واحد من المدربين القدام تاعو في لا ماسيا، حسب ما نشر موقع بارسا يونيفرسال.",
  "وفارينياس، 19 سنة، بدا المشوار تاعو في الفئات الصغيرة كلاعب وسط مهاجم، وأوسكار لوپيز، المدرب تاعو في خوفينيل أ في موسم 2022-23، كان يستعملو جناح داخلي، في فريق كان فيه حتى لامين يامال وفيرمين لوپيز وباو كوبارسي.",
  "ولوپيز يتفكّر لاعب كان يتّكل عليه يدبّر راسو بلا تدخّل دايم من الطاقم الفني، ويشير بلي المساهمة تاعو ديك الساعة كانت هجومية بالدرجة الأولى، حيت التحركات تاعو والقدرة على صناعة الفرص كانو باينين كثر من الأهداف.",
  "ومن بعد فترة في وسط الميدان، فارينياس تحوّل لظهير تحت إشراف هانسي فليك، وهو تغيير لوپيز يشوفو جزء مألوف من التحدي اللي يواجه الشباب اللي حابين يثبتو راسهم في برشلونة، ويشوف بلي المنافسة في وسط الميدان تساعد تفسّر القرار.",
  "واعتماد فليك على فارينياس قايم على تنوّع المراكز تاعو، كيف تشافي إسبارت اللي بدا لاعب وسط وولى ظهير يسار، وفهمو لوسط الميدان المفروض يساعدو يتأقلم مع متطلبات مركز الظهير، خاصة كي برشلونة يبني الهجمات ويطلب من المدافعين يتحركو للداخل.",
  "ولوپيز يشوف بلي الطبع تاع اللاعب غادي يكون مهم بقدر الموهبة الفنية تاعو كي تجيو الفرص، وبلي البداية تاعو قدام سرقسطة كانت فرصة قوية باش يوري هاد المرونة."
 ],
}

d['news'].insert(0, art)
d['photos']['cn373'] = {
 "src": "photos/cn373.jpg",
 "alt": "ملعب خوان غامبر في المدينة الرياضية لبرشلونة من الجو",
 "pos": "50% 50%",
 "who": "ملعب خوان غامبر في المدينة الرياضية لبرشلونة (صورة توضيحية)",
 "who_en": "The Johan Cruyff stadium at Barcelona's training base (illustrative photo)",
 "who_fr": "Le stade Johan Cruyff au centre d'entraînement du Barça (photo d'illustration)",
 "author": "Wilnel José Verdú Guerrero, Wikimedia Commons",
 "author_en": "Wilnel José Verdú Guerrero, Wikimedia Commons",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Estadi_Johan_Cruyff.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
