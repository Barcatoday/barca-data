import json, io, collections

P = 'content.json'
with io.open(P, encoding='utf-8') as f:
    c = json.load(f, object_pairs_hook=collections.OrderedDict)

c['photos']['camp198'] = collections.OrderedDict([
    ("src", "photos/camp198.jpg"),
    ("alt", "مدرجات ملعب «كامب نو» والأرضية الخضراء، صورة توضيحية"),
    ("pos", "50% 50%"),
    ("who", "«كامب نو» من المدرجات — صورة توضيحية"),
    ("who_en", "Camp Nou from the stands (illustrative image)"),
    ("who_fr", "Camp Nou depuis les tribunes (image d'illustration)"),
    ("author", "Kolforn"),
    ("author_en", "Kolforn"),
    ("license", "CC BY-SA 4.0"),
    ("page", "https://commons.wikimedia.org/wiki/File:-2009-04-18_Camp_Nou_stadium,_Barcalona,_Spain_(11).JPG"),
])

item = collections.OrderedDict()
item["id"] = "198"
item["category"] = "الفريق"
item["date"] = "الخميس 10 ديسمبر 2026"
item["at"] = "2026-12-10T07:00:00Z"
item["photo"] = "camp198"
item["source"] = "سبورت"
item["href"] = "https://www.sport.es/es/noticias/barca/laporta-reivindica-gerard-martin-enfria-137325764"

item["title"] = "«سبورت»: لابورتا يشكّك في الحاجة إلى قلب دفاع ويشيد بجيرارد مارتن"
item["summary"] = "بحسب «سبورت»، شكّك خوان لابورتا صباح الأربعاء 9 ديسمبر 2026، في دائرة ضيقة في برشلونة، في ضرورة ضم قلب دفاع في الميركاتو الشتوي، وأشاد بتعددية جيرارد مارتن وبأداء كوبارسي وإريك غارسيا أمام هالاند، وأبدى رضاه عن عمل ديكو في بناء التشكيلة."
item["body"] = [
    "ذكرت «سبورت» أن خوان لابورتا كان يوم الأربعاء رجلًا سعيدًا بعد فوز برشلونة على مانشستر سيتي في «سبوتيفاي كامب نو» في دوري أبطال أوروبا، وأن الصحيفة علمت أنه شكّك صباح ذلك اليوم، في دائرة ضيقة في برشلونة، في ضرورة التعاقد مع قلب دفاع في الميركاتو الشتوي المقبل.",
    "وبحسب الصحيفة، وضع الرئيس في المقدمة تعددية جيرارد مارتن القادر على تقديم أداء مميز في قلب الدفاع وفي الظهير الأيسر، وأشاد بأداء باو كوبارسي وإريك غارسيا اللذين لم يمنحا مهاجمًا بحجم إيرلينغ هالاند أي فرصة تقريبًا، مع صورة دفاعية متماسكة بوجود جول كوندي وإريك غارسيا وكوبارسي وجيرارد مارتن.",
    "وأضافت أن لابورتا نقل لمن رافقوه جزءًا من صباحه في برشلونة رضاه الكبير عن عمل ديكو في بناء التشكيلة، وأنه يعتبر أن المدير الرياضي أنجز فريقًا عالي المستوى، وأن الأداء أمام فريق إنزو ماريسكا عزّز هذه القناعة، إلى حد اعتباره أن الوقت حان لإنهاء الجدل الذي رافق جيرارد مارتن لفترة طويلة.",
    "وشدّدت الصحيفة على ضرورة وضع كلام الرئيس في سياقه، لأنه قيل في دائرة ضيقة وفي نشوة الفوز على مانشستر سيتي، ولا ينبغي قراءته كقرار نهائي بشأن الميركاتو الشتوي، بل كدليل على ثقته الكبيرة في لاعبي هانسي فليك ورضاه عن عمل ديكو. وأشارت في الوقت نفسه إلى أن الإدارة الرياضية لا تستبعد خروج أليخاندرو بالدي، الذي أصبح أكثر انفتاحًا على دراسة تجربة جديدة، وأن أي بيع محتمل قد يغيّر خريطة طريق النادي في الشتاء.",
]

