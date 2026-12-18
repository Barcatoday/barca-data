import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "402",
 "category": "انتقالات (إشاعة)",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T10:21:00Z",
 "photo": "cn402",
 "source": "بارسا يونيفرسال (نقلًا عن «توتوسبورت» و«سبورت»)",
 "title": "برشلونة: يوفنتوس يبحث عن بدائل لبالدي... و«توتوسبورت» تذكر أيت نوري",
 "summary": "ذكر موقع «بارسا يونيفرسال» نقلًا عن «توتوسبورت» وصحيفة «سبورت» أن يوفنتوس بدأ يبحث عن بدائل للظهير أليخاندرو بالدي في السوق، وأبرزها ريان أيت نوري لاعب مانشستر سيتي، بسبب تمسك برشلونة ببيع اللاعب نهائيًا وتردده في الإعارة مع خيار الشراء.",
 "body": [
  "ذكر موقع «بارسا يونيفرسال»، نقلًا عن «توتوسبورت» وصحيفة «سبورت»، أن يوفنتوس بدأ يبحث عن بدائل في سوق الظهير الأيسر، وأبرزها ريان أيت نوري لاعب مانشستر سيتي، وذلك قبل أقل من أسبوعين من فتح سوق الانتقالات الشتوية.",
  "وأوضح التقرير أن يوفنتوس كان لوقت طويل أحد الأندية المهتمة ببالدي لأنه يبحث عن ظهير أيسر جديد، لكنه بدأ الآن يدرس ضم أيت نوري على سبيل الإعارة مع خيار الشراء في نهاية الموسم وبخفض كبير في راتب اللاعب.",
  "وبحسب التقرير، عاش بالدي موسمًا صعبًا تحت قيادة هانزي فليك وأصبح مستقبله على المدى الطويل موضع تساؤل، وكان في البداية حريصًا على البقاء والمنافسة على مركزه، لكن ما رآه حتى الآن أقنعه بالبقاء منفتحًا على احتمال الرحيل في يناير.",
  "وأشار إلى أن انتقال يوفنتوس إلى خيار آخر لا يبشر بالخير لبرشلونة، لأن النادي يحتاج إلى التخلص من بعض لاعبيه غير المرغوب فيهم، وبالدي الذي شارك قليلًا هذا الموسم أحد الخيارات القابلة للاستغناء عنها، لكن النادي يتعامل بحذر مع عملية البيع.",
  "وأضافت الصحيفة أن برشلونة يريد بيع بالدي بشكل نهائي وليس إعارته مع خيار شراء، ولهذا غيّر يوفنتوس وجهته، وأنه لن يكون مفاجئًا أن تحذو أندية إيطالية أخرى حذوه لأنها لا تملك القدرة المالية على صفقة بيع نهائي في يناير."
 ],
 "title_en": "Barcelona: Juventus look at alternatives to Balde, with Tuttosport naming Ait-Nouri",
 "summary_en": "Barca Universal, citing Tuttosport and Diario SPORT, reported that Juventus have started looking at alternatives to left-back Alejandro Balde, chiefly Manchester City's Rayan Ait-Nouri, because Barcelona insist on a permanent sale and are wary of a loan with an option to buy.",
 "body_en": [
  "Barca Universal, citing Tuttosport and Diario SPORT, reported that Juventus have started looking at alternatives in the left-back market, chiefly Manchester City's Rayan Ait-Nouri, with under two weeks to the opening of the January window.",
  "The report said Juventus had long been one of the clubs interested in Balde as they look for a new left-back, but have now begun studying a loan for Ait-Nouri with an option to buy at the end of the season and a significant salary reduction for the player.",
  "Balde has had a difficult season under Hansi Flick and his long-term future has come into question, the report said, adding that he was initially keen to stay and fight for his place but the trend so far has convinced him to remain open to a January exit.",
  "It noted that Juventus moving to another option does not bode well for Barcelona, because the club need to offload some unwanted players and Balde, who has played little this season, is one of the expendable options, though the club are handling the sale cautiously.",
  "The report said Barcelona want to sell Balde permanently rather than loan him with an option to buy, which is why Juventus have changed course, and that other Italian clubs may follow since they do not have the financial capacity for an all-cash deal in January."
 ],
 "title_fr": "Barcelone : la Juventus cherche des alternatives à Balde, Tuttosport citant Ait-Nouri",
 "summary_fr": "Barca Universal, citant Tuttosport et Diario SPORT, rapporte que la Juventus a commencé à chercher des alternatives au latéral Alejandro Balde, notamment Rayan Ait-Nouri de Manchester City, parce que le Barça exige une vente définitive et hésite sur un prêt avec option d'achat.",
 "body_fr": [
  "Barca Universal, citant Tuttosport et Diario SPORT, rapporte que la Juventus a commencé à chercher des alternatives sur le marché des latéraux gauches, notamment Rayan Ait-Nouri de Manchester City, à moins de deux semaines de l'ouverture du mercato de janvier.",
  "Le site précise que la Juventus s'intéressait depuis longtemps à Balde, à la recherche d'un nouveau latéral gauche, mais qu'elle étudie désormais un prêt d'Ait-Nouri avec option d'achat en fin de saison et une forte baisse de salaire pour le joueur.",
  "Selon le site, Balde a vécu une saison difficile sous Hansi Flick et son avenir à long terme est en question ; il souhaitait d'abord rester et se battre pour sa place, mais la tendance l'a convaincu de rester ouvert à un départ en janvier.",
  "Il note que le changement de cible de la Juventus n'augure rien de bon pour le Barça, qui doit se séparer de joueurs indésirables et pour qui Balde, peu utilisé cette saison, est l'une des options sacrifiables, le club traitant toutefois la vente avec prudence.",
  "Le site indique que le Barça veut vendre Balde définitivement plutôt que le prêter avec option d'achat, ce qui explique le changement de cap de la Juventus, et que d'autres clubs italiens pourraient suivre faute de capacité financière pour une opération cash en janvier."
 ],
 "title_arz": "برشلونة: يوفنتوس بيدور على بدائل لبالدي... و«توتوسبورت» بتذكر أيت نوري",
 "summary_arz": "موقع «بارسا يونيفرسال» نقلًا عن «توتوسبورت» وصحيفة «سبورت» قال إن يوفنتوس بدأ يدور على بدائل للظهير أليخاندرو بالدي في السوق، وأهمها ريان أيت نوري لاعب مانشستر سيتي، بسبب تمسك برشلونة ببيع اللاعب نهائي وتردده في الإعارة مع خيار الشراء.",
 "body_arz": [
  "موقع «بارسا يونيفرسال»، نقلًا عن «توتوسبورت» وصحيفة «سبورت»، قال إن يوفنتوس بدأ يدور على بدائل في سوق الظهير الشمال، وأهمها ريان أيت نوري لاعب مانشستر سيتي، وده قبل أقل من أسبوعين من فتح سوق الانتقالات الشتوية.",
  "والتقرير وضّح إن يوفنتوس كان لفترة طويلة واحد من الأندية المهتمة ببالدي لأنه بيدور على ظهير شمال جديد، بس دلوقتي بدأ يدرس ضم أيت نوري على سبيل الإعارة مع خيار الشراء آخر الموسم وبخفض كبير في راتب اللاعب.",
  "وحسب التقرير، بالدي عاش موسم صعب تحت قيادة هانزي فليك ومستقبله على المدى الطويل بقى محل تساؤل، وكان في الأول حريص يفضل وينافس على مركزه، بس اللي شافه لحد دلوقتي أقنعه يفضل منفتح على احتمال الرحيل في يناير.",
  "وأشار إن يوفنتوس لما مشي لخيار تاني مش بيبشر بخير لبرشلونة، لأن النادي محتاج يتخلص من بعض لاعيبة مش مرغوب فيهم، وبالدي اللي شارك قليل الموسم ده واحد من الخيارات اللي ممكن يتنازل عنها، بس النادي بيتعامل بحذر مع عملية البيع.",
  "والصحيفة قالت إن برشلونة عايز يبيع بالدي بشكل نهائي مش يعيره مع خيار شراء، وعلشان كده يوفنتوس غيّر وجهته، وإنه مش هيبقى مفاجأة إن أندية إيطالية تانية تعمل زيه لأنها ما عندهاش القدرة المالية على صفقة بيع نهائي في يناير."
 ],
 "title_ary": "برشلونة: يوفنتوس كيقلب على بدائل لبالدي... و«توتوسبورت» كتذكر أيت نوري",
 "summary_ary": "موقع «بارسا يونيفرسال» نقلًا على «توتوسبورت» وصحيفة «سبورت» قال بلي يوفنتوس بدا كيقلب على بدائل للظهير أليخاندرو بالدي فالسوق، وأهمها ريان أيت نوري لاعب مانشستر سيتي، حيت برشلونة متمسك يبيع اللاعب نهائي وكيتردد في الإعارة مع خيار الشراء.",
 "body_ary": [
  "موقع «بارسا يونيفرسال»، نقلًا على «توتوسبورت» وصحيفة «سبورت»، قال بلي يوفنتوس بدا كيقلب على بدائل فسوق الظهير اليسار، وأهمها ريان أيت نوري لاعب مانشستر سيتي، وهادشي قبل أقل من جوج أسابيع من فتح سوق الانتقالات الشتوية.",
  "والتقرير وضّح بلي يوفنتوس كان لفترة طويلة واحد من الأندية المهتمة ببالدي حيت كيقلب على ظهير يسار جديد، ولكن دابا بدا كيدرس يضم أيت نوري على سبيل الإعارة مع خيار الشراء فآخر الموسم وبخفض كبير فراتب اللاعب.",
  "وحسب التقرير، بالدي عاش موسم صعيب تحت قيادة هانزي فليك ومستقبلو على المدى الطويل ولّى محل تساؤل، وكان فالأول حريص يبقى وكينافس على مركزو، ولكن اللي شافو حتى دابا أقنعو يبقى منفتح على احتمال الرحيل فيناير.",
  "وأشار بلي يوفنتوس منين مشى لخيار آخر ماشي كيبشر بخير لبرشلونة، حيت النادي محتاج يتخلص من بعض اللاعبين اللي ماشي مرغوب فيهم، وبالدي اللي شارك قليل هاد الموسم واحد من الخيارات اللي ممكن يتنازل عليها، ولكن النادي كيتعامل بحذر مع عملية البيع.",
  "والجورنال قالت بلي برشلونة باغي يبيع بالدي بشكل نهائي ماشي يعيرو مع خيار شراء، وهادشي علاش يوفنتوس بدل وجهتو، وبلي ماشي غادي تكون مفاجأة إلا أندية إيطالية أخرى ديرات بحالو حيت ما عندهاش القدرة المالية على صفقة بيع نهائي فيناير."
 ],
 "title_arq": "برشلونة: يوفنتوس يقلب على بدائل لبالدي... و«توتوسبورت» تذكر أيت نوري",
 "summary_arq": "موقع «بارسا يونيفرسال» نقلًا على «توتوسبورت» وصحيفة «سبورت» قال بلي يوفنتوس بدا يقلب على بدائل للظهير أليخاندرو بالدي في السوق، وأهمها ريان أيت نوري لاعب مانشستر سيتي، حيت برشلونة متمسك يبيع اللاعب نهائي وكيتردد في الإعارة مع خيار الشراء.",
 "body_arq": [
  "موقع «بارسا يونيفرسال»، نقلًا على «توتوسبورت» وصحيفة «سبورت»، قال بلي يوفنتوس بدا يقلب على بدائل في سوق الظهير اليسار، وأهمها ريان أيت نوري لاعب مانشستر سيتي، وهادشي قبل أقل من زوج أسابيع من فتح سوق الانتقالات الشتوية.",
  "والتقرير وضّح بلي يوفنتوس كان لفترة طويلة واحد من الأندية المهتمة ببالدي حيت يقلب على ظهير يسار جديد، ولكن دابا بدا يدرس يضم أيت نوري على سبيل الإعارة مع خيار الشراء في آخر الموسم وبخفض كبير في راتب اللاعب.",
  "وحسب التقرير، بالدي عاش موسم صعيب تحت قيادة هانزي فليك ومستقبلو على المدى الطويل ولّى محل تساؤل، وكان في الأول حريص يبقى وينافس على مركزو، ولكن اللي شافو حتى دابا أقنعو يبقى منفتح على احتمال الرحيل في جانفي.",
  "وأشار بلي يوفنتوس منين مشى لخيار آخر ماشي يبشر بخير لبرشلونة، حيت النادي محتاج يتخلص من بعض اللاعبين اللي ماشي مرغوب فيهم، وبالدي اللي شارك قليل هاد الموسم واحد من الخيارات اللي ممكن يتنازل عليها، ولكن النادي يتعامل بحذر مع عملية البيع.",
  "والجورنال قالت بلي برشلونة باغي يبيع بالدي بشكل نهائي ماشي يعيرو مع خيار شراء، وهادشي علاش يوفنتوس بدل وجهتو، وبلي ماشي غادي تكون مفاجأة إذا أندية إيطالية أخرى ديرات بحالو حيت ما عندهاش القدرة المالية على صفقة بيع نهائي في جانفي."
 ],
}

d['news'].insert(0, art)
d['photos']['cn402'] = {
 "src": "photos/cn402.jpg",
 "alt": "جمهور كامب نو في مباراة، صورة توضيحية",
 "pos": "50% 50%",
 "who": "جمهور كامب نو في مباراة (صورة توضيحية)",
 "who_en": "The Camp Nou crowd at a match (illustrative photo)",
 "who_fr": "Le public du Camp Nou lors d’un match (photo d’illustration)",
 "author": "cp1983",
 "author_en": "cp1983",
 "license": "CC0",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_-_Home_Ground_of_FC_Barcelona.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
