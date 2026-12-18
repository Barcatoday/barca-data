import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

a = {
 "id": "426",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": now,
 "photo": "cn426",
 "source": "«بارسا يونيفيرسال» نقلًا عن «بي بي سي» و«سبورت»",
 "title": "أراوخو عن رحلته مع الضغط النفسي: «لا حرج في الاعتراف بذلك»",
 "summary": "قال رونالد أراوخو، المعار إلى ليفربول، في مقابلة مع «بي بي سي» نقلتها «سبورت»، إنه توقف عن اللعب أكثر من شهر بعد طرده أمام تشيلسي وطلب مساعدة نفسية اعتمادًا على إيمانه وعائلته والمختصين، وكشف أنه تناول أدوية للنوم أكثر من عام، مؤكدًا أنه يعيش كرة القدم من جديد.",
 "body": [
  "قال رونالد أراوخو، مدافع برشلونة المعار إلى ليفربول، إنه وصل إلى لحظة قال فيها «كفى» بعد طرده في مباراة دوري أبطال أوروبا أمام تشيلسي على ملعب ستامفورد بريدج، وإنه توقف عن اللعب أكثر من شهر وطلب مساعدة نفسية اعتمد فيها على إيمانه وعائلته والمختصين، في مقابلة مع «بي بي سي» نقلتها صحيفة «سبورت».",
  "وأضاف أراوخو، وفق ما نقله موقع «بارسا يونيفيرسال»، أن ما أثّر فيه خلال فترة إعادة الاتصال بنفسه كان رد فعل عالم كرة القدم، إذ وقف لاعبون في أندية أوروبية كبرى إلى جانبه علنًا: «رأيت شخصيات مهمة في كرة القدم تتخذ موقفًا لم يتخذوه من قبل، خصوصًا ليس علنًا. أدركت أنني لست وحدي في هذا الألم. علينا أن نتحدث أكثر عن كل هذا، ولا حرج في الاعتراف به».",
  "وكشف المدافع الأوروغواياني أنه لجأ إلى أدوية النوم: «لم أقل هذا من قبل، لكنني كنت أتناول دواءً يساعدني على النوم لأكثر من عام. كانت زوجتي حتى تخفي عني الحبوب. تخيل ذلك»، وأضاف أنها كانت تقول له إنه لا يمكنه أخذها، وأن الخلاف بينهما كان يدور حول جملته: «أحتاجها لأنام».",
  "وتحدث أراوخو عن عائلته باعتبارها شبكة الدعم الأولى: «كانوا سندي منذ سن مبكرة، وعادوا كذلك حين احتجتهم أكثر من أي وقت»، مشيرًا إلى أنهم دعموه ماليًا حين انتقل إلى العاصمة الأوروغوايانية في سن صغيرة، وأنهم منحوه «دفعة لم يكن ليستطيع منحها لنفسه».",
  "وقال إن زوجته وبناته كنّ أساسًا في العودة إلى مستواه، لأنه كان يمر بفترة لا يشعر فيها بالراحة في بيته: «كانت هناك فترة لم أكن أشعر فيها بالراحة في المنزل لأنني كنت أحتفظ بكل شيء داخلي»، قبل أن يخلص إلى أنه «يستمتع بكرة القدم من جديد، ويبتسم، ويستمتع بما يحبه، وبوقته مع عائلته».",
  "وكان أراوخو قد انتقل إلى ليفربول في صيف 2026 في إعارة مفاجئة، وأصبح أساسيًا في مركز الظهير الأيمن تحت قيادة أندوني إيراولا، وسط حديث بين الناديين عن انتقال نهائي في الصيف، إذ يملك ليفربول خيار شراء بـ55 مليون يورو يحاول النادي الإنجليزي تخفيضه."
 ],
 "title_en": "Araujo on his mental health journey: 'There is nothing wrong with acknowledging it'",
 "summary_en": "Ronald Araujo, on loan at Liverpool, told the BBC in an interview relayed by SPORT that he stopped playing for more than a month after his red card against Chelsea and sought psychological help through faith, family and professionals, revealing he took sleeping medication for more than a year and saying he is enjoying football again.",
 "body_en": [
  "Ronald Araujo, the Barcelona defender on loan at Liverpool, said he reached a point where he had to say 'enough' after his red card in a Champions League match against Chelsea at Stamford Bridge, that he stopped playing for more than a month and sought psychological help, relying on his faith, his family and professionals, in an interview with the BBC relayed by SPORT.",
  "Araujo added, as reported by Barca Universal, that what struck him during his period of reconnecting with himself was the reaction from across football, with players at some of Europe's biggest clubs publicly standing by him: 'I saw important figures in football take a stand when they had never done so before, especially not publicly. I realised that I was not alone in this suffering. We need to talk more about all of this. There is nothing wrong with acknowledging it.'",
  "The Uruguayan disclosed that he resorted to sleeping pills: 'I had never said this before, but I was taking medication to help me sleep for more than a year. My wife would even hide the pills from me. Imagine that,' adding that she would tell him he could not take them and that they would argue because he would say: 'I need them to sleep.'",
  "Araujo described his family as his first support system: 'They were my support system from a young age, and they became that again when I needed them most,' recalling that they backed him financially when he moved to the Uruguayan capital as a youngster and that they gave him 'that push I would never have been able to give myself'.",
  "He said his wife and daughters were central to him rediscovering his level, having gone through a period when he did not feel comfortable at home: 'There was a period when I didn't feel good at home because I kept everything bottled up inside,' before concluding that he is now 'enjoying football again, smiling, enjoying what I am passionate about, and enjoying time with my family'.",
  "Araujo joined Liverpool on a surprise loan in the summer of 2026 and has become a regular at right-back under Andoni Iraola, with the two clubs discussing a permanent move in the summer, as Liverpool hold a 55 million euro purchase option the English club are trying to lower."
 ],
 "title_fr": "Araujo sur son parcours psychologique : « Il n'y a rien de mal à le reconnaître »",
 "summary_fr": "Ronald Araujo, prêté à Liverpool, a déclaré à la BBC dans un entretien relayé par SPORT qu'il avait arrêté de jouer plus d'un mois après son carton rouge contre Chelsea et cherché une aide psychologique grâce à sa foi, sa famille et des professionnels, révélant avoir pris des somnifères pendant plus d'un an et affirmant qu'il prend de nouveau du plaisir à jouer.",
 "body_fr": [
  "Ronald Araujo, le défenseur de Barcelone prêté à Liverpool, a raconté être arrivé à un point où il a dû dire « stop » après son carton rouge lors d'un match de Ligue des champions contre Chelsea à Stamford Bridge, qu'il avait alors arrêté de jouer plus d'un mois et cherché une aide psychologique en s'appuyant sur sa foi, sa famille et des professionnels, dans un entretien accordé à la BBC et relayé par SPORT.",
  "Araujo a ajouté, selon le site Barca Universal, que ce qui l'avait marqué pendant cette période de reconnexion avec lui-même était la réaction du monde du football, des joueurs de grands clubs européens prenant publiquement sa défense : « J'ai vu des figures importantes du football prendre position alors qu'elles ne l'avaient jamais fait, surtout pas publiquement. J'ai réalisé que je n'étais pas seul dans cette souffrance. Nous devons parler davantage de tout cela. Il n'y a rien de mal à le reconnaître. »",
  "L'Uruguayen a révélé avoir eu recours à des somnifères : « Je ne l'avais jamais dit, mais je prenais un médicament pour m'aider à dormir depuis plus d'un an. Ma femme cachait même les cachets. Imaginez », ajoutant qu'elle lui disait qu'il ne pouvait pas les prendre et qu'ils se disputaient parce qu'il répondait : « J'en ai besoin pour dormir. »",
  "Araujo a décrit sa famille comme son premier soutien : « Ils ont été mon système de soutien dès mon plus jeune âge, et ils l'ont redevenu quand j'en ai eu le plus besoin », rappelant qu'ils l'avaient aidé financièrement lorsqu'il est parti adolescent dans la capitale uruguayenne et qu'ils lui avaient donné « cette impulsion que je n'aurais jamais pu me donner ».",
  "Il a expliqué que sa femme et ses filles avaient été essentielles pour retrouver son niveau, après une période où il ne se sentait pas bien chez lui : « Il y a eu une période où je ne me sentais pas bien à la maison parce que je gardais tout à l'intérieur », avant de conclure qu'il prenait de nouveau « du plaisir à jouer, à sourire, à faire ce qui me passionne et à passer du temps avec ma famille ».",
  "Araujo a rejoint Liverpool en prêt surprise à l'été 2026 et s'est imposé au poste de latéral droit sous Andoni Iraola, alors que les deux clubs discutent d'un transfert définitif l'été prochain, Liverpool disposant d'une option d'achat de 55 millions d'euros que le club anglais cherche à réduire."
 ],
 "title_arz": "أراوخو عن رحلته مع الضغط النفسي: «مفيش حاجة غلط إنك تعترف بكده»",
 "summary_arz": "رونالد أراوخو، المعار لليفربول، قال في مقابلة مع «بي بي سي» نقلتها «سبورت» إنه وقف يلعب أكتر من شهر بعد طرده قدام تشيلسي وطلب مساعدة نفسية اعتمادًا على إيمانه وعيلته والمختصين، وكشف إنه خد أدوية للنوم أكتر من سنة، وأكد إنه بيرجع يستمتع بالكورة.",
 "body_arz": [
  "رونالد أراوخو، مدافع برشلونة المعار لليفربول، قال إنه وصل للحظة قال فيها «كفاية» بعد طرده في ماتش دوري أبطال أوروبا قدام تشيلسي على ملعب ستامفورد بريدج، وإنه وقف يلعب أكتر من شهر وطلب مساعدة نفسية اعتمد فيها على إيمانه وعيلته والمختصين، في مقابلة مع «بي بي سي» نقلتها صحيفة «سبورت».",
  "وأراوخو، على ما نقله موقع «بارسا يونيفيرسال»، زاد إن اللي أثّر فيه في فترة رجوعه لنفسه هو رد فعل عالم الكورة، لما لاعبين في أندية أوروبية كبيرة وقفوا جنبه علنًا: «شفت شخصيات مهمة في الكورة تاخد موقف ما خدوهوش قبل كده، خصوصًا مش علنًا. عرفت إنني مش لوحدي في الألم ده. لازم نتكلم أكتر عن كل ده، ومفيش حاجة غلط إنك تعترف بكده».",
  "وكشف المدافع الأوروغواياني إنه لجأ لأدوية النوم: «عمري ما قلت ده قبل كده، بس كنت باخد دوا بيساعدني أنام أكتر من سنة. مراتي كانت حتى بتخبي عني الحبوب. تخيّل كده»، وزاد إنها كانت بتقوله إنه ما ينفعش ياخدها، وإن الخلاف بينهم كان بيدور حول جملته: «محتاجها عشان أنام».",
  "وأراوخو اتكلم عن عيلته كشبكة الدعم الأولى: «كانوا سندي من وأنا صغير، ورجعوا كده لما احتجتهم أكتر من أي وقت»، مشيرًا إنهم دعموه ماليًا لما انتقل للعاصمة الأوروغوايانية وهو صغير، وإنهم إدوله «دفعة ما كانش هيعرف يدّيها لنفسه».",
  "وقال إن مراته وبناته كانوا أساس رجوعه لمستواه، لأنه كان بيعدي بفترة ما كانش مرتاح فيها في بيته: «كانت فيه فترة ما كنتش مرتاح في البيت لأني كنت بحتفظ بكل حاجة جوايا»، وبعدها خلص إنه «بيرجع يستمتع بالكورة، وبيبتسم، وبيستمتع باللي بيحبه، وبوقته مع عيلته».",
  "وأراوخو كان انتقل لليفربول صيف 2026 في إعارة مفاجئة، وبقى أساسي في مركز الظهير الأيمن تحت قيادة أندوني إيراولا، وفي كلام بين الناديين عن انتقال نهائي الصيف، لأن ليفربول عنده خيار شراء بـ55 مليون يورو والنادي الإنجليزي بيحاول يخفّضه."
 ],
 "title_ary": "أراوخو على رحلتو مع الضغط النفسي: «ما كاين حتى مشكل إلا تعترف بهادشي»",
 "summary_ary": "رونالد أراوخو، المعار لليفربول، قال فمقابلة مع «بي بي سي» نقلاتها «سبورت» بلي وقف يلعب أكثر من شهر من بعد الطرد ديالو قدام تشيلسي وطلب مساعدة نفسية اعتمادًا على إيمانو وعائلتو والمختصين، وكشف بلي خدا دوا للنعاس أكثر من عام، وأكد بلي رجع كيستمتع بالكورة.",
 "body_ary": [
  "رونالد أراوخو، مدافع برشلونة المعار لليفربول، قال بلي وصل للحظة قال فيها «كافي» من بعد الطرد ديالو فماتش دوري أبطال أوروبا قدام تشيلسي فملعب ستامفورد بريدج، وبلي وقف يلعب أكثر من شهر وطلب مساعدة نفسية اعتمد فيها على إيمانو وعائلتو والمختصين، فمقابلة مع «بي بي سي» نقلاتها جريدة «سبورت».",
  "وأراوخو، على ما نقل موقع «بارسا يونيفيرسال»، زاد بلي اللي أثر فيه ففترة رجوعو لراسو هو رد فعل عالم الكورة، ملي لاعبين فأندية أوروبية كبيرة وقفو حداه علنًا: «شفت شخصيات مهمة فالكورة كتاخد موقف ما خدوهش قبل هادشي، بالأخص ماشي علنًا. عرفت بلي أنا ماشي بوحدي فهاد الألم. خاصنا نهضرو أكثر على هادشي كامل، وما كاين حتى مشكل إلا تعترف بهادشي».",
  "وكشف المدافع الأوروغواياني بلي لجأ لدوا النعاس: «عمري ما قلت هادشي قبل، ولكن كنت كناكل دوا كيعاوني نعس أكثر من عام. مراتي كانت حتى كتخبي عليا الحبات. تخيل هادشي»، وزاد بلي كانت كتقولو ما ينفعش ياخدهم، وبلي الخلاف بيناتهم كان كيدور على جملتو: «محتاجهم باش نعس».",
  "وأراوخو هضر على عائلتو كشبكة الدعم الأولى: «كانو سندي من وأنا صغير، ورجعو هكاك ملي احتجتهم أكثر من أي وقت»، مشير بلي دعمروه ماليًا ملي انتقل للعاصمة الأوروغوايانية وهو صغير، وبلي عطاوه «دفعة ما كانش غادي يعرف يعطيها لراسو».",
  "وقال بلي مراتو وبناتو كانو أساس رجوعو لمستواه، حيت كان كيدوز بفترة ما كانش مرتاح فيها فدارو: «كانت كاينة فترة ما كنتش مرتاح فالدار حيت كنت كنحتفظ بكلشي فداخلي»، ومن بعد خلص بلي «رجع كيستمتع بالكورة، وكيتبسم، وكيستمتع باللي كيحب، وبوقتو مع عائلتو».",
  "وأراوخو كان انتقل لليفربول صيف 2026 فإعارة مفاجئة، وبقى أساسي فمركز الظهير الأيمن تحت قيادة أندوني إيراولا، وفكاين هضرة بين الناديين على انتقال نهائي فالصيف، حيت ليفربول عندو خيار شراء بـ55 مليون يورو والنادي الإنجليزي كيحاول ينقصو."
 ],
 "title_arq": "أراوخو على رحلتو مع الضغط النفسي: «ما كاين حتى مشكل إلا تعترف بهادشي»",
 "summary_arq": "رونالد أراوخو، المعار لليفربول، قال في مقابلة مع «بي بي سي» نقلاتها «سبورت» بلي حبس يلعب أكثر من شهر من بعد الطرد تاعو قدام تشيلسي وطلب مساعدة نفسية اعتمادًا على إيمانو وعائلتو والمختصين، وكشف بلي خدا دوا للنعاس أكثر من عام، وأكد بلي رجع يستمتع بالكورة.",
 "body_arq": [
  "رونالد أراوخو، مدافع برشلونة المعار لليفربول، قال بلي وصل للحظة قال فيها «كافي» من بعد الطرد تاعو في ماتش دوري أبطال أوروبا قدام تشيلسي في ملعب ستامفورد بريدج، وبلي حبس يلعب أكثر من شهر وطلب مساعدة نفسية اعتمد فيها على إيمانو وعائلتو والمختصين، في مقابلة مع «بي بي سي» نقلاتها جريدة «سبورت».",
  "وأراوخو، على ما نقل موقع «بارسا يونيفيرسال»، زاد بلي اللي أثر فيه في فترة رجوعو لراسو هو رد فعل عالم الكورة، ملي لاعبين في أندية أوروبية كبيرة وقفو حداه علنًا: «شفت شخصيات مهمة في الكورة تاخد موقف ما خدوهش قبل هادشي، بالأخص ماشي علنًا. عرفت بلي أنا ماشي بوحدي في هذا الألم. خاصنا نهضرو أكثر على هادشي كامل، وما كاين حتى مشكل إلا تعترف بهادشي».",
  "وكشف المدافع الأوروغواياني بلي لجأ لدوا النعاس: «عمري ما قلت هادشي قبل، ولكن كنت ناكل دوا يعاوني نعس أكثر من عام. مراتي كانت حتى تخبي عليا الحبات. تخيل هادشي»، وزاد بلي كانت تقولو ما ينفعش ياخدهم، وبلي الخلاف بيناتهم كان يدور على جملتو: «محتاجهم باش نعس».",
  "وأراوخو هضر على عائلتو كشبكة الدعم الأولى: «كانو سندي من وأنا صغير، ورجعو هكاك ملي احتجتهم أكثر من أي وقت»، مشير بلي دعمروه ماليًا ملي انتقل للعاصمة الأوروغوايانية وهو صغير، وبلي عطاوه «دفعة ما كانش غادي يعرف يعطيها لراسو».",
  "وقال بلي مراتو وبناتو كانو أساس رجوعو لمستواه، حيت كان يدوز بفترة ما كانش مرتاح فيها في دارو: «كانت كاينة فترة ما كنتش مرتاح في الدار حيت كنت نحتفظ بكلشي في داخلي»، ومن بعد خلص بلي «رجع يستمتع بالكورة، ويتبسم، ويستمتع باللي يحب، وبوقتو مع عائلتو».",
  "وأراوخو كان انتقل لليفربول صيف 2026 في إعارة مفاجئة، وبقى أساسي في مركز الظهير الأيمن تحت قيادة أندوني إيراولا، وفكاين هضرة بين الناديين على انتقال نهائي في الصيف، حيت ليفربول عندو خيار شراء بـ55 مليون يورو والنادي الإنجليزي يحاول ينقصو."
 ],
}

d['news'].insert(0, a)
d['photos']['cn426'] = {
 "src": "photos/cn426.jpg",
 "alt": "لاعبو منتخب أوروغواي قبل مباراة أمام بنما في يونيو 2022، صورة توضيحية",
 "pos": "50% 35%",
 "who": "لاعبو منتخب أوروغواي في مباراة أمام بنما في يونيو 2022 (صورة توضيحية)",
 "who_en": "Uruguay players at a match against Panama in June 2022 (illustrative photo)",
 "who_fr": "Les joueurs de l'Uruguay lors d'un match contre le Panama en juin 2022 (photo d'illustration)",
 "author": "jikatu",
 "author_en": "jikatu",
 "license": "CC BY-SA 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:URUGUAY_5_%E2%80%93_PANAM%C3%81_0_-_220611-7104-jikatu.jpg",
}
d['updatedAt'] = now
json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first', d['news'][0]['id'])