item["title_en"] = "SPORT: Laporta questions the need for a centre-back and praises Gerard Martin"
item["summary_en"] = "SPORT reports that Laporta, in a small group on the morning of Wednesday 9 December 2026, questioned the need to sign a centre-back in the winter market, praised Gerard Martin's versatility and the displays of Cubarsi and Eric Garcia against Haaland, and voiced satisfaction with Deco's squad-building."
item["body_en"] = [
    "SPORT reports that Joan Laporta was a happy man on Wednesday after Barcelona beat Manchester City at Spotify Camp Nou in the Champions League, and that the paper has learned he questioned, that morning in a small group in Barcelona, the need to sign a centre-back in the coming winter market.",
    "According to the newspaper, the president put Gerard Martin's versatility first, able to perform to a high level both at centre-back and at left-back, and praised Pau Cubarsi and Eric Garcia, who barely gave a striker of Erling Haaland's stature a sight of goal, in a solid defensive picture featuring Jules Kounde, Eric Garcia, Cubarsi and Gerard Martin.",
    "It adds that Laporta told those who shared part of his morning in Barcelona of his great satisfaction with Deco's squad-building, that he considers the sporting director has put together a very high-level team, and that the performance against Enzo Maresca's side reinforced that view, to the point of believing the time has come to end the debate that has long surrounded Gerard Martin.",
    "The newspaper stresses that the president's words must be put in context, because they were said in a small group and in the euphoria of beating Manchester City, and should not be read as a final decision on the winter market, but as a sign of his great confidence in Hansi Flick's players and his satisfaction with Deco's work. It notes at the same time that the sporting department does not rule out an exit for Alejandro Balde, who has become more open to studying a new challenge, and that a possible sale could change the club's winter roadmap.",
]

item["title_fr"] = "SPORT : Laporta doute de la nécessité d'un défenseur central et salue Gerard Martin"
item["summary_fr"] = "Selon SPORT, Laporta, dans un petit comité le matin du mercredi 9 décembre 2026, a douté de la nécessité de recruter un défenseur central lors du mercato d'hiver, a salué la polyvalence de Gerard Martin et les prestations de Cubarsi et Eric Garcia face à Haaland, et s'est dit satisfait du travail de Deco."
item["body_fr"] = [
    "SPORT rapporte que Joan Laporta était un homme heureux mercredi après la victoire du Barça contre Manchester City au Spotify Camp Nou en Ligue des champions, et que le journal a appris qu'il avait douté, ce matin-là dans un petit comité à Barcelone, de la nécessité de recruter un défenseur central lors du prochain mercato d'hiver.",
    "Selon le quotidien, le président a mis en avant la polyvalence de Gerard Martin, capable de rendre des services de haut niveau dans l'axe comme au poste de latéral gauche, et a salué les prestations de Pau Cubarsi et d'Eric Garcia, qui n'ont presque rien laissé à un attaquant du calibre d'Erling Haaland, dans une image défensive solide avec Jules Kounde, Eric Garcia, Cubarsi et Gerard Martin.",
    "Le journal ajoute que Laporta a fait part à ceux qui ont partagé une partie de sa matinée à Barcelone de sa grande satisfaction du travail de Deco dans la construction de l'effectif, qu'il estime que le directeur sportif a bâti une équipe de très haut niveau, et que la prestation face à l'équipe d'Enzo Maresca a renforcé cette conviction, au point de considérer que le moment est venu de mettre fin au débat qui accompagne Gerard Martin depuis longtemps.",
    "Le quotidien insiste sur la nécessité de replacer les propos du président dans leur contexte : ils ont été tenus dans un petit comité et dans l'euphorie de la victoire contre Manchester City, et ne doivent pas être lus comme une décision définitive sur le mercato d'hiver, mais comme un signe de sa grande confiance dans les joueurs de Hansi Flick et de sa satisfaction du travail de Deco. Il note en même temps que la direction sportive n'exclut pas un départ d'Alejandro Balde, devenu plus ouvert à l'idée d'une nouvelle aventure, et qu'une vente éventuelle pourrait modifier la feuille de route hivernale du club.",
]

