import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "374",
 "category": "الفريق",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T14:42:49Z",
 "photo": "cn374",
 "source": "موندو ديبورتيفو",
 "title": "غورين: «أحب برشلونة وكاتالونيا وناسها»... وأول لاعب من مواليد 2009 يظهر مع الفريق الأول",
 "summary": "قال أوريان غورين، بعد ظهوره الأول مع برشلونة أمام سرقسطة، إن اللعب في الفريق الأول حلم منذ الصغر وإن الطريق طويل ويحتاج إلى عمل يومي، وكشف ما طلبه منه هانسي فليك قبل دخوله، ليصبح أول لاعب من مواليد 2009 يظهر مع الفريق الأول وثاني إسرائيلي بعد غاي أسولين.",
 "body": [
  "نشر برشلونة، كما جرت العادة، صور مبتدئ جديد بالفريق الأول: أوريان غورين، الذي أصبح أمام سرقسطة أول لاعب من مواليد 2009 يظهر مع الفريق الأول، بحسب ما نشرته موندو ديبورتيفو.",
  "ووقف اللاعب، 17 عامًا، أمام حروف لا ماسيا بقميصه رقم 32، بعد أن كان قد تلقى استدعاءً من منتخب إسرائيل الأول لم يتمكّن من تلبية تجمّعه بسبب آلام، ليصبح ثاني إسرائيلي يظهر مع الفريق الأول بعد غاي أسولين.",
  "وقال غورين لوسائل النادي: «اللعب في الفريق الأول حلم لي منذ الصغر، شيء يتخيله كثير من الأطفال في العالم. أنا سعيد جدًا وأتمنى أن أواصل العمل لأعيش أيامًا أخرى مثل يوم سرقسطة».",
  "وأضاف: «الطريق طويل جدًا. عليّ أن أواصل العمل، سواء في الفريق الأول أو الفريق الرديف أو حيث يلزم. يجب أن أقدّم أقصى ما لديّ. كان كل شيء سريعًا بعض الشيء، لكني أعمل كل يوم لأصبح أفضل».",
  "ويتحدث غورين، الذي وصل في 2022 من مكابي بتاح تكفا، الكاتالونية بطلاقة رغم أربع سنوات فقط في برشلونة: «أحب برشلونة وكاتالونيا وناسها. التأقلم سار معي بشكل جيد جدًا. أريد أيضًا أن أشكر عائلتي وأصدقائي وكل من ساعدني في هذا الطريق. هذا يمنحني طاقة كبيرة لأواصل التحسّن كل يوم وأصل إلى أبعد ما يمكن». وعن أسلوبه في اللعب قال: «أعتقد أنني لاعب ذكي يعرف كيف يتأقلم مع أسلوب اللعب أو مع زميله، مع أي شيء. هذا ساعدني كثيرًا».",
  "ولعب غورين الشوط الثاني كاملًا في ملعب إيبيركاخا، وأوضح ما قاله له هانسي فليك قبل دخوله: «قال لي إن أدخل الملعب بهدوء كبير وثقة كبيرة، وأن أفعل ما أعرفه». وأصبح غورين خليفة أليكس كامبوس كأحدث لاعب من لا ماسيا يظهر مع الفريق الأول، بعد برايان فارينياس وحمزة عبد الكريم."
 ],
 "title_en": "Goren: 'I love Barcelona, Catalonia and its people' - and the first player born in 2009 to appear for the first team",
 "summary_en": "Orian Goren said after his Barcelona debut against Zaragoza that playing for the first team is a childhood dream and that the road is long and needs daily work, and explained what Hansi Flick asked of him before he came on, becoming the first player born in 2009 to appear for the first team and the second Israeli after Gai Assulin.",
 "body_en": [
  "Barcelona published photographs of a new first-team debutant on Thursday, as has become tradition: Orian Goren, who against Zaragoza became the first player born in 2009 to appear for the first team, according to Mundo Deportivo.",
  "The 17-year-old posed with his number 32 in front of the La Masia letters, after being called up by Israel's senior national team but unable to join the camp because of discomfort, becoming the second Israeli to appear for the first team after Gai Assulin.",
  "Goren told the club's media: \u201cPlaying for the first team is a dream I have had since I was small, something many children around the world imagine. I am very happy and I hope to keep working so I can have more days like the one in Zaragoza.\u201d",
  "He added: \u201cIt is a very long road. I have to keep working, whether in the first team, in the reserve team or wherever is needed. I have to give my maximum. Everything has been a bit fast, but I work every day to be better.\u201d",
  "Goren, who arrived in 2022 from Maccabi Petah Tikva, speaks fluent Catalan after only four years in Barcelona: \u201cI love Barcelona, Catalonia and its people. The adaptation has gone very well for me. I also want to thank my family, my friends and everyone who has helped me on this path. It gives me a lot of energy to keep improving every day and get as far as possible.\u201d On his game he said: \u201cI think I am an intelligent player who knows how to adapt to the style of play or to his team-mate, to whatever. That has helped me a lot.\u201d",
  "Goren played the whole second half at the Ibercaja stadium and explained what Hansi Flick told him before he went on: \u201cHe told me to go on very calmly and with a lot of confidence, and to do what I know how to do.\u201d Goren follows Alex Campos as the latest La Masia player to appear for the first team, after Bryan Farinas and Hamza Abdelkarim."
 ],
 "title_fr": "Goren : « J'aime Barcelone, la Catalogne et ses habitants »... et premier joueur né en 2009 à jouer avec l'équipe première",
 "summary_fr": "Orian Goren a déclaré après ses débuts avec le Barça contre Saragosse que jouer en équipe première est un rêve d'enfance et que le chemin est long et demande du travail quotidien, et a expliqué ce que Hansi Flick lui a demandé avant son entrée, devenant le premier joueur né en 2009 à jouer avec l'équipe première et le deuxième Israélien après Gai Assulin.",
 "body_fr": [
  "Le Barça a publié jeudi les photos d'un nouveau debutant en équipe première, comme le veut la tradition : Orian Goren, qui est devenu contre Saragosse le premier joueur né en 2009 à jouer avec l'équipe première, selon Mundo Deportivo.",
  "Le joueur de 17 ans a posé avec son numéro 32 devant les lettres de La Masia, après avoir été appelé par l'équipe nationale d'Israël sans pouvoir rejoindre le rassemblement en raison de gênes, devenant le deuxième Israélien à jouer en équipe première après Gai Assulin.",
  "Goren a déclaré aux médias du club : « Jouer en équipe première est un rêve que j'ai depuis petit, quelque chose que beaucoup d'enfants dans le monde imaginent. Je suis très heureux et j'espère continuer à travailler pour vivre d'autres journées comme celle de Saragosse. »",
  "Il a ajouté : « Le chemin est très long. Je dois continuer à travailler, que ce soit en équipe première, avec l'équipe réserve ou là où il le faut. Je dois donner mon maximum. Tout a été un peu rapide, mais je travaille chaque jour pour être meilleur. »",
  "Goren, arrivé en 2022 en provenance du Maccabi Petah Tikva, parle un catalan parfait après seulement quatre ans à Barcelone : « J'aime Barcelone, la Catalogne et ses habitants. L'adaptation s'est très bien passée. Je veux aussi remercier ma famille, mes amis et tous ceux qui m'ont aidé sur ce chemin. Cela me donne beaucoup d'énergie pour continuer à progresser chaque jour et aller le plus loin possible. » Sur son jeu, il a dit : « Je pense être un joueur intelligent qui sait s'adapter au style de jeu ou à son coéquipier, à tout. Cela m'a beaucoup aidé. »",
  "Goren a joué toute la seconde période au stade Ibercaja et a expliqué ce que Hansi Flick lui a dit avant d'entrer : « Il m'a dit d'entrer très tranquillement et avec beaucoup de confiance, et de faire ce que je sais faire. » Goren succède à Alex Campos comme dernier joueur de La Masia à jouer en équipe première, après Bryan Farinas et Hamza Abdelkarim."
 ],
 "title_arz": "غورين: «بحب برشلونة وكاتالونيا وناسها»... وأول لاعب من مواليد 2009 يظهر مع الفريق الأول",
 "summary_arz": "أوريان غورين قال بعد ظهوره الأول مع برشلونة قدام سرقسطة إن اللعب في الفريق الأول حلم من وهو صغير وإن الطريق طويل وعايز شغل كل يوم، وحكى إيه اللي هانسي فليك طلبه منه قبل ما يدخل، وبقى أول لاعب من مواليد 2009 يظهر مع الفريق الأول وتاني إسرائيلي بعد غاي أسولين.",
 "body_arz": [
  "برشلونة نشر، زي العادة، صور مبتدئ جديد في الفريق الأول: أوريان غورين، اللي بقى قدام سرقسطة أول لاعب من مواليد 2009 يظهر مع الفريق الأول، زي ما نشرت موندو ديبورتيفو.",
  "واللاعب، 17 سنة، وقف قدام حروف لا ماسيا بقميصه رقم 32، بعد ما كان اتنادى من منتخب إسرائيل الأول وما قدرش يروح المعسكر بسبب آلام، وبقى تاني إسرائيلي يظهر مع الفريق الأول بعد غاي أسولين.",
  "وغورين قال لوسايل النادي: «اللعب في الفريق الأول حلم عندي من وأنا صغير، حاجة بيتخيلها كتير من العيال في العالم. أنا مبسوط جدًا وبتمنى أكمل شغل عشان أعيش أيام تانية زي يوم سرقسطة».",
  "وزاد: «الطريق طويل جدًا. لازم أكمل شغل، سواء في الفريق الأول أو الفريق الرديف أو أي مكان يلزم. لازم أقدّم أقصى اللي عندي. كل حاجة كانت سريعة شوية، بس أنا بشتغل كل يوم عشان أبقى أحسن».",
  "وغورين، اللي وصل في 2022 من مكابي بتاح تكفا، بيتكلم كاتالوني بطلاقة رغم أربع سنين بس في برشلونة: «بحب برشلونة وكاتالونيا وناسها. التأقلم مشي معايا كويس جدًا. وعايز كمان أشكر عيلتي وأصحابي وكل اللي ساعدني في الطريق ده. ده بيديني طاقة كبيرة أكمل تحسّن كل يوم وأوصل لأبعد حاجة ممكنة». وعن أسلوبه قال: «أنا شايف نفسي لاعب ذكي بيعرف يتأقلم مع أسلوب اللعب أو مع زميله، مع أي حاجة. ده ساعدني كتير».",
  "وغورين لعب الشوط التاني كله في ملعب إيبيركاخا، وحكى إيه اللي هانسي فليك قاله له قبل ما يدخل: «قال لي أدخل الملعب بهدوء كبير وثقة كبيرة، وأعمل اللي أنا عارفه». وغورين بقى خليفة أليكس كامبوس كأحدث لاعب من لا ماسيا يظهر مع الفريق الأول، بعد برايان فارينياس وحمزة عبد الكريم."
 ],
 "title_ary": "غورين: «كنحب برشلونة وكاتالونيا والناس ديالها»... وأول لاعب من مواليد 2009 كيلعب مع الفريق الأول",
 "summary_ary": "أوريان غورين قال من بعد الظهور الأول ديالو مع برشلونة قدام سرقسطة بلي اللعب فالفريق الأول حلم من الصغر وبلي الطريق طويل وكيتطلب خدمة كل نهار، وشرح شنو طلب منو هانسي فليك قبل ما يدخل، وولى أول لاعب من مواليد 2009 كيلعب مع الفريق الأول وتاني إسرائيلي من بعد غاي أسولين.",
 "body_ary": [
  "برشلونة نشر، كيف العادة، تصاور مبتدئ جديد فالفريق الأول: أوريان غورين، اللي ولى قدام سرقسطة أول لاعب من مواليد 2009 كيلعب مع الفريق الأول، حسب ما نشرات موندو ديبورتيفو.",
  "واللاعب، 17 عام، وقف قدام حروف لاماسيا بالقميص رقم 32، من بعد ما كان تعيّط ليه المنتخب الإسرائيلي الأول وما قدرش يلحق التجمّع بسباب الآلام، وولى تاني إسرائيلي كيلعب مع الفريق الأول من بعد غاي أسولين.",
  "وغورين قال لوسائل النادي: «اللعب فالفريق الأول حلم عندي من الصغر، حاجة كيتخيّلها بزاف ديال الدراري فالعالم. أنا فرحان بزاف وكنتمنى نكمّل الخدمة باش نعيش أيام خرى بحال نهار سرقسطة».",
  "وزاد: «الطريق طويل بزاف. خاصني نكمّل الخدمة، إما فالفريق الأول ولا فالفريق الرديف ولا فين ما كان. خاصني نعطي أقصى ما عندي. كلشي كان سريع شوية، ولكن كنخدم كل نهار باش نكون أحسن».",
  "وغورين، اللي وصل ف2022 من مكابي پيتاح تكڤا، كيهضر كاتالونية بطلاقة رغم ربعة ديال العام غير فبرشلونة: «كنحب برشلونة وكاتالونيا والناس ديالها. التأقلم مشى معايا مزيان بزاف. وبغيت نشكر عائلتي وصحابي وكل من عاوني فهاد الطريق. هادشي كيعطيني طاقة كبيرة باش نكمّل التحسّن كل نهار ونوصل لأبعد ما يمكن». وعلى اللعب ديالو قال: «كنشوف راسي لاعب ذكي كيعرف يتأقلم مع أسلوب اللعب ولا مع صاحبو، مع أي حاجة. هادشي عاوني بزاف».",
  "وغورين لعب الشوط الثاني كامل فملعب إيبيركاخا، وشرح شنو قال ليه هانسي فليك قبل ما يدخل: «قال لي دخل للملعب بهدوء كبير وثقة كبيرة، ودير اللي كتعرف». وغورين ولى خليفة أليكس كامپوس كأحدث لاعب من لاماسيا كيلعب مع الفريق الأول، من بعد برايان فارينياس وحمزة عبد الكريم."
 ],
 "title_arq": "غورين: «نحب برشلونة وكاتالونيا والناس تاعها»... وأول لاعب من مواليد 2009 يلعب مع الفريق الأول",
 "summary_arq": "أوريان غورين قال من بعد الظهور الأول تاعو مع برشلونة قدام سرقسطة بلي اللعب في الفريق الأول حلم من الصغر وبلي الطريق طويل ويحتاج خدمة كل نهار، وشرح واش طلب منو هانسي فليك قبل ما يدخل، وولى أول لاعب من مواليد 2009 يلعب مع الفريق الأول وتاني إسرائيلي من بعد غاي أسولين.",
 "body_arq": [
  "برشلونة نشر، كيف العادة، تصاور مبتدئ جديد في الفريق الأول: أوريان غورين، اللي ولى قدام سرقسطة أول لاعب من مواليد 2009 يلعب مع الفريق الأول، حسب ما نشرت موندو ديبورتيفو.",
  "واللاعب، 17 سنة، وقف قدام حروف لا ماسيا بالقميص رقم 32، من بعد ما كان تعيّط ليه المنتخب الإسرائيلي الأول وما قدرش يلحق التجمّع بسباب الآلام، وولى تاني إسرائيلي يلعب مع الفريق الأول من بعد غاي أسولين.",
  "وغورين قال لوسائل النادي: «اللعب في الفريق الأول حلم عندي من الصغر، حاجة يتخيّلها بزاف من الدراري في العالم. أنا فرحان بزاف وكنتمنى نكمّل الخدمة باش نعيش أيام خرى كيف نهار سرقسطة».",
  "وزاد: «الطريق طويل بزاف. لازم نكمّل الخدمة، إما في الفريق الأول ولا في الفريق الرديف ولا وين ما كان. لازم نعطي أقصى ما عندي. كلشي كان سريع شوية، بصح أنا نخدم كل نهار باش نكون أحسن».",
  "وغورين، اللي وصل في 2022 من مكابي پيتاح تكڤا، يهضر كاتالونية بطلاقة رغم ربعة سنين غير في برشلونة: «نحب برشلونة وكاتالونيا والناس تاعها. التأقلم مشى معايا مزيان بزاف. وحبيت نشكر عايلتي وصحابي وكل من عاوني في هاد الطريق. هادشي يعطيني طاقة كبيرة باش نكمّل التحسّن كل نهار ونوصل لأبعد ما يمكن». وعلى اللعب تاعو قال: «كنشوف راسي لاعب ذكي يعرف يتأقلم مع أسلوب اللعب ولا مع صاحبو، مع أي حاجة. هادشي عاوني بزاف».",
  "وغورين لعب الشوط الثاني كامل في ملعب إيبيركاخا، وشرح واش قال ليه هانسي فليك قبل ما يدخل: «قال لي دخل للملعب بهدوء كبير وثقة كبيرة، ودير اللي تعرف». وغورين ولى خليفة أليكس كامپوس كأحدث لاعب من لا ماسيا يلعب مع الفريق الأول، من بعد برايان فارينياس وحمزة عبد الكريم."
 ],
}

d['news'].insert(0, art)
d['photos']['cn374'] = {
 "src": "photos/cn374.jpg",
 "alt": "مبنى لا ماسيا القديم في برشلونة",
 "pos": "50% 55%",
 "who": "مبنى لا ماسيا القديم في برشلونة (صورة توضيحية)",
 "who_en": "The old La Masia building in Barcelona (illustrative photo)",
 "who_fr": "L'ancien bâtiment de La Masia à Barcelone (photo d'illustration)",
 "author": "MARIA ROSA FERRE, Wikimedia Commons",
 "author_en": "MARIA ROSA FERRE, Wikimedia Commons",
 "license": "CC BY-SA 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:La_Masia_(Can_Planas)_(Barcelona)_-_1.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
