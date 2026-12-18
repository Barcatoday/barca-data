import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "416",
 "category": "انتقالات (إشاعة)",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T14:30:50Z",
 "photo": "cn416",
 "source": "«فيشاخيس» نقلًا عن «مانجينغ بارسا»",
 "title": "برشلونة: إستيفاو على رادار النادي لصيف 2027... ودقائقه القليلة في تشيلسي تفتح الباب",
 "summary": "ذكر موقع «مانجينغ بارسا» نقلًا عن «فيشاخيس» أن برشلونة يفكر بجدية في التحرك لضم إستيفاو، جناح تشيلسي البرازيلي (19 عامًا)، في صيف 2027، وأن الإدارة الرياضية تتابع دقائقه القليلة مع الفريق اللندني (417 دقيقة في 14 مباراة) باعتبارها فرصة محتملة، وأن ضم جناح آخر سيسمح لهانزي فليك باستخدام رافينيا أكثر في قلب الهجوم.",
 "body": [
  "ذكر موقع «مانجينغ بارسا»، نقلًا عن «فيشاخيس»، أن برشلونة يخطط لتعزيزات هجومية في صيف 2027، وأن هانزي فليك يريد إضافة تهديد طبيعي آخر على الجناح، وأن النادي يفكر بجدية في التحرك لضم البرازيلي إستيفاو (19 عامًا).",
  "وأوضح أن الالتزامات المالية الكبيرة محفوظة للصيف وليس لسوق يناير، وأن الإدارة الرياضية تتابع عن قرب المواهب الكبيرة التي تعاني قلة الدقائق في أنديتها، وأن إستيفاو منذ انضمامه إلى تشيلسي لم يثبّت مكانًا أساسيًا تحت قيادة تشافي ألونسو، إذ جمع 417 دقيقة في 14 مباراة رسمية في موسم 2026-2027 وسجل هدفين.",
  "وأضاف أن إدارة برشلونة ترى في وضع اللاعب الحالي فرصة لتعزيز هجوم فليك على المدى القصير والطويل، وأن التعاقد مع جناح متخصص آخر سيمنح المدرب الألماني مرونة أكبر لاستخدام رافينيا بشكل أكثر انتظامًا في قلب الهجوم من دون فقدان القوة أو التوازن على الأطراف.",
  "وأشار إلى أن انتزاع إستيفاو من تشيلسي مهمة صعبة، لكن قد يكون هناك منفذ بسيط في لندن إذا قبل ألونسو ببيع اللاعب الصيف المقبل، وأن مبلغًا كبيرًا يسمح للنادي اللندني بإعادة الاستثمار في الفريق قد يفتح باب المفاوضات، وأن برشلونة سيواصل متابعة دقائق اللاعب في الدوري الإنجليزي قبل الصيف."
 ],
 "title_en": "Barcelona: Estevao on the club's radar for summer 2027, with his few minutes at Chelsea opening a door",
 "summary_en": "Managing Barca, citing Fichajes, reported that Barcelona are seriously considering a move for Chelsea's 19-year-old Brazil winger Estevao in summer 2027, that the sporting department see his limited minutes in London (417 across 14 games) as a possible opening, and that another winger would let Hansi Flick use Raphinha more often through the middle.",
 "body_en": [
  "Managing Barca, citing Fichajes, reported that Barcelona are planning attacking reinforcements for summer 2027, that Hansi Flick wants another natural wide threat, and that the club are seriously considering a move for the 19-year-old Brazilian Estevao.",
  "It said major financial commitments are reserved for the summer rather than the January market, that the sporting department are monitoring top prospects short of minutes elsewhere, and that since joining Chelsea Estevao has not nailed down a starting place under Xabi Alonso, gathering 417 minutes across 14 official appearances in 2026-27 with two goals.",
  "It added that Barcelona's hierarchy see his current situation as a chance to strengthen Flick's attack in the short and long term, and that another specialist winger would give the German coach more flexibility to use Raphinha consistently through the middle without losing firepower or balance out wide.",
  "It noted that prising Estevao from Chelsea will be difficult, but that a slight opening could appear in London if Alonso sanctions a sale next summer, and that a sizeable fee allowing Chelsea to reinvest could open negotiations, with Barcelona set to keep monitoring his Premier League minutes before the summer."
 ],
 "title_fr": "Barcelone : Estevao sur les radars pour l'été 2027, ses rares minutes à Chelsea ouvrant une porte",
 "summary_fr": "Le site Managing Barca, citant Fichajes, rapporte que Barcelone envisage sérieusement de recruter Estevao, l'ailier brésilien de 19 ans de Chelsea, à l'été 2027, que la direction sportive voit son temps de jeu limité à Londres (417 minutes en 14 matches) comme une ouverture possible, et qu'un ailier supplémentaire permettrait à Hansi Flick d'utiliser Raphinha plus souvent dans l'axe.",
 "body_fr": [
  "Le site Managing Barca, citant Fichajes, rapporte que Barcelone prépare des renforts offensifs pour l'été 2027, que Hansi Flick veut une menace supplémentaire sur l'aile, et que le club envisage sérieusement de recruter le Brésilien Estevao, 19 ans.",
  "Il indique que les grands engagements financiers sont réservés à l'été et non au mercato de janvier, que la direction sportive suit de près les grands espoirs manquant de temps de jeu ailleurs, et que depuis son arrivée à Chelsea, Estevao ne s'est pas imposé comme titulaire sous Xabi Alonso, totalisant 417 minutes en 14 matches officiels lors de la saison 2026-2027 pour deux buts.",
  "Il ajoute que la direction barcelonaise voit dans sa situation actuelle une occasion de renforcer l'attaque de Flick à court et long terme, et qu'un ailier supplémentaire donnerait à l'entraîneur allemand plus de flexibilité pour utiliser Raphinha régulièrement dans l'axe sans perdre de puissance ni d'équilibre sur les ailes.",
  "Il note qu'arracher Estevao à Chelsea sera difficile, mais qu'une légère ouverture pourrait apparaître à Londres si Alonso accepte une vente l'été prochain, et qu'un montant important permettant à Chelsea de réinvestir pourrait ouvrir les négociations, Barcelone comptant continuer à suivre ses minutes en Premier League avant l'été."
 ],
 "title_arz": "برشلونة: إستيفاو على رادار النادي لصيف 2027... ودقايقه القليلة في تشيلسي بتفتح الباب",
 "summary_arz": "موقع «مانجينغ بارسا» نقلًا عن «فيشاخيس» قال إن برشلونة بيفكر بجدية يتحرك يضم إستيفاو، جناح تشيلسي البرازيلي (19 سنة)، في صيف 2027، وإن الإدارة الرياضية بتتابع دقايقه القليلة مع الفريق اللندني (417 دقيقة في 14 ماتش) وبتعتبرها فرصة محتملة، وإن ضم جناح تاني هيدي لهانزي فليك مرونة يستخدم رافينيا أكتر في قلب الهجوم.",
 "body_arz": [
  "موقع «مانجينغ بارسا»، نقلًا عن «فيشاخيس»، قال إن برشلونة بيخطط لتعزيزات هجومية في صيف 2027، وإن هانزي فليك عايز يضيف تهديد طبيعي تاني على الجناح، وإن النادي بيفكر بجدية يتحرك يضم البرازيلي إستيفاو (19 سنة).",
  "ووضّح إن الالتزامات المالية الكبيرة محفوظة للصيف مش لسوق يناير، وإن الإدارة الرياضية بتتابع قريب المواهب الكبيرة اللي بتعاني قلة الدقايق في أنديتها، وإن إستيفاو من ساعة ما انضم لتشيلسي ما ثبّتش مكان أساسي تحت قيادة تشافي ألونسو، وجمع 417 دقيقة في 14 ماتش رسمي في موسم 2026-2027 وسجل هدفين.",
  "وزاد إن إدارة برشلونة شايفة في وضع اللاعب الحالي فرصة لتعزيز هجوم فليك على المدى القصير والطويل، وإن التعاقد مع جناح متخصص تاني هيدي المدرب الألماني مرونة أكبر يستخدم رافينيا بشكل منتظم أكتر في قلب الهجوم من غير ما يخسر القوة أو التوازن على الأطراف.",
  "وأشار إن انتزاع إستيفاو من تشيلسي مهمة صعبة، بس ممكن يكون فيه منفذ بسيط في لندن لو ألونسو قبل يبيع اللاعب الصيف الجاي، وإن مبلغ كبير يسمح للنادي اللندني يعيد الاستثمار في الفريق ممكن يفتح باب المفاوضات، وإن برشلونة هيكمل متابعة دقايق اللاعب في الدوري الإنجليزي قبل الصيف."
 ],
 "title_ary": "برشلونة: إستيفاو على رادار النادي لصيف 2027... ودقايقو القليلة فتشيلسي كتحل الباب",
 "summary_ary": "موقع «مانجينغ بارسا» نقلًا على «فيشاخيس» قال بلي برشلونة كيفكر بجدية يتحرك يضم إستيفاو، جناح تشيلسي البرازيلي (19 عام)، فصيف 2027، وبلي الإدارة الرياضية كتتبع دقايقو القليلة مع الفريق اللندني (417 دقيقة ف14 ماتش) وكتعتبرها فرصة محتملة، وبلي ضم جناح آخر غادي يعطي لهانزي فليك مرونة باش يستعمل رافينيا أكثر فقلب الهجوم.",
 "body_ary": [
  "موقع «مانجينغ بارسا»، نقلًا على «فيشاخيس»، قال بلي برشلونة كيخطط لتعزيزات هجومية فصيف 2027، وبلي هانزي فليك باغي يزيد تهديد طبيعي آخر على الجناح، وبلي النادي كيفكر بجدية يتحرك يضم البرازيلي إستيفاو (19 عام).",
  "ووضّح بلي الالتزامات المالية الكبيرة محفوظة للصيف ماشي لسوق يناير، وبلي الإدارة الرياضية كتتبع قريب المواهب الكبيرة اللي كتعاني قلة الدقايق فأنديتها، وبلي إستيفاو منين انضم لتشيلسي ما ثبّتش بلاصة أساسية تحت قيادة تشافي ألونسو، وجمع 417 دقيقة ف14 ماتش رسمي فموسم 2026-2027 وسجل جوج أهداف.",
  "وزاد بلي إدارة برشلونة كتشوف فوضع اللاعب الحالي فرصة باش تعزز هجوم فليك على المدى القصير والطويل، وبلي التعاقد مع جناح متخصص آخر غادي يعطي للمدرب الألماني مرونة أكثر باش يستعمل رافينيا بشكل منتظم أكثر فقلب الهجوم بلا ما يخسر القوة ولا التوازن فالأطراف.",
  "وأشار بلي انتزاع إستيفاو من تشيلسي مهمة صعيبة، ولكن ممكن يكون شي منفذ بسيط فلندن إلا قبل ألونسو يبيع اللاعب الصيف الجاي، وبلي مبلغ كبير كيسمح للنادي اللندني يعاود الاستثمار فالفريق ممكن يحل باب المفاوضات، وبلي برشلونة غادي يكمل متابعة دقايق اللاعب فالدوري الإنجليزي قبل الصيف."
 ],
 "title_arq": "برشلونة: إستيفاو على رادار النادي لصيف 2027... ودقايقو القليلة في تشيلسي تحل الباب",
 "summary_arq": "موقع «مانجينغ بارسا» نقلًا على «فيشاخيس» قال بلي برشلونة يفكر بجدية يتحرك يضم إستيفاو، جناح تشيلسي البرازيلي (19 عام)، في صيف 2027، وبلي الإدارة الرياضية تتبع دقايقو القليلة مع الفريق اللندني (417 دقيقة في 14 ماتش) وتعتبرها فرصة محتملة، وبلي ضم جناح آخر غادي يعطي لهانزي فليك مرونة باش يستعمل رافينيا أكثر في قلب الهجوم.",
 "body_arq": [
  "موقع «مانجينغ بارسا»، نقلًا على «فيشاخيس»، قال بلي برشلونة يخطط لتعزيزات هجومية في صيف 2027، وبلي هانزي فليك باغي يزيد تهديد طبيعي آخر على الجناح، وبلي النادي يفكر بجدية يتحرك يضم البرازيلي إستيفاو (19 عام).",
  "ووضّح بلي الالتزامات المالية الكبيرة محفوظة للصيف ماشي لسوق جانفي، وبلي الإدارة الرياضية تتبع قريب المواهب الكبيرة اللي تعاني قلة الدقايق في أنديتها، وبلي إستيفاو منين انضم لتشيلسي ما ثبّتش بلاصة أساسية تحت قيادة تشافي ألونسو، وجمع 417 دقيقة في 14 ماتش رسمي في موسم 2026-2027 وسجل زوج أهداف.",
  "وزاد بلي إدارة برشلونة تشوف في وضع اللاعب الحالي فرصة باش تعزز هجوم فليك على المدى القصير والطويل، وبلي التعاقد مع جناح متخصص آخر غادي يعطي للمدرب الألماني مرونة أكثر باش يستعمل رافينيا بشكل منتظم أكثر في قلب الهجوم بلا ما يخسر القوة ولا التوازن في الأطراف.",
  "وأشار بلي انتزاع إستيفاو من تشيلسي مهمة صعيبة، ولكن ممكن يكون شي منفذ بسيط في لندن إذا قبل ألونسو يبيع اللاعب الصيف الجاي، وبلي مبلغ كبير يسمح للنادي اللندني يعاود الاستثمار في الفريق ممكن يحل باب المفاوضات، وبلي برشلونة غادي يكمل متابعة دقايق اللاعب في الدوري الإنجليزي قبل الصيف."
 ],
}

d['news'].insert(0, art)
d['photos']['cn416'] = {
 "src": "photos/cn416.jpg",
 "alt": "إستيفاو بقميص بالميراس",
 "pos": "50% 20%",
 "who": "إستيفاو بقميص بالميراس",
 "who_en": "Estevao in Palmeiras colours",
 "who_fr": "Estevao sous le maillot de Palmeiras",
 "author": "NullReason",
 "author_en": "NullReason",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Estevao-Palmeiras-Criciuma-sep24-2.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