item["title_arz"] = "«سبورت»: لابورتا بيشكّك في الحاجة لقلب دفاع وبيشيد بجيرارد مارتن"
item["summary_arz"] = "حسب «سبورت»، خوان لابورتا شكّك صباح الأربعاء 9 ديسمبر 2026، في دايرة ضيقة في برشلونة، في ضرورة التعاقد مع قلب دفاع في الميركاتو الشتوي، وأشاد بتعددية جيرارد مارتن وبأداء كوبارسي وإريك غارسيا قصاد هالاند، وقال إنه راضي عن شغل ديكو في بناء التشكيلة."
item["body_arz"] = [
    "«سبورت» ذكرت إن خوان لابورتا كان يوم الأربعاء راجل مبسوط بعد فوز برشلونة على مانشستر سيتي في «سبوتيفاي كامب نو» في دوري أبطال أوروبا، وإن الجورنال عرفت إنه شكّك صباح اليوم ده، في دايرة ضيقة في برشلونة، في ضرورة التعاقد مع قلب دفاع في الميركاتو الشتوي الجاي.",
    "وحسب الجورنال، الرئيس حط في المقدمة تعددية جيرارد مارتن اللي يقدر يقدم أداء مميز في قلب الدفاع وفي الظهير الشمال، وأشاد بأداء باو كوبارسي وإريك غارسيا اللي ما ادّوش لمهاجم بحجم إيرلينغ هالاند أي فرصة تقريبًا، مع صورة دفاعية متماسكة بوجود جول كوندي وإريك غارسيا وكوبارسي وجيرارد مارتن.",
    "والجورنال بتضيف إن لابورتا قال للي قعدوا معاه جزء من صباحه في برشلونة إنه راضي جدًا عن شغل ديكو في بناء التشكيلة، وإنه شايف إن المدير الرياضي عمل فريق عالي المستوى، وإن الأداء قصاد فريق إنزو ماريسكا قوّى القناعة دي، لدرجة إنه شايف إن الوقت جه عشان الجدل اللي لاحق جيرارد مارتن يخلص.",
    "والجورنال شددت على إن كلام الرئيس لازم يتقرا في سياقه، لأنه اتقال في دايرة ضيقة وفي نشوة الفوز على مانشستر سيتي، وما ينفعش يتفهم كقرار نهائي عن الميركاتو الشتوي، لكن كدليل على ثقته الكبيرة في لعيبة هانسي فليك ورضاه عن شغل ديكو. وفي نفس الوقت أشارت إن الإدارة الرياضية ما بتستبعدش خروج أليخاندرو بالدي، اللي بقى أكتر انفتاح على دراسة تجربة جديدة، وإن أي بيع محتمل ممكن يغيّر خريطة طريق النادي في الشتاء.",
]

item["title_ary"] = "«سبورت»: لابورتا كيشكّك فالحاجة لقلب دفاع وكيشيد بجيرارد مارتن"
item["summary_ary"] = "حسب «سبورت»، خوان لابورتا شكّك صباح الأربعاء 9 دجنبر 2026، فدايرة ضيقة فبرشلونة، فضرورة التعاقد مع قلب دفاع فالميركاتو الشتوي، وأشاد بتعددية جيرارد مارتن وبأداء كوبارسي وإريك غارسيا قدام هالاند، وقال بلي راه راضي على خدمة ديكو فبناء التشكيلة."
item["body_ary"] = [
    "«سبورت» ذكرات بلي خوان لابورتا كان نهار الأربعاء راجل فرحان من بعد فوز برشلونة على مانشستر سيتي ف«سبوتيفاي كامب نو» فدوري أبطال أوروبا، وبلي الجورنال عرفات بلي شكّك صباح هاد النهار، فدايرة ضيقة فبرشلونة، فضرورة التعاقد مع قلب دفاع فالميركاتو الشتوي الجاي.",
    "وحسب الجورنال، الرئيس حط فالمقدمة تعددية جيرارد مارتن اللي كيقدر يقدم أداء مزيان فقلب الدفاع وفالظهير اليسار، وأشاد بأداء باو كوبارسي وإريك غارسيا اللي ما عطاوش لمهاجم بحجم إيرلينغ هالاند حتى فرصة تقريبًا، مع صورة دفاعية متماسكة بوجود جول كوندي وإريك غارسيا وكوبارسي وجيرارد مارتن.",
    "والجورنال كتزيد بلي لابورتا قال للي قعدو معاه شي جزء من الصباح فبرشلونة بلي راه راضي بزاف على خدمة ديكو فبناء التشكيلة، وبلي كيشوف بلي المدير الرياضي دار فريق عالي المستوى، وبلي الأداء قدام فريق إنزو ماريسكا قوّى هاد القناعة، حتى كيشوف بلي الوقت جا باش يسالي الجدل اللي تبع جيرارد مارتن مدة طويلة.",
    "والجورنال شددات على بلي كلام الرئيس خاصو يتقرا فسياقو، حيت اتقال فدايرة ضيقة وفنشوة الفوز على مانشستر سيتي، وما خاصوش يتفهم كقرار نهائي على الميركاتو الشتوي، ولكن كدليل على الثقة الكبيرة فلاعبي هانسي فليك ورضاه على خدمة ديكو. وفنفس الوقت أشارات بلي الإدارة الرياضية ما كتستبعدش خروج أليخاندرو بالدي، اللي ولّى كيتقبل أكثر باش يدرس تجربة جديدة، وبلي أي بيع محتمل يقدر يبدل خريطة طريق النادي فالشتاء.",
]

