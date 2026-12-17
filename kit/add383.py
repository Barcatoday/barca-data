import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "383",
 "category": "انتقالات (إشاعة)",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-17T21:50:00Z",
 "photo": "cn383",
 "source": "أنفيلد إندكس (عبر ياهو سبورتس)",
 "title": "أراوخو: لينش يستبعد حسم ليفربول الصفقة في يناير ويرجّح الانتظار لخفض السعر",
 "summary": "قال الصحافي ديفيد لينش، في بودكاست «ميديا ماترز» على قناة «أنفيلد إندكس»، إنه يشك بشدة في أن يدفع ليفربول نحو إتمام صفقة دائمة لرونالد أراوخو في يناير، وإن خيار الشراء البالغ 55 مليون يورو أعلى بكثير مما سيدفعه النادي، وإن ليفربول سينتظر أطول وقت ممكن لخفض السعر.",
 "body": [
  "قال الصحافي ديفيد لينش، في حلقة من بودكاست «ميديا ماترز» على قناة «أنفيلد إندكس»، إنه يشك بشدة في أن يدفع ليفربول نحو إتمام صفقة دائمة لرونالد أراوخو في سوق يناير، بحسب ما نقله الموقع عن الحلقة.",
  "وأشار النقاش، بمشاركة ديف ديفيس، إلى تقارير بريطانية وأخرى من صحيفة «سبورت» تحدثت عن استعداد ليفربول لتقديم عرض بنحو 30 مليون يورو لضم المدافع بشكل دائم، في مقابل خيار شراء مُدرج في عقد الإعارة بقيمة 55 مليون يورو.",
  "وقال ديفيس إن ليفربول «لن يدفع ذلك المبلغ أبدًا»، وأيّده لينش في أن أي اتفاق دائم سيتطلب تنازلًا كبيرًا من برشلونة عن قيمة خيار الشراء، وقال: «قلنا دائمًا إنه سيكون أقل بكثير من هذا الرقم».",
  "وأشار ديفيس إلى أن أداء أراوخو (27 عامًا) هذا الموسم يجعل الحديث عن 30 مليون يورو مثيرًا للاهتمام، بعدما خاض 22 من 23 مباراة لليفربول في كل المسابقات، بحسب ما نقلته «سبورت» في تقرير سابق.",
  "وشرح لينش سبب شكوكه في يناير بأن تأجيل التفاوض يزيد الضغط على برشلونة لقبول سعر أدنى: «لماذا تفعل ذلك؟ أجّلها إلى أقصى حد وستحصل على سعر أقل بكثير»، مضيفًا أن ليفربول «سينتظر أطول وقت ممكن قبل أن يبرم أي اتفاق، إن كان سيبرمه أصلًا».",
  "وأضاف أن الأنباء الخارجة من برشلونة عن إمكان خفض السعر «مشجّعة لمن يريدون أن يحدث ذلك»، مع تذكير بأن الإعارة تنتهي في 30 يونيو 2027، وأن خيار الشراء بقيمة 55 مليون يورو جاء في الاتفاق الموقّع في أغسطس الماضي."
 ],
 "title_en": "Araujo: Lynch doubts Liverpool will settle a January deal and expects them to wait for a lower fee",
 "summary_en": "Liverpool journalist David Lynch said on the Anfield Index 'Media Matters' podcast that he is extremely sceptical about Liverpool pushing to complete a permanent Ronald Araujo deal in January, that the 55 million euro purchase option is far above what the club would pay, and that Liverpool will wait as long as possible to drive the fee down.",
 "body_en": [
  "Liverpool journalist David Lynch said on an episode of the Anfield Index 'Media Matters' podcast that he is extremely sceptical about Liverpool pushing to complete a permanent deal for Ronald Araujo in the January window, according to the site's report on the episode.",
  "The discussion, with Dave Davis, referred to British reports and others in Sport that Liverpool were preparing an offer of around 30 million euros to sign the defender permanently, against a purchase option in the loan deal worth 55 million euros.",
  "Davis said Liverpool are 'never going to pay that', and Lynch agreed that any permanent agreement would require Barcelona to compromise considerably on the purchase option: 'We've always said it would have to be significantly lower than that figure.'",
  "Davis said Araujo's form this season makes talk of 30 million euros intriguing, with the 27-year-old having played 22 of Liverpool's 23 games in all competitions, according to an earlier report in Sport.",
  "Lynch explained his January scepticism by saying that delaying negotiations increases the pressure on Barcelona to accept a lower fee: 'Why would you do that? Push it as late as possible and you will get a much lower fee', adding that Liverpool 'will wait as long as they possibly can before kind of striking any deal here, if they are even to do it'.",
  "He said reports from Barcelona about a possible reduction in the fee were 'encouraging for those who want it to happen', recalling that the loan runs until 30 June 2027 and that the 55 million euro option was included in the agreement signed in August."
 ],
 "title_fr": "Araujo : Lynch doute que Liverpool conclue un accord en janvier et s'attend à ce qu'il attende un prix plus bas",
 "summary_fr": "Le journaliste de Liverpool David Lynch a déclaré dans le podcast « Media Matters » d'Anfield Index qu'il est extrêmement sceptique quant à la volonté de Liverpool de conclure un transfert définitif de Ronald Araujo en janvier, que l'option d'achat de 55 millions d'euros est très au-dessus de ce que le club paierait, et que Liverpool attendra le plus longtemps possible pour faire baisser le prix.",
 "body_fr": [
  "Le journaliste de Liverpool David Lynch a déclaré dans un épisode du podcast « Media Matters » d'Anfield Index qu'il est extrêmement sceptique quant à la volonté de Liverpool de conclure un transfert définitif de Ronald Araujo lors du mercato de janvier, selon le compte rendu de l'épisode publié par le site.",
  "La discussion, avec Dave Davis, faisait référence à des informations britanniques et d'autres publiées par Sport selon lesquelles Liverpool préparait une offre d'environ 30 millions d'euros pour recruter le défenseur à titre définitif, face à une option d'achat de 55 millions d'euros inscrite dans le contrat de prêt.",
  "Davis a affirmé que Liverpool ne paieraient « jamais cela », et Lynch a convenu que tout accord définitif exigerait que Barcelone fasse un compromis considérable sur l'option d'achat : « Nous avons toujours dit que ce devrait être nettement inférieur à ce chiffre. »",
  "Davis a estimé que la forme d'Araujo cette saison rendait l'hypothèse de 30 millions d'euros intéressante, l'international uruguayen de 27 ans ayant disputé 22 des 23 matches de Liverpool toutes compétitions confondues, selon un précédent article de Sport.",
  "Lynch a expliqué son scepticisme pour janvier en soulignant que retarder les négociations accroît la pression sur Barcelone pour qu'il accepte un prix plus bas : « Pourquoi feriez-vous cela ? Repoussez au maximum et vous obtiendrez un prix bien plus bas », ajoutant que Liverpool « attendra le plus longtemps possible avant de conclure un accord, s'il le conclut un jour ».",
  "Il a jugé que les informations venues de Barcelone sur une possible réduction du prix étaient « encourageantes pour ceux qui veulent que cela arrive », en rappelant que le prêt court jusqu'au 30 juin 2027 et que l'option de 55 millions d'euros figure dans l'accord signé en août."
 ],
 "title_arz": "أراوخو: لينش بيشك في إن ليفربول يحسم الصفقة في يناير وبيتوقع الانتظار لخفض السعر",
 "summary_arz": "الصحافي ديفيد لينش قال في بودكاست «ميديا ماترز» على قناة «أنفيلد إندكس» إنه بيشك جدًا في إن ليفربول يمشي في صفقة دائمة لرونالد أراوخو في يناير، وإن خيار الشراء بـ55 مليون يورو أعلى بكتير من اللي النادي هيدفعه، وإن ليفربول هيستنى أطول وقت ممكن علشان السعر ينزل.",
 "body_arz": [
  "الصحافي ديفيد لينش قال في حلقة من بودكاست «ميديا ماترز» على قناة «أنفيلد إندكس» إنه بيشك جدًا في إن ليفربول يمشي في صفقة دائمة لرونالد أراوخو في سوق يناير، حسب ما نقله الموقع عن الحلقة.",
  "والنقاش، بمشاركة ديف ديفيس، كان بيشاور على تقارير بريطانية وتانية من صحيفة «سبورت» اتكلمت عن استعداد ليفربول يقدم عرض بحوالي 30 مليون يورو لضم المدافع بشكل دائم، في مقابل خيار شراء في عقد الإعارة بـ55 مليون يورو.",
  "وديفيس قال إن ليفربول «مش هيدفع المبلغ ده أبدًا»، ولينش وافقه إن أي اتفاق دائم هيحتاج تنازل كبير من برشلونة عن قيمة خيار الشراء، وقال: «إحنا دايمًا قلنا إنه لازم يكون أقل بكتير من الرقم ده».",
  "وديفيس أشار إن أداء أراوخو (27 سنة) الموسم ده بيخلي الكلام عن 30 مليون يورو مثير للاهتمام، بعد ما لعب 22 من 23 ماتش لليفربول في كل المسابقات، حسب ما نقلته «سبورت» في تقرير قبل كده.",
  "ولينش فسّر شكه في يناير بأن تأجيل التفاوض بيزود الضغط على برشلونة يقبل سعر أقل: «إنت هتعمل كده ليه؟ أجّلها لآخر لحظة وهتجيب سعر أقل بكتير»، وزاد إن ليفربول «هيستنى أطول وقت ممكن قبل ما يعمل أي اتفاق، لو عمل اتفاق أصلًا».",
  "وزاد إن الأخبار اللي طالعة من برشلونة عن إمكان خفض السعر «مشجعة للناس اللي عايزين ده يحصل»، مع تذكير إن الإعارة بتنتهي في 30 يونيو 2027، وإن خيار الشراء بـ55 مليون يورو جه في الاتفاق اللي اتوقّع في أغسطس اللي فات."
 ],
 "title_ary": "أراوخو: لينش كيشك فأن ليفربول يحسم الصفقة فيناير وكيتوقع الانتظار باش ينزل السعر",
 "summary_ary": "الصحافي ديفيد لينش قال فبودكاست «ميديا ماترز» على قناة «أنفيلد إندكس» بلي كيشك بزاف فأن ليفربول يمشي فصفقة دائمة لرونالد أراوخو فيناير، وبلي خيار الشراء ب55 مليون يورو أعلى بزاف من اللي غادي يخلص النادي، وبلي ليفربول غادي يتسنى أطول وقت ممكن باش ينزل السعر.",
 "body_ary": [
  "الصحافي ديفيد لينش قال فحلقة من بودكاست «ميديا ماترز» على قناة «أنفيلد إندكس» بلي كيشك بزاف فأن ليفربول يمشي فصفقة دائمة لرونالد أراوخو فسوق يناير، حسب ما نقلو الموقع على الحلقة.",
  "والنقاش، بمشاركة ديف ديفيس، كان كيشير على تقارير بريطانية وأخرى من صحيفة «سبورت» تكلمت على استعداد ليفربول يقدم عرض بحوالي 30 مليون يورو باش يضم المدافع بشكل دائم، مقابل خيار شراء فعقد الإعارة ب55 مليون يورو.",
  "وديفيس قال بلي ليفربول «عمرهم ما غادي يخلصو هادشي»، ولينش وافقو بلي أي اتفاق دائم غادي يحتاج تنازل كبير من برشلونة على قيمة خيار الشراء، وقال: «حنا ديما قلنا بلي خاصو يكون أقل بزاف من هاد الرقم».",
  "وديفيس أشار بلي أداء أراوخو (27 عام) هاد الموسم كيخلي الكلام على 30 مليون يورو مثير للاهتمام، من بعد ما لعب 22 من 23 ماتش لليفربول فكل المسابقات، حسب ما نقلاتو «سبورت» فتقرير سابق.",
  "ولينش شرح شكو فيناير بلي تأخير التفاوض كيزيد الضغط على برشلونة باش يقبل سعر أقل: «علاش غادي دير هادشي؟ خليها لآخر لحظة وغادي تجيب سعر أقل بزاف»، وزاد بلي ليفربول «غادي يتسنى أطول وقت ممكن قبل ما يدير أي اتفاق، إلا كان غادي يديرو».",
  "وزاد بلي الأخبار اللي خارجة من برشلونة على إمكان خفض السعر «مشجعة للناس اللي باغيين هادشي يوقع»، مع تذكير بلي الإعارة كتنتهي ف30 يونيو 2027، وبلي خيار الشراء ب55 مليون يورو جا فال اتفاق اللي توقّع فغشت اللي فات."
 ],
 "title_arq": "أراوخو: لينش يشك بلي ليفربول يحسم الصفقة في جانفي وكيتوقع الانتظار باش ينقص السعر",
 "summary_arq": "الصحافي ديفيد لينش قال في بودكاست «ميديا ماترز» على قناة «أنفيلد إندكس» بلي يشك بزاف بلي ليفربول يمشي في صفقة دائمة لرونالد أراوخو في جانفي، وبلي خيار الشراء ب55 مليون يورو أعلى بزاف من اللي غادي يخلص النادي، وبلي ليفربول غادي يستنى أطول وقت ممكن باش ينقص السعر.",
 "body_arq": [
  "الصحافي ديفيد لينش قال في حلقة من بودكاست «ميديا ماترز» على قناة «أنفيلد إندكس» بلي يشك بزاف بلي ليفربول يمشي في صفقة دائمة لرونالد أراوخو في سوق جانفي، حسب ما نقلو الموقع على الحلقة.",
  "والنقاش، بمشاركة ديف ديفيس، كان يشير على تقارير بريطانية وواحدة أخرى من صحيفة «سبورت» تكلمت على استعداد ليفربول يقدم عرض بحوالي 30 مليون يورو باش يضم المدافع بشكل دائم، مقابل خيار شراء في عقد الإعارة ب55 مليون يورو.",
  "وديفيس قال بلي ليفربول «عمرو ما غادي يخلصو هادشي»، ولينش وافقو بلي أي اتفاق دائم غادي يحتاج تنازل كبير من برشلونة على قيمة خيار الشراء، وقال: «حنا ديما قلنا بلي لازم يكون أقل بزاف من هاد الرقم».",
  "وديفيس أشار بلي أداء أراوخو (27 سنة) هاد الموسم يخلي الكلام على 30 مليون يورو مثير للاهتمام، من بعد ما لعب 22 من 23 ماتش لليفربول في كل المسابقات، حسب ما نقلاتو «سبورت» في تقرير سابق.",
  "ولينش شرح شكو في جانفي بلي تأخير التفاوض يزيد الضغط على برشلونة باش يقبل سعر أقل: «علاش غادي دير هادشي؟ خليها لآخر لحظة وغادي تجيب سعر أقل بزاف»، وزاد بلي ليفربول «غادي يستنى أطول وقت ممكن قبل ما يدير أي اتفاق، إذا كان غادي يديرو».",
  "وزاد بلي الأخبار اللي خارجة من برشلونة على إمكان تنقيص السعر «مشجعة للناس اللي حابين هادشي يوقع»، مع تذكير بلي الإعارة تنتهي في 30 جوان 2027، وبلي خيار الشراء ب55 مليون يورو جا في الاتفاق اللي توقّع في أوت اللي فات."
 ],
}

d['news'].insert(0, art)
d['photos']['cn383'] = {
 "src": "photos/cn383.jpg",
 "alt": "مدرجات «الكوب» في ملعب أنفيلد، صورة توضيحية",
 "pos": "50% 50%",
 "who": "مدرجات «الكوب» في ملعب أنفيلد، صورة توضيحية",
 "who_en": "The Kop stand at Anfield (illustrative photo)",
 "who_fr": "La tribune du Kop à Anfield (photo d’illustration)",
 "author": "Mike Pennington",
 "author_en": "Mike Pennington",
 "license": "CC BY-SA 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:The_Kop_at_Anfield_Stadium,_Liverpool_-_geograph.org.uk_-_5885064.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
