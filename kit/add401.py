import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "401",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T09:15:33Z",
 "photo": "cn401",
 "source": "بي بي سي سبورت",
 "title": "أراوخو: تناولت أدوية للنوم أكثر من عام... والبطاقة الحمراء أمام تشيلسي كانت لحظة التوقف",
 "summary": "كشف رونالد أراوخو في مقال لغيّم بلاغي على موقع «بي بي سي سبورت» أنه أمضى أكثر من عام يتناول أدوية للنوم خلال فترة صعبة مع برشلونة، وأن زوجته أخفت عنه الحبوب، وأن البطاقة الحمراء أمام تشيلسي كانت اللحظة التي قرر فيها التوقف وطلب المساعدة، معتبرًا ذلك «أفضل قرار في حياته».",
 "body": [
  "كشف رونالد أراوخو، مدافع برشلونة المعار إلى ليفربول، أنه أمضى أكثر من عام يتناول أدوية للنوم خلال فترة صعبة عاشها مع النادي، بحسب ما نقله مقال للصحافي غيّم بلاغي على موقع «بي بي سي سبورت».",
  "وقال أراوخو: «لم أقل هذا من قبل، لكنني كنت أتناول أدوية لأنام لأكثر من عام... زوجتي أخفت عني الحبوب. تخيّل ذلك. كانت تقول إنني لا أستطيع أخذها، وكنا نتشاجر لأنني أقول إنني أحتاجها لأنام».",
  "وأوضح أنه لم يكن في حال جيدة لنحو عام، لا في بيته مع زوجته وبناته ولا وهو يمارس ما يحبه، وأن البطاقة الحمراء أمام تشيلسي وهو يحمل بطاقة صفراء كانت اللحظة التي قال فيها «كفى»: «إذا كنت في الحالة الذهنية الصحيحة، لا ترتكب تدخلًا كهذا».",
  "وبحسب المقال، توقف أراوخو عن اللعب شهرًا وطلب المساعدة، واستند إلى إيمانه وعائلته والمختصين، وكتب له زملاؤه ومن بينهم بيدري، كما كتب له لاعبون من كل الدوريات تقريبًا بعضهم أسماء كبيرة لم يتحدثوا علنًا، وقال: «أدركت أنني لست وحدي. علينا أن نتحدث أكثر عن كل هذا». وأضاف أن والده لم يفهم الأمر في البداية لكنه دعم قراره، وأنه يعتبر ما فعله «أفضل قرار في حياتي»: «الآن أستمتع، أبتسم، أستمتع بفعل ما أحبه وبوجودي مع عائلتي».",
  "ويقدم أراوخو مع ليفربول، حيث انضم معارًا الصيف الماضي، مستويات جعلته محبوبًا في «أنفيلد»، وقد سجل هدف التعادل 2-2 أمام فياريال بعد تأخر فريقه 0-2 وألقى بنفسه في المدرجات، وزار طفلة لم تشارك في عناق الجمهور ونظم النادي لها لقاء معه، وهي من عائلة تحمل قضية عن مرض السكري من النوع الأول.",
  "وذكّر المقال بأصل اللاعب من مدينة ريفيرا على الحدود البرازيلية، وظهوره الأول مع فريق مدينته في سن 13، وانتقاله إلى مونتيفيديو في 17، ولعبه في الوسط قبل أن يتحول إلى قلب دفاع، واختياره فريق برشلونة ب على خيارات أخرى، وقد خاض أكثر من 200 مباراة مع برشلونة وفاز بثلاثة ألقاب في الدوري الإسباني."
 ],
 "title_en": "Araujo: I took sleeping tablets for over a year, and the Chelsea red card was the moment I stopped",
 "summary_en": "Ronald Araujo told a Guillem Balague column for BBC Sport that he spent more than a year taking medication to sleep during a difficult spell at Barcelona, that his wife hid the tablets from him, and that the red card against Chelsea was the moment he stopped and asked for help, calling it 'the best decision of my life'.",
 "body_en": [
  "Ronald Araujo, the Barcelona defender on loan at Liverpool, revealed that he spent more than a year taking medication to sleep during a difficult spell at the club, in a column by Guillem Balague for BBC Sport.",
  "Araujo said: 'I've never said this, but I was taking medication to get to sleep for over a year... My wife even hid the tablets from me. Imagine that. She said I couldn't take them. We'd argue because I'd say, I need them to sleep.'",
  "He explained that for almost a year he did not feel right, neither at home with his wife and daughters nor doing the thing he loves most, and that the red card against Chelsea while already on a yellow was the moment he said 'enough': 'If you're in the right frame of mind, you don't make a challenge like that.'",
  "According to the column, Araujo stopped playing for a month and asked for help, leaning on his faith, his family and professionals, and team-mates including Pedri wrote to him, as did players from almost every league, some of them big names who have never spoken publicly. 'I realised I wasn't alone. We need to talk more about it all,' he said, adding that his father did not understand at first but backed his decision, and that he now calls it 'the best decision of my life': 'Now I'm enjoying it, I'm smiling, I enjoy doing what I love, and I enjoy being with my family.'",
  "Araujo has won over Anfield since joining Liverpool on loan in the summer, scoring to make it 2-2 against Villarreal after his side were 2-0 down and throwing himself into the crowd, and the club arranged for him to meet a girl who missed out on the group hug, from a family that campaigns on type 1 diabetes.",
  "The column recalled his origins in Rivera on the Brazilian border, his first-team debut for his hometown club at 13, his move to Montevideo at 17, his switch from midfield to centre-back, his choice of Barcelona's B team over other options, and his more than 200 games for Barcelona with three La Liga titles."
 ],
 "title_fr": "Araujo : j'ai pris des somnifères pendant plus d'un an, et le rouge contre Chelsea a été le moment d'arrêter",
 "summary_fr": "Ronald Araujo a confié dans une chronique de Guillem Balague pour BBC Sport qu'il avait pris des médicaments pour dormir pendant plus d'un an lors d'une période difficile au Barça, que sa femme lui avait caché les comprimés, et que le carton rouge contre Chelsea avait été le moment où il s'est arrêté et a demandé de l'aide, ce qu'il qualifie de « meilleure décision de ma vie ».",
 "body_fr": [
  "Ronald Araujo, défenseur du Barça prêté à Liverpool, a révélé qu'il avait pris des médicaments pour dormir pendant plus d'un an lors d'une période difficile au club, dans une chronique de Guillem Balague pour BBC Sport.",
  "Araujo a déclaré : « Je ne l'ai jamais dit, mais j'ai pris des médicaments pour dormir pendant plus d'un an... Ma femme m'a même caché les comprimés. Imaginez. Elle disait que je ne pouvais pas les prendre. On se disputait parce que je disais que j'en avais besoin pour dormir. »",
  "Il a expliqué que pendant presque un an il n'allait pas bien, ni chez lui avec sa femme et ses filles, ni en faisant ce qu'il aime le plus, et que le carton rouge contre Chelsea alors qu'il avait déjà un jaune a été le moment où il a dit « ça suffit » : « Si vous êtes dans le bon état d'esprit, vous ne faites pas un tacle comme celui-là. »",
  "Selon la chronique, Araujo a arrêté de jouer pendant un mois et demandé de l'aide, en s'appuyant sur sa foi, sa famille et des professionnels, et des coéquipiers dont Pedri lui ont écrit, comme des joueurs de presque tous les championnats, certains très connus et jamais exprimés publiquement. « J'ai réalisé que je n'étais pas seul. Il faut en parler davantage », a-t-il dit, ajoutant que son père n'avait pas compris au début mais avait soutenu sa décision, et qu'il parle aujourd'hui de « la meilleure décision de ma vie » : « Maintenant je profite, je souris, j'aime faire ce que j'aime et être avec ma famille. »",
  "Araujo s'est imposé à Anfield depuis son prêt à Liverpool l'été dernier, marquant pour revenir à 2-2 contre Villarreal après un 0-2 et plongeant dans la tribune, et le club a organisé sa rencontre avec une fillette qui avait manqué l'accolade collective, issue d'une famille engagée sur le diabète de type 1.",
  "La chronique rappelle ses origines à Rivera, à la frontière brésilienne, ses débuts avec le club de sa ville à 13 ans, son départ pour Montevideo à 17 ans, son passage du milieu au poste de défenseur central, son choix de l'équipe B du Barça plutôt que d'autres options, et ses plus de 200 matches avec le Barça pour trois titres de Liga."
 ],
 "title_arz": "أراوخو: خدت أدوية للنوم أكتر من سنة... والكارت الأحمر قدام تشيلسي كان لحظة التوقف",
 "summary_arz": "رونالد أراوخو قال في مقال لغيّم بلاغي على موقع «بي بي سي سبورت» إنه قعد أكتر من سنة بياخد أدوية للنوم في فترة صعبة مع برشلونة، وإن مراته خبّت عنه الحبوب، وإن الكارت الأحمر قدام تشيلسي كان اللحظة اللي قرر فيها يوقف ويطلب مساعدة، واعتبر ده «أحسن قرار في حياته».",
 "body_arz": [
  "رونالد أراوخو، مدافع برشلونة المعار لليفربول، كشف إنه قعد أكتر من سنة بياخد أدوية للنوم في فترة صعبة عاشها مع النادي، حسب ما نقله مقال للصحافي غيّم بلاغي على موقع «بي بي سي سبورت».",
  "وأراوخو قال: «عمري ما قلت ده، بس كنت باخد أدوية علشان أنام لأكتر من سنة... مراتي خبّت عني الحبوب. تخيل. كانت بتقول إني مش قادر آخدهم، وكنا بنتخانق لأني بقول إني محتاجهم علشان أنام».",
  "ووضّح إنه ما كانش في حالة كويسة لحوالي سنة، لا في بيته مع مراته وبناته ولا وهو بيعمل اللي بيحبه، وإن الكارت الأحمر قدام تشيلسي وهو عنده كارت أصفر كان اللحظة اللي قال فيها «كفاية»: «لو إنت في الحالة الذهنية الصح، مش بتعمل تدخل زي ده».",
  "وحسب المقال، أراوخو وقف يلعب شهر وطلب مساعدة، واستند لإيمانه وعيلته والمختصين، وزمايله كتبوا له ومنهم بيدري، وكمان لاعيبة من كل الدوريات تقريبًا بعضهم أسماء كبيرة ما اتكلموش علنًا، وقال: «أدركت إني مش لوحدي. لازم نتكلم أكتر عن كل ده». وزاد إن أبوه ما فهمش الموضوع في الأول بس دعم قراره، وإنه بيعتبر اللي عمله «أحسن قرار في حياتي»: «دلوقتي بستمتع، ببتسم، بستمتع بعمل اللي بحبه وبوجودي مع عيلتي».",
  "وأراوخو بيلعب مع ليفربول، اللي انضم له معار الصيف اللي فات، بمستويات خلت جمهور «أنفيلد» يحبه، وسجل هدف التعادل 2-2 قدام فياريال بعد ما فريقه كان متأخر 0-2 ورمى نفسه في المدرجات، وزار طفلة ما شاركتش في عناق الجمهور والنادي رتّب لها مقابلة معاه، وهي من عيلة عندها قضية عن مرض السكري من النوع الأول.",
  "والمقال فكّر بأصل اللاعب من مدينة ريفيرا على الحدود البرازيلية، وظهوره الأول مع فريق مدينته في سن 13، وانتقاله لمونتيفيديو في 17، ولعبه في الوسط قبل ما يتحول لقلب دفاع، واختياره فريق برشلونة ب على خيارات تانية، وإنه لعب أكتر من 200 ماتش مع برشلونة وكسب تلات ألقاب في الدوري الإسباني."
 ],
 "title_ary": "أراوخو: خديت أدوية للنعاس أكثر من عام... والكارت الأحمر قدام تشيلسي كان لحظة التوقف",
 "summary_ary": "رونالد أراوخو قال في مقال لغيّم بلاغي على موقع «بي بي سي سبورت» بلي قضى أكثر من عام كياخد أدوية للنعاس ففترة صعيبة مع برشلونة، وبلي مراتو خبات عليه الحبوب، وبلي الكارت الأحمر قدام تشيلسي كان اللحظة اللي قرر فيها يوقف ويطلب المساعدة، واعتبرها «أحسن قرار في حياتو».",
 "body_ary": [
  "رونالد أراوخو، مدافع برشلونة المعار لليفربول، كشف بلي قضى أكثر من عام كياخد أدوية للنعاس ففترة صعيبة عاشها مع النادي، حسب ما نقلو مقال للصحافي غيّم بلاغي على موقع «بي بي سي سبورت».",
  "وأراوخو قال: «عمري ما قلت هادشي، ولكن كنت كناكل دواء باش نعس أكثر من عام... مراتي خبات عليا الحبوب. تخيل. كانت كتقول بلي ما نقدرش ناخدهم، وكنا كنتاجرو حيت كنت كنقول بلي محتاجهم باش نعس».",
  "ووضّح بلي ما كانش فحالة مزيانة لحوالي عام، لا فدارو مع مراتو وبناتو ولا وهو كيدير اللي كيبغي، وبلي الكارت الأحمر قدام تشيلسي وهو عندو كارت أصفر كان اللحظة اللي قال فيها «كفى»: «إلا كنت فالحالة الذهنية الصحيحة، ما كتديرش تدخل بحال هادا».",
  "وحسب المقال، أراوخو وقف يلعب شهر وطلب المساعدة، واستند لإيمانو وعائلتو والمختصين، وزملاؤه كتبو ليه ومنهم بيدري، وكذلك لاعبين من كل الدوريات تقريبًا بعضهم أسماء كبيرة ما تكلموش علنًا، وقال: «أدركت بلي مانيش بوحدي. خاصنا نهضرو أكثر على هادشي كامل». وزاد بلي باه ما فهمش الموضوع فالأول ولكن دعم القرار ديالو، وبلي كيعتبر اللي دار «أحسن قرار في حياتو»: «دابا كنستمتع، كنتسمح، كنستمتع بدير اللي كنحب وبالوجود ديالي مع عائلتي».",
  "وأراوخو كيلعب مع ليفربول، اللي انضم ليه معار الصيف اللي فات، بمستويات خلات جمهور «أنفيلد» كيبغيه، وسجل هدف التعادل 2-2 قدام فياريال من بعد ما كان فريقو متأخر 0-2 ورمى راسو فالمدرجات، وزار طفلة ما شاركاتش فعناق الجمهور والنادي رتّب ليها لقاء معاه، وهي من عائلة عندها قضية على مرض السكري من النوع الأول.",
  "والمقال ذكّر بأصل اللاعب من مدينة ريفيرا على الحدود البرازيلية، وظهورو الأول مع فريق مدينتو فسن 13، وانتقالو لمونتيفيديو ف17، ولعبو فالوسط قبل ما يتحول لقلب دفاع، واختيارو فريق برشلونة ب على خيارات أخرى، وبلي لعب أكثر من 200 ماتش مع برشلونة وربح ثلاثة ألقاب فالليغا."
 ],
 "title_arq": "أراوخو: خديت أدوية للنعاس أكثر من عام... والكارت الأحمر قدام تشيلسي كان لحظة التوقف",
 "summary_arq": "رونالد أراوخو قال في مقال لغيّم بلاغي على موقع «بي بي سي سبورت» بلي قضى أكثر من عام ياخد أدوية للنعاس في فترة صعيبة مع برشلونة، وبلي مراتو خبات عليه الحبوب، وبلي الكارت الأحمر قدام تشيلسي كان اللحظة اللي قرر فيها يوقف ويطلب المساعدة، واعتبرها «أحسن قرار في حياتو».",
 "body_arq": [
  "رونالد أراوخو، مدافع برشلونة المعار لليفربول، كشف بلي قضى أكثر من عام ياخد أدوية للنعاس في فترة صعيبة عاشها مع النادي، حسب ما نقلو مقال للصحافي غيّم بلاغي على موقع «بي بي سي سبورت».",
  "وأراوخو قال: «عمري ما قلت هادشي، ولكن كنت ناكل دواء باش نعس أكثر من عام... مراتي خبات عليا الحبوب. تخيل. كانت تقول بلي ما نقدرش ناخدهم، وكنا نتجارو حيت كنت نقول بلي محتاجهم باش نعس».",
  "ووضّح بلي ما كانش في حالة مليحة لحوالي عام، لا في دارو مع مراتو وبناتو ولا وهو يدير اللي يحب، وبلي الكارت الأحمر قدام تشيلسي وهو عندو كارت أصفر كان اللحظة اللي قال فيها «كفى»: «إذا كنت في الحالة الذهنية الصحيحة، ما تديرش تدخل بحال هادا».",
  "وحسب المقال، أراوخو وقف يلعب شهر وطلب المساعدة، واستند لإيمانو وعائلتو والمختصين، وزملاؤه كتبو ليه ومنهم بيدري، وكذلك لاعبين من كل الدوريات تقريبًا بعضهم أسماء كبيرة ما تكلموش علنًا، وقال: «أدركت بلي مانيش بوحدي. خاصنا نهضرو أكثر على هادشي كامل». وزاد بلي باه ما فهمش الموضوع في الأول ولكن دعم القرار تاعو، وبلي كيعتبر اللي دار «أحسن قرار في حياتو»: «دابا نستمتع، نتبسم، نستمتع بدير اللي نحب وبالوجود تاعي مع عائلتي».",
  "وأراوخو يلعب مع ليفربول، اللي انضم ليه معار الصيف اللي فات، بمستويات خلات جمهور «أنفيلد» يحبو، وسجل هدف التعادل 2-2 قدام فياريال من بعد ما كان فريقو متأخر 0-2 ورمى راسو في المدرجات، وزار طفلة ما شاركاتش في عناق الجمهور والنادي رتّب ليها لقاء معاه، وهي من عائلة عندها قضية على مرض السكري من النوع الأول.",
  "والمقال ذكّر بأصل اللاعب من مدينة ريفيرا على الحدود البرازيلية، وظهورو الأول مع فريق مدينتو في سن 13، وانتقالو لمونتيفيديو في 17، ولعبو في الوسط قبل ما يتحول لقلب دفاع، واختيارو فريق برشلونة ب على خيارات أخرى، وبلي لعب أكثر من 200 ماتش مع برشلونة وربح ثلاثة ألقاب في الليغا."
 ],
}

d['news'].insert(0, art)
d['photos']['cn401'] = {
 "src": "photos/cn401.jpg",
 "alt": "ملعب أنفيلد في ليفربول، صورة توضيحية",
 "pos": "50% 50%",
 "who": "ملعب أنفيلد في ليفربول (صورة توضيحية)",
 "who_en": "Anfield in Liverpool (illustrative photo)",
 "who_fr": "Anfield à Liverpool (photo d’illustration)",
 "author": "FYI2023",
 "author_en": "FYI2023",
 "license": "CC0",
 "page": "https://commons.wikimedia.org/wiki/File:Anfield_stadium_in_May_2024.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