item["title_arq"] = "«سبورت»: لابورتا يشكّك في الحاجة لقلب دفاع ويشيد بجيرارد مارتن"
item["summary_arq"] = "حسب «سبورت»، خوان لابورتا شكّك صباح الأربعاء 9 ديسمبر 2026، في دايرة ضيقة في برشلونة، في ضرورة التعاقد مع قلب دفاع في الميركاتو الشتوي، وأشاد بتعددية جيرارد مارتن وبأداء كوبارسي وإريك غارسيا قدام هالاند، وقال بلي راه راضي على خدمة ديكو في بناء التشكيلة."
item["body_arq"] = [
    "«سبورت» ذكرت بلي خوان لابورتا كان نهار الأربعاء راجل فرحان من بعد فوز برشلونة على مانشستر سيتي في «سبوتيفاي كامب نو» في دوري أبطال أوروبا، وبلي الجورنال عرفت بلي شكّك صباح هاد النهار، في دايرة ضيقة في برشلونة، في ضرورة التعاقد مع قلب دفاع في الميركاتو الشتوي الجاي.",
    "وحسب الجورنال، الرئيس حط في المقدمة تعددية جيرارد مارتن اللي يقدر يقدم أداء مميز في قلب الدفاع وفي الظهير اليسار، وأشاد بأداء باو كوبارسي وإريك غارسيا اللي ما عطاوش لمهاجم بحجم إيرلينغ هالاند حتى فرصة تقريبًا، مع صورة دفاعية متماسكة بوجود جول كوندي وإريك غارسيا وكوبارسي وجيرارد مارتن.",
    "والجورنال تزيد بلي لابورتا قال للي قعدو معاه شوية من الصباح في برشلونة بلي راه راضي بزاف على خدمة ديكو في بناء التشكيلة، وبلي يشوف بلي المدير الرياضي دار فريق عالي المستوى، وبلي الأداء قدام فريق إنزو ماريسكا قوّى هاد القناعة، حتى يشوف بلي الوقت جا باش يسالي الجدل اللي تبع جيرارد مارتن مدة طويلة.",
    "والجورنال شددت على بلي كلام الرئيس خاصو يتقرا في سياقو، حيت اتقال في دايرة ضيقة وفي نشوة الفوز على مانشستر سيتي، وما خاصوش يتفهم كقرار نهائي على الميركاتو الشتوي، ولكن كدليل على الثقة الكبيرة في لاعبي هانسي فليك ورضاه على خدمة ديكو. وفي نفس الوقت أشارت بلي الإدارة الرياضية ما تستبعدش خروج أليخاندرو بالدي، اللي ولّى يتقبل أكثر باش يدرس تجربة جديدة، وبلي أي بيع محتمل يقدر يبدل خريطة طريق النادي في الشتاء.",
]

c['news'].insert(0, item)
c['updatedAt'] = "2026-12-10T07:00:00Z"

with io.open(P, 'w', encoding='utf-8') as f:
    json.dump(c, f, ensure_ascii=False, indent=1)
    f.write('\n')

print('inserted', c['news'][0]['id'], 'news len', len(c['news']), 'photos', len(c['photos']))
