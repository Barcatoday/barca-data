import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "421",
 "category": "انتقالات (إشاعة)",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T16:44:53Z",
 "photo": "cn421",
 "source": "«فيشاخيس» نقلًا عن «مانجينغ بارسا»",
 "title": "برشلونة: يوكيريس وإيزاك بدائل لهالاند... والأول أقرب إلى 60 مليون يورو",
 "summary": "ذكر موقع «مانجينغ بارسا» نقلًا عن «فيشاخيس» أن برشلونة يدرس بديلين في الدوري الإنجليزي لخط الهجوم إذا تعطّل خيار إيرلينغ هالاند، هما السويدي فيكتور يوكيريس لاعب أرسنال بقيمة تُقدَّر بين 52 و64 مليون يورو، والسويدي ألكسندر إيزاك لاعب ليفربول الذي تتجاوز قيمته 90 مليون يورو.",
 "body": [
  "ذكر موقع «مانجينغ بارسا»، نقلًا عن «فيشاخيس»، أن تخطيط برشلونة للمهاجم على المدى الطويل يرتكز على واقع صعب، إذ قد يكون ضم إيرلينغ هالاند مكلفًا ماليًا حتى لو ظهرت فرص في السوق، ما يدفع الإدارة الرياضية إلى دراسة بدائل واقعية في مركز المهاجم الصريح.",
  "وأوضح أن التقرير يذكر اسمين من الدوري الإنجليزي كخيارين احتياطيين إذا تعطّل خيار النرويجي: الأول فيكتور يوكيريس، السويدي (28 عامًا) المرتبط بأرسنال حتى 2030 بعد وصوله من سبورتنغ لشبونة في 2025، بتقييم يُقدَّر بين 52 و64 مليون يورو، وقادر على تقديم القوة الجسدية والتحرك في المساحات والحضور داخل المنطقة.",
  "وأضاف أن أرسنال لا يرغب في تسهيل رحيله، وأنه ارتبط سابقًا بمطالب تتجاوز 60 مليون جنيه إسترليني، بينما يأتي بجانبه ألكسندر إيزاك، مهاجم ليفربول (27 عامًا) الذي تناسب حركته الفنية وربطه للعب أسلوب بناء برشلونة، لكن العقبة المالية أكبر إذ دفع ليفربول نحو 145 مليون يورو لضمه من نيوكاسل في 2025 ويمتد عقده حتى 2031 وقيمته تتجاوز 90 مليون يورو.",
  "وأشار إلى أن المقارنة بالنسبة لديكو تقوم على الكفاءة المالية مقابل السقف الفني، وأن أياً من المهاجمين لا يمكن افتراض أنه سيعوض إنتاج هالاند الذي سجل 13 هدفًا في 15 مباراة في الدوري الإنجليزي وستة في خمس مباريات في دوري أبطال أوروبا هذا الموسم، لكن يوكيريس هو الاسم الوحيد في القائمة القريب من خانة 60 مليون يورو.",
  "وذكر أن التفاوض مع أرسنال سيكون اختبارًا لحدود الرواتب والاستهلاك المالي في برشلونة حتى بهذا الرقم، خصوصًا مع حاجة الفريق إلى تعزيز الدفاع والاحتفاظ بلاعبي الوسط، وأن قائمة المهاجمين لدى الإدارة الكتالونية تبقى أقرب إلى عمل استكشافي منها إلى تكليف فعلي حتى تتغير مواقف الأندية."
 ],
 "title_en": "Barcelona: Gyokeres and Isak as Haaland alternatives, with the first closer to 60 million euros",
 "summary_en": "Managing Barca, citing Fichajes, reported that Barcelona are weighing two Premier League strikers as alternatives if a move for Erling Haaland stalls: Arsenal's Swedish forward Viktor Gyokeres, valued at around 52 to 64 million euros, and Liverpool's Alexander Isak, valued above 90 million euros.",
 "body_en": [
  "Managing Barca, citing Fichajes, reported that Barcelona's long-term striker planning rests on a difficult reality, with a move for Erling Haaland potentially financially prohibitive even if market openings appear, pushing the sporting department to weigh realistic centre-forward alternatives.",
  "It said the report names two Premier League options as contingency plans if the Norwegian's move stalls: the first is Viktor Gyokeres, the 28-year-old Swede contracted to Arsenal until 2030 after arriving from Sporting CP in 2025, valued at an estimated 52 to 64 million euros and offering physicality, channel running and box presence.",
  "It added that Arsenal have little appetite to facilitate an exit and have previously been linked with demands above 60 million pounds, while alongside him sits Alexander Isak, the 27-year-old Liverpool forward whose technical mobility and link-up play suit Barcelona's buildup, though the financial hurdle is steeper: Liverpool paid around 145 million euros for him from Newcastle in 2025, his deal runs to 2031 and his valuation is above 90 million euros.",
  "It noted that for Deco the comparison comes down to capital efficiency against ceiling, that neither striker can be assumed to replicate Haaland's output - 13 goals in 15 Premier League appearances and six in five Champions League games this season - and that Gyokeres is the only name on the shortlist close to the 60 million euro bracket.",
  "It said negotiating with Arsenal would test Barcelona's wage and amortisation limits even at that figure, especially with defensive depth and midfield retention also competing for resources, and that the Catalan board's striker shortlist remains more of a scouting exercise than an active mandate until clubs' stances soften."
 ],
 "title_fr": "Barcelone : Gyökeres et Isak comme alternatives à Haaland, le premier plus proche de 60 millions d'euros",
 "summary_fr": "Le site Managing Barca, citant Fichajes, rapporte que Barcelone étudie deux attaquants de Premier League comme alternatives si la piste Erling Haaland échoue : le Suédois d'Arsenal Viktor Gyökeres, valorisé entre 52 et 64 millions d'euros, et Alexander Isak, attaquant de Liverpool valorisé au-delà de 90 millions.",
 "body_en_note": "",
 "body_fr": [
  "Le site Managing Barca, citant Fichajes, rapporte que la planification à long terme du Barça en attaque repose sur une réalité difficile, un transfert d'Erling Haaland pouvant s'avérer financièrement prohibitif même si des ouvertures apparaissent, ce qui pousse la direction sportive à étudier des alternatives réalistes au poste d'avant-centre.",
  "Il indique que le rapport cite deux options de Premier League comme plans de secours si la piste norvégienne échoue : la première est Viktor Gyökeres, le Suédois de 28 ans sous contrat avec Arsenal jusqu'en 2030 après son arrivée du Sporting CP en 2025, valorisé entre 52 et 64 millions d'euros et capable d'apporter de la puissance physique, des courses dans les couloirs et une présence dans la surface.",
  "Il ajoute qu'Arsenal n'a guère envie de faciliter un départ et a déjà été associé à des exigences supérieures à 60 millions de livres, tandis qu'à ses côtés figure Alexander Isak, l'attaquant de Liverpool de 27 ans dont la mobilité technique et le jeu de liaison conviennent à la construction barcelonaise, l'obstacle financier étant plus élevé : Liverpool a payé environ 145 millions d'euros pour le recruter à Newcastle en 2025, son contrat court jusqu'en 2031 et sa valeur dépasse 90 millions d'euros.",
  "Il note que pour Deco la comparaison se résume à l'efficacité du capital face au plafond sportif, qu'aucun des deux attaquants ne peut être supposé reproduire la production de Haaland - 13 buts en 15 matches de Premier League et six en cinq matches de Ligue des champions cette saison - et que Gyökeres est le seul nom de la liste proche de la barre des 60 millions.",
  "Il indique que négocier avec Arsenal mettrait à l'épreuve les limites salariales et d'amortissement du Barça même à ce montant, alors que la profondeur défensive et la conservation des milieux concurrencent aussi les ressources, et que la liste d'attaquants du conseil catalan reste davantage un exercice de prospection qu'un mandat actif tant que les positions des clubs ne s'assouplissent pas."
 ],
 "title_arz": "برشلونة: يوكيريس وإيزاك بدائل لهالاند... والأول أقرب لـ60 مليون يورو",
 "summary_arz": "موقع «مانجينغ بارسا» نقلًا عن «فيشاخيس» قال إن برشلونة بيدرس بديلين في الدوري الإنجليزي لخط الهجوم لو خيار إيرلينغ هالاند اتعطل، وهما السويدي فيكتور يوكيريس لاعب أرسنال بقيمة بتتقدّر بين 52 و64 مليون يورو، والسويدي ألكسندر إيزاك لاعب ليفربول اللي قيمته بتعدي 90 مليون يورو.",
 "body_arz": [
  "موقع «مانجينغ بارسا»، نقلًا عن «فيشاخيس»، قال إن تخطيط برشلونة للمهاجم على المدى الطويل قايم على واقع صعب، لأن ضم إيرلينغ هالاند ممكن يكون مكلف ماليًا حتى لو ظهرت فرص في السوق، وده بيخلي الإدارة الرياضية تدرس بدائل واقعية في مركز المهاجم الصريح.",
  "ووضّح إن التقرير بيذكر اسمين من الدوري الإنجليزي كخيارين احتياطيين لو خيار النرويجي اتعطل: الأول فيكتور يوكيريس، السويدي (28 سنة) المرتبط بأرسنال لحد 2030 بعد ما وصل من سبورتنغ لشبونة في 2025، بتقييم بيتقدّر بين 52 و64 مليون يورو، وقادر يقدم القوة البدنية والتحرك في المساحات والحضور جوه المنطقة.",
  "وزاد إن أرسنال مش عايز يسهّل رحيله، وإنه ارتبط قبل كده بمطالب بتعدي 60 مليون جنيه إسترليني، بينما بيجي جنبه ألكسندر إيزاك، مهاجم ليفربول (27 سنة) اللي حركته الفنية وربطه للعب بتناسب أسلوب بناء برشلونة، بس العقبة المالية أكبر لأن ليفربول دفع حوالي 145 مليون يورو يضمه من نيوكاسل في 2025 وعقده لحد 2031 وقيمته بتعدي 90 مليون يورو.",
  "وأشار إن المقارنة بالنسبة لديكو قايمة على الكفاءة المالية مقابل السقف الفني، وإن محدش من المهاجمين ممكن نفترض إنه هيعوض إنتاج هالاند اللي سجل 13 هدف في 15 ماتش في الدوري الإنجليزي وستة في خمس ماتشات في دوري أبطال أوروبا الموسم ده، بس يوكيريس هو الاسم الوحيد في اللستة القريب من خانة 60 مليون يورو.",
  "وذكر إن التفاوض مع أرسنال هيكون اختبار لحدود الرواتب والاستهلاك المالي في برشلونة حتى بالرقم ده، خصوصًا مع حاجة الفريق لتعزيز الدفاع والاحتفاظ بلاعيبة الوسط، وإن لستة المهاجمين عند الإدارة الكتالونية فضلت أقرب لعمل استكشافي منها لتكليف فعلي لحد ما مواقف الأندية تتغير."
 ],
 "title_ary": "برشلونة: يوكيريس وإيزاك بدائل لهالاند... والأول أقرب لـ60 مليون يورو",
 "summary_ary": "موقع «مانجينغ بارسا» نقلًا على «فيشاخيس» قال بلي برشلونة كيدرس جوج بدائل فالدوري الإنجليزي لخط الهجوم إلا تعطّل خيار إيرلينغ هالاند، وهوما السويدي فيكتور يوكيريس لاعب أرسنال بقيمة كتتقدّر بين 52 و64 مليون يورو، والسويدي ألكسندر إيزاك لاعب ليفربول اللي قيمتو كتعدي 90 مليون يورو.",
 "body_ary": [
  "موقع «مانجينغ بارسا»، نقلًا على «فيشاخيس»، قال بلي تخطيط برشلونة للمهاجم على المدى الطويل قايم على واقع صعيب، حيت ضم إيرلينغ هالاند ممكن يكون مكلف ماليًا حتى إلا بانت فرص فالسوق، وهادشي كيخلي الإدارة الرياضية تدرس بدائل واقعية فمركز المهاجم الصريح.",
  "ووضّح بلي التقرير كيذكر جوج أسماء من الدوري الإنجليزي كخيارات احتياطية إلا تعطّل خيار النرويجي: الأول فيكتور يوكيريس، السويدي (28 عام) المرتبط بأرسنال حتى 2030 من بعد ما وصل من سبورتنغ لشبونة ف2025، بتقييم كيتقدّر بين 52 و64 مليون يورو، وقادر يقدم القوة البدنية والتحرك فالمساحات والحضور داخل المنطقة.",
  "وزاد بلي أرسنال ماشي باغي يسهّل رحيلو، وبلي ارتبط قبل بهادشي بمطالب كتعدي 60 مليون جنيه إسترليني، بينما كيجي حداه ألكسندر إيزاك، مهاجم ليفربول (27 عام) اللي حركتو الفنية وربطو للعب كتناسب أسلوب بناء برشلونة، ولكن العقبة المالية أكبر حيت ليفربول دفع حوالي 145 مليون يورو باش يضمو من نيوكاسل ف2025 وعقدو حتى 2031 وقيمتو كتعدي 90 مليون يورو.",
  "وأشار بلي المقارنة بالنسبة لديكو قايمة على الكفاءة المالية مقابل السقف الفني، وبلي حتى واحد من المهاجمين ما ممكن نفترضو بلي غادي يعوّض إنتاج هالاند اللي سجل 13 هدف ف15 ماتش فالدوري الإنجليزي وستة فخمس ماتشات فدوري أبطال أوروبا هاد الموسم، ولكن يوكيريس هو الاسم الوحيد فاللائحة القريب من خانة 60 مليون يورو.",
  "وذكر بلي التفاوض مع أرسنال غادي يكون اختبار لحدود الرواتب والاستهلاك المالي فبرشلونة حتى بهاد الرقم، بالأخص مع حاجة الفريق لتعزيز الدفاع والاحتفاظ بلاعبي الوسط، وبلي لائحة المهاجمين عند الإدارة الكتالونية باقية أقرب لعمل استكشافي منها لتكليف فعلي حتى تبدل مواقف الأندية."
 ],
 "title_arq": "برشلونة: يوكيريس وإيزاك بدائل لهالاند... والأول أقرب لـ60 مليون يورو",
 "summary_arq": "موقع «مانجينغ بارسا» نقلًا على «فيشاخيس» قال بلي برشلونة يدرس زوج بدائل في الدوري الإنجليزي لخط الهجوم إذا تعطّل خيار إيرلينغ هالاند، وهوما السويدي فيكتور يوكيريس لاعب أرسنال بقيمة تتقدّر بين 52 و64 مليون يورو، والسويدي ألكسندر إيزاك لاعب ليفربول اللي قيمتو تعدي 90 مليون يورو.",
 "body_arq": [
  "موقع «مانجينغ بارسا»، نقلًا على «فيشاخيس»، قال بلي تخطيط برشلونة للمهاجم على المدى الطويل قايم على واقع صعيب، حيت ضم إيرلينغ هالاند ممكن يكون مكلف ماليًا حتى إذا بانت فرص في السوق، وهادشي يخلي الإدارة الرياضية تدرس بدائل واقعية في مركز المهاجم الصريح.",
  "ووضّح بلي التقرير يذكر زوج أسماء من الدوري الإنجليزي كخيارات احتياطية إذا تعطّل خيار النرويجي: الأول فيكتور يوكيريس، السويدي (28 عام) المرتبط بأرسنال حتى 2030 من بعد ما وصل من سبورتنغ لشبونة في 2025، بتقييم يتقدّر بين 52 و64 مليون يورو، وقادر يقدم القوة البدنية والتحرك في المساحات والحضور داخل المنطقة.",
  "وزاد بلي أرسنال ماشي باغي يسهّل رحيلو، وبلي ارتبط قبل بهادشي بمطالب تعدي 60 مليون جنيه إسترليني، بينما يجي حداه ألكسندر إيزاك، مهاجم ليفربول (27 عام) اللي حركتو الفنية وربطو للعب تناسب أسلوب بناء برشلونة، ولكن العقبة المالية أكبر حيت ليفربول دفع حوالي 145 مليون يورو باش يضمو من نيوكاسل في 2025 وعقدو حتى 2031 وقيمتو تعدي 90 مليون يورو.",
  "وأشار بلي المقارنة بالنسبة لديكو قايمة على الكفاءة المالية مقابل السقف الفني، وبلي حتى واحد من المهاجمين ما ممكن نفترضو بلي غادي يعوّض إنتاج هالاند اللي سجل 13 هدف في 15 ماتش في الدوري الإنجليزي وستة في خمس ماتشات في دوري أبطال أوروبا هاد الموسم، ولكن يوكيريس هو الاسم الوحيد في اللائحة القريب من خانة 60 مليون يورو.",
  "وذكر بلي التفاوض مع أرسنال غادي يكون اختبار لحدود الرواتب والاستهلاك المالي في برشلونة حتى بهاد الرقم، بالأخص مع حاجة الفريق لتعزيز الدفاع والاحتفاظ بلاعبي الوسط، وبلي لائحة المهاجمين عند الإدارة الكتالونية باقية أقرب لعمل استكشافي منها لتكليف فعلي حتى تبدل مواقف الأندية."
 ],
}

d['news'].insert(0, art)
d['photos']['cn421'] = {
 "src": "photos/cn421.jpg",
 "alt": "فيكتور يوكيريس (رقم 17) مع السويد أمام فرنسا",
 "pos": "50% 30%",
 "who": "فيكتور يوكيريس (رقم 17) مع السويد أمام فرنسا في مونديال 2026",
 "who_en": "Viktor Gyokeres (17) with Sweden against France at the 2026 World Cup",
 "who_fr": "Viktor Gyökeres (17) avec la Suède contre la France au Mondial 2026",
 "author": "Bryan Berlin",
 "author_en": "Bryan Berlin",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:William_Saliba_Viktor_Gyokeres_France_v_Sweden_6.30.26-094.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
