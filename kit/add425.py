import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

a = {
 "id": "425",
 "category": "انتقالات (إشاعة)",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": now,
 "photo": "cn425",
 "source": "«مانجينغ بارسا» نقلًا عن «فيشاخيس»",
 "title": "تشيلسي يخطط لضم فيرمين لوبيز صيف 2027... و«فيشاخيس» تربط الأمر بملف كول بالمر",
 "summary": "ذكر موقع «مانجينغ بارسا» نقلًا عن «فيشاخيس» أن تشيلسي بقيادة تشابي ألونسو وضع فيرمين لوبيز هدفًا أول لسوق صيف 2027، وأن الخطوة مرتبطة باحتمال رحيل كول بالمر، في وقت يرتبط فيه اللاعب الإسباني (23 عامًا) ببرشلونة حتى يونيو 2031 ويحظى بثقة فليك دون أي عرض أو مفاوضات حتى الآن.",
 "body": [
  "ذكر موقع «مانجينغ بارسا»، نقلًا عن «فيشاخيس»، أن تشيلسي وضع لاعب وسط برشلونة فيرمين لوبيز هدفًا أول في سوق الانتقالات الصيفية 2027، وأن المدرب تشابي ألونسو يعتبره الخيار المناسب لتعزيز خط الوسط في ظل شكوك حول مستقبل كول بالمر.",
  "وأوضح أن التقرير يربط هذه الرغبة باحتمال رحيل بالمر، إذ يُقال إن ألونسو يدرس التخلي عنه بسبب ما وُصف بمشكلات انضباطية أثرت في أجواء غرفة الملابس، وأن أي بيع للإنجليزي سيمنح النادي اللندني القدرة المالية على تقديم عرض جدي لبديل.",
  "وأضاف أن ألونسو يرى في فيرمين (23 عامًا) الملف الذي يغطي احتياجاته التكتيكية: ضغط متواصل، وجري بلا توقف من منطقة إلى أخرى، ووصول متوقّت إلى منطقة الجزاء، ولمسة نهائية من مواقع متأخرة، وهي صفات يشرح بها التقرير اهتمام النادي اللندني باللاعب الأندلسي.",
  "وأشار إلى أن موقف برشلونة في هذا الملف قوي تعاقديًا، لأن عقد فيرمين يمتد حتى يونيو 2031، ولأنه يحظى بثقة كاملة من هانسي فليك، ولا يوجد ضغط رياضي يدفع النادي إلى بيعه أو التفاوض بشأنه.",
  "وذكر أن الصورة الحالية تبقى مبنية على اهتمام فقط، فلا يوجد عرض رسمي ولا رقم محدد ولا مفاوضات فعلية، وأن إدارة النادي الكتالوني غير ملزمة في هذه الحالة بالاستماع إلى أي استفسار عن لاعب تعتبره جزءًا من مشروعها على المدى الطويل، وأن خطط فليك ما زالت تقوم على إبقائه في قلب الفريق."
 ],
 "title_en": "Chelsea planning move for Fermin Lopez in summer 2027, with Fichajes linking it to the Cole Palmer situation",
 "summary_en": "Managing Barca, citing Fichajes, reported that Chelsea under Xabi Alonso have made Fermin Lopez a prime target for the summer 2027 window, with the move tied to a possible exit for Cole Palmer, while the 23-year-old Spaniard is under contract at Barcelona until June 2031 and enjoys Flick's full trust with no bid or talks so far.",
 "body_en": [
  "Managing Barca, citing Fichajes, reported that Chelsea have made Barcelona midfielder Fermin Lopez a leading target for the summer 2027 transfer window, with coach Xabi Alonso seeing him as the right option to strengthen the midfield amid uncertainty over Cole Palmer's future.",
  "It said the report ties that interest to a possible exit for Palmer, with Alonso said to be weighing moving him on over what were described as disciplinary issues affecting the dressing room, and that any sale of the England international would give the London club the financial room to make a serious bid for a replacement.",
  "It added that Alonso sees Fermin, 23, as the profile that checks every tactical box: relentless pressing, tireless box-to-box running, well-timed arrivals in the penalty area and sharp finishing from deep positions, the traits the report uses to explain the London club's monitoring of the Andalusian.",
  "It noted that Barcelona's position in the file is contractually strong, with Fermin tied to the club until June 2031 and enjoying Flick's complete trust, and with no sporting pressure pushing the club to sell or negotiate.",
  "It said the picture remains one of interest only, with no formal offer, no specific figure and no active negotiations, that the Catalan hierarchy is under no obligation to entertain inquiries for a player it considers part of its long-term project, and that Flick's plans still revolve around keeping him at the heart of the team."
 ],
 "title_fr": "Chelsea prépare une offensive pour Fermin Lopez à l'été 2027, Fichajes la liant au dossier Cole Palmer",
 "summary_fr": "Le site Managing Barca, citant Fichajes, rapporte que Chelsea, sous Xabi Alonso, a fait de Fermin Lopez une cible prioritaire pour le marché de l'été 2027, l'opération étant liée à un possible départ de Cole Palmer, alors que l'Espagnol de 23 ans est sous contrat avec Barcelone jusqu'en juin 2031 et bénéficie de la confiance totale de Flick, sans offre ni négociation à ce jour.",
 "body_fr": [
  "Le site Managing Barca, citant Fichajes, rapporte que Chelsea a fait du milieu de terrain barcelonais Fermin Lopez une cible prioritaire pour le marché des transferts de l'été 2027, l'entraîneur Xabi Alonso le considérant comme l'option adéquate pour renforcer l'entrejeu au milieu des incertitudes autour de l'avenir de Cole Palmer.",
  "Il indique que le rapport relie cet intérêt à un possible départ de Palmer, Alonso réfléchissant selon lui à le laisser partir en raison de problèmes disciplinaires qui auraient pesé sur le vestiaire, et que toute vente de l'international anglais donnerait au club londonien la marge financière nécessaire pour formuler une offre sérieuse pour un remplaçant.",
  "Il ajoute qu'Alonso voit en Fermin, 23 ans, le profil qui coche toutes les cases tactiques : pressing incessant, courses infatigables d'un rectangle à l'autre, arrivées bien timingées dans la surface et finition efficace depuis des positions reculées, les qualités que le rapport met en avant pour expliquer le suivi du club londonien.",
  "Il note que la position de Barcelone dans ce dossier est solide sur le plan contractuel, Fermin étant lié au club jusqu'en juin 2031 et bénéficiant de la confiance totale de Flick, sans pression sportive poussant le club à le vendre ou à négocier.",
  "Il précise que la situation reste celle d'un simple intérêt, sans offre formelle, sans montant précis et sans négociations actives, que la direction catalane n'a aucune obligation d'examiner des approches pour un joueur qu'elle considère comme partie de son projet à long terme, et que les plans de Flick continuent de reposer sur sa présence au cœur de l'équipe."
 ],
 "title_arz": "تشيلسي بيخطط يضم فيرمين لوبيز صيف 2027... و«فيشاخيس» بتربط الموضوع بكول بالمر",
 "summary_arz": "موقع «مانجينغ بارسا» نقلًا عن «فيشاخيس» قال إن تشيلسي بقيادة تشابي ألونسو حطّ فيرمين لوبيز هدف أول في سوق صيف 2027، وإن الخطوة مرتبطة باحتمال رحيل كول بالمر، في وقت اللاعب الإسباني (23 سنة) مرتبط ببرشلونة لحد يونيو 2031 وبيلاقي ثقة فليك من غير أي عرض أو مفاوضات لحد دلوقتي.",
 "body_arz": [
  "موقع «مانجينغ بارسا»، نقلًا عن «فيشاخيس»، قال إن تشيلسي حطّ لاعب وسط برشلونة فيرمين لوبيز هدف أول في سوق الانتقالات الصيفية 2027، وإن المدرب تشابي ألونسو شايفه الخيار المناسب لتعزيز خط الوسط في ظل شكوك حول مستقبل كول بالمر.",
  "ووضّح إن التقرير بيربط الرغبة دي بالاحتمال اللي فيه رحيل بالمر، لأن ألونسو بيدرس يتخلى عنه بسبب اللي اتوصف بمشاكل انضباطية أثرت في جو غرفة الملابس، وإن أي بيع للإنجليزي هيدّي النادي اللندني القدرة المالية إنه يقدّم عرض جدي لبديل.",
  "وزاد إن ألونسو شايف في فيرمين (23 سنة) اللاعب اللي بيغطي احتياجاته التكتيكية: ضغط متواصل، وجري ما بيقفش من منطقة للتانية، ووصول في التوقيت الصح جوه منطقة الجزاء، ولمسة نهائية من مواقع متأخرة، وهي صفات التقرير بيشرح بيها اهتمام النادي اللندني باللاعب الأندلسي.",
  "وأشار إن موقف برشلونة في الموضوع ده قوي تعاقديًا، لأن عقد فيرمين ماشي لحد يونيو 2031، ولأنه بيلاقي ثقة كاملة من هانسي فليك، ومفيش ضغط رياضي بيدفع النادي إنه يبيعه أو يتفاوض عليه.",
  "وذكر إن الصورة الحالية لسه اهتمام بس، فمفيش عرض رسمي ولا رقم محدد ولا مفاوضات فعلية، وإن إدارة النادي الكتالوني مش ملزمة في الحالة دي تسمع أي استفسار عن لاعب بتعتبره جزء من مشروعها على المدى الطويل، وإن خطط فليك لسه قايمة على إنه يفضل في قلب الفريق."
 ],
 "title_ary": "تشيلسي كيخطط يضم فيرمين لوبيز صيف 2027... و«فيشاخيس» كتربط الموضوع بكول بالمر",
 "summary_ary": "موقع «مانجينغ بارسا» نقلًا على «فيشاخيس» قال بلي تشيلسي بقيادة تشابي ألونسو دار فيرمين لوبيز هدف أول فسوق صيف 2027، وبلي الخطوة مرتبطة باحتمال رحيل كول بالمر، فوقت اللاعب الإسباني (23 عام) مرتبط ببرشلونة حتى يونيو 2031 وكيلقى ثقة فليك بلا حتى عرض ولا مفاوضات حتى دابا.",
 "body_ary": [
  "موقع «مانجينغ بارسا»، نقلًا على «فيشاخيس»، قال بلي تشيلسي دار لاعب وسط برشلونة فيرمين لوبيز هدف أول فسوق الانتقالات الصيفية 2027، وبلي المدرب تشابي ألونسو كيشوفو الخيار المناسب باش يقوّي خط الوسط فظل الشكوك على مستقبل كول بالمر.",
  "ووضّح بلي التقرير كيربط هاد الرغبة باحتمال رحيل بالمر، حيت ألونسو كيدرس يتخلى عليه بسبب اللي توصف بمشاكل انضباطية أثرات فجو غرفة الملابس، وبلي أي بيع للإنجليزي غادي يعطي النادي اللندني القدرة المالية باش يقدم عرض جدي لبديل.",
  "وزاد بلي ألونسو كيشوف في فيرمين (23 عام) اللاعب اللي كيغطي احتياجاتو التكتيكية: ضغط متواصل، وجري ما كيوقفش من منطقة لمنطقة، ووصول فالتوقيت المزيان داخل منطقة الجزاء، ولمسة نهائية من مواقع متأخرة، وهي صفات التقرير كيشرح بيها اهتمام النادي اللندني باللاعب الأندلسي.",
  "وأشار بلي موقف برشلونة فهاد الملف قوي تعاقديًا، حيت عقد فيرمين ماشي حتى يونيو 2031، وحيتو كيلقى ثقة كاملة من هانسي فليك، وما كاينش ضغط رياضي كيدفع النادي باش يبيعو ولا يتفاوض عليه.",
  "وذكر بلي الصورة الحالية باقية اهتمام بوحدو، فما كاينش عرض رسمي ولا رقم محدد ولا مفاوضات فعلية، وبلي إدارة النادي الكتالوني ماشي ملزمة فهاد الحالة تسمع أي استفسار على لاعب كتعتبرو جزء من مشروعها على المدى الطويل، وبلي خطط فليك باقية قايمة على يبقى فقلب الفريق."
 ],
 "title_arq": "تشيلسي كيخطط يضم فيرمين لوبيز صيف 2027... و«فيشاخيس» تربط الموضوع بكول بالمر",
 "summary_arq": "موقع «مانجينغ بارسا» نقلًا على «فيشاخيس» قال بلي تشيلسي بقيادة تشابي ألونسو دار فيرمين لوبيز هدف أول في سوق صيف 2027، وبلي الخطوة مرتبطة باحتمال رحيل كول بالمر، في وقت اللاعب الإسباني (23 عام) مرتبط ببرشلونة حتى يونيو 2031 وكيلقى ثقة فليك بلا حتى عرض ولا مفاوضات حتى دابا.",
 "body_arq": [
  "موقع «مانجينغ بارسا»، نقلًا على «فيشاخيس»، قال بلي تشيلسي دار لاعب وسط برشلونة فيرمين لوبيز هدف أول في سوق الانتقالات الصيفية 2027، وبلي المدرب تشابي ألونسو كيشوفو الخيار المناسب باش يقوّي خط الوسط في ظل الشكوك على مستقبل كول بالمر.",
  "ووضّح بلي التقرير يربط هذي الرغبة باحتمال رحيل بالمر، حيت ألونسو كيدرس يتخلى عليه بسبب اللي توصف بمشاكل انضباطية أثرات في جو غرفة الملابس، وبلي أي بيع للإنجليزي غادي يعطي النادي اللندني القدرة المالية باش يقدم عرض جدي لبديل.",
  "وزاد بلي ألونسو كيشوف في فيرمين (23 عام) اللاعب اللي كيغطي احتياجاتو التكتيكية: ضغط متواصل، وجري ما كيوقفش من منطقة لمنطقة، ووصول في التوقيت المزيان داخل منطقة الجزاء، ولمسة نهائية من مواقع متأخرة، وهي صفات التقرير كيشرح بيها اهتمام النادي اللندني باللاعب الأندلسي.",
  "وأشار بلي موقف برشلونة في هذا الملف قوي تعاقديًا، حيت عقد فيرمين ماشي حتى يونيو 2031، وحيتو كيلقى ثقة كاملة من هانسي فليك، وما كاينش ضغط رياضي كيدفع النادي باش يبيعو ولا يتفاوض عليه.",
  "وذكر بلي الصورة الحالية باقية اهتمام بوحدو، فما كاينش عرض رسمي ولا رقم محدد ولا مفاوضات فعلية، وبلي إدارة النادي الكتالوني ماشي ملزمة في هذي الحالة تسمع أي استفسار على لاعب كتعتبرو جزء من مشروعها على المدى الطويل، وبلي خطط فليك باقية قايمة على يبقى في قلب الفريق."
 ],
}

d['news'].insert(0, a)
d['photos']['cn425'] = {
 "src": "photos/cn425.jpg",
 "alt": "دكة بدلاء ملعب كامب نو، صورة توضيحية",
 "pos": "50% 50%",
 "who": "مقاعد بدلاء ملعب كامب نو (صورة توضيحية)",
 "who_en": "The Camp Nou dugout (illustrative photo)",
 "who_fr": "Le banc du Camp Nou (photo d'illustration)",
 "author": "Ank Kumar",
 "author_en": "Ank Kumar",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou,_FCB_(Ank_Kumar,_Infosys)_15.jpg",
}
d['updatedAt'] = now
json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first', d['news'][0]['id'])
