import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "419",
 "category": "انتقالات (إشاعة)",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T12:35:31Z",
 "photo": "cn419",
 "source": "«فيشاخيس» نقلًا عن «مانجينغ بارسا»",
 "title": "برشلونة: مانشستر يونايتد يقترح صفقة تبادل بين ليساندرو مارتينيث وبالدي",
 "summary": "ذكر موقع «مانجينغ بارسا» نقلًا عن «فيشاخيس» أن مانشستر يونايتد يدرس صفقة تبادل شتوية تُنقل بموجبها المدافع الأرجنتيني ليساندرو مارتينيث إلى برشلونة والظهير أليخاندرو بالدي إلى «أولد ترافورد»، من دون أن يحدد الطرفان قيمًا أو تفاصيل رواتب أو فروقًا مالية، ومن دون تأكيد أن المفاوضات تجاوزت مرحلة جس النبض.",
 "body": [
  "ذكر موقع «مانجينغ بارسا»، نقلًا عن «فيشاخيس»، أن مانشستر يونايتد يدرس صفقة تبادل في سوق يناير تُنقل بموجبها المدافع الأرجنتيني ليساندرو مارتينيث إلى برشلونة، بينما ينتقل الظهير الإسباني أليخاندرو بالدي إلى «أولد ترافورد».",
  "وأوضح أن جاذبية الصفقة بالنسبة لإدارة برشلونة تبدأ من الحاجة الفنية، إذ يبحث هانزي فليك عن مزيد من الهدوء والشراسة والخروج بالكرة بالقدم اليسرى من قلب الدفاع، وهي صفات يرتبط بها اسم مارتينيث.",
  "وأضاف أن مكانة بالدي (23 عامًا) صارت موضع نقاش بعد أن حصل جيرارد مارتين على نصيب أكبر من الدقائق في مباريات مهمة، وأن هذا التراجع في الترتيب غذّى التكهنات حول إمكان أن تناسبه بيئة جديدة، مع حاجة مانشستر يونايتد إلى ظهير أيسر أصغر وأسرع لمعالجة مشاكله الدفاعية.",
  "وأشار إلى أن الصفقة تنطوي على تفاصيل كثيرة قبل أن تقترب من اتفاق قابل للتطبيق، فلا أحد من الطرفين حدد تكافؤ القيمة أو تعديلات الرواتب أو المبالغ التكميلية، ولا يوجد تأكيد بأن المفاوضات تجاوزت مرحلة استطلاع السوق الأولية، وأن السؤال الأوسع أمام ديكو وفليك هو ما إذا كان بيع ظهير خرّيج الأكاديمية في منتصف الموسم يعزز الفريق بما يكفي في الدوري والكأس وأوروبا."
 ],
 "title_en": "Barcelona: Manchester United propose a swap deal involving Lisandro Martinez and Balde",
 "summary_en": "Managing Barca, citing Fichajes, reported that Manchester United are exploring a winter swap that would bring Argentina centre-back Lisandro Martinez to Barcelona and send Spain left-back Alejandro Balde to Old Trafford, with no values, wage details or top-up fees set and no confirmation that talks have moved past preliminary sounding.",
 "body_en": [
  "Managing Barca, citing Fichajes, reported that Manchester United are exploring a January swap that would bring the Argentina centre-back Lisandro Martinez to Barcelona while the Spain left-back Alejandro Balde moves to Old Trafford.",
  "It said the deal's appeal for Barcelona's hierarchy starts with positional fit, with Hansi Flick looking for more composure, aggression and left-footed progression from central defence, traits associated with Martinez.",
  "It added that Balde's standing, at 23, has become a talking point after Gerard Martin took a bigger share of minutes in key matches, and that the shifting pecking order has fuelled speculation over whether a new environment might suit him, with Manchester United needing a younger, pace-driven left-back to address their own defensive instability.",
  "It noted that the deal carries many moving parts before anything resembles a workable agreement, with neither side detailing valuation parity, wage adjustments or top-up fees and no confirmation that formal negotiations have moved past preliminary market sounding, and that the broader question for Deco and Flick is whether selling an academy-developed full-back mid-season strengthens the squad enough across LaLiga, the Copa del Rey and Europe."
 ],
 "title_fr": "Barcelone : Manchester United propose un échange entre Lisandro Martínez et Balde",
 "summary_fr": "Le site Managing Barca, citant Fichajes, rapporte que Manchester United étudie un échange hivernal qui amènerait le défenseur argentin Lisandro Martínez à Barcelone et enverrait le latéral espagnol Alejandro Balde à Old Trafford, sans valeurs, détails de salaires ni indemnités complémentaires fixés et sans confirmation que les discussions dépassent le stade du sondage.",
 "body_fr": [
  "Le site Managing Barca, citant Fichajes, rapporte que Manchester United étudie un échange en janvier qui amènerait le défenseur argentin Lisandro Martínez à Barcelone tandis que le latéral espagnol Alejandro Balde partirait à Old Trafford.",
  "Il indique que l'attrait de l'opération pour la direction barcelonaise tient d'abord à l'adéquation sportive, Hansi Flick cherchant plus de sérénité, d'agressivité et de relance du pied gauche dans l'axe, des qualités associées à Martínez.",
  "Il ajoute que la position de Balde, 23 ans, est devenue un sujet de discussion après que Gerard Martín a obtenu une part plus importante de minutes dans des matches clés, et que cette évolution a nourri les spéculations sur l'intérêt d'un nouveau contexte pour lui, Manchester United ayant besoin d'un arrière gauche plus jeune et plus rapide pour corriger son instabilité défensive.",
  "Il note que l'opération comporte de nombreux paramètres avant tout accord viable, aucun des deux côtés n'ayant détaillé l'équilibre des valeurs, les ajustements salariaux ou d'éventuelles indemnités, et aucune confirmation n'existant que les négociations ont dépassé le stade du simple sondage, la question de fond pour Deco et Flick étant de savoir si vendre un latéral formé au club en pleine saison renforce assez l'effectif en Liga, en Coupe et en Europe."
 ],
 "title_arz": "برشلونة: مانشستر يونايتد بيقترح صفقة تبادل بين ليساندرو مارتينيث وبالدي",
 "summary_arz": "موقع «مانجينغ بارسا» نقلًا عن «فيشاخيس» قال إن مانشستر يونايتد بيدرس صفقة تبادل شتوية ينتقل بيها المدافع الأرجنتيني ليساندرو مارتينيث لبرشلونة والظهير أليخاندرو بالدي لـ«أولد ترافورد»، من غير ما يحدد الطرفين قيم ولا تفاصيل رواتب ولا فروق مالية، ومن غير تأكيد إن المفاوضات عدّت مرحلة جس النبض.",
 "body_arz": [
  "موقع «مانجينغ بارسا»، نقلًا عن «فيشاخيس»، قال إن مانشستر يونايتد بيدرس صفقة تبادل في سوق يناير ينتقل بيها المدافع الأرجنتيني ليساندرو مارتينيث لبرشلونة، بينما ينتقل الظهير الإسباني أليخاندرو بالدي لـ«أولد ترافورد».",
  "ووضّح إن جاذبية الصفقة بالنسبة لإدارة برشلونة بتبدأ من الحاجة الفنية، لأن هانزي فليك بيدور على هدوء وشراسة وخروج بالكرة بالقدم الشمال من قلب الدفاع أكتر، وهي صفات مرتبطة باسم مارتينيث.",
  "وزاد إن مكانة بالدي (23 سنة) بقت محل نقاش بعد ما جيرارد مارتين خد نصيب أكبر من الدقايق في ماتشات مهمة، وإن التراجع ده في الترتيب غذّى التكهنات حول إمكان إن بيئة جديدة تناسبه، مع حاجة مانشستر يونايتد لظهير شمال أصغر وأسرع علشان يعالج مشاكله الدفاعية.",
  "وأشار إن الصفقة فيها تفاصيل كتير قبل ما تقرب من اتفاق قابل للتطبيق، فمحدش من الطرفين حدد تكافؤ القيمة ولا تعديلات الرواتب ولا مبالغ تكميلية، ومافيش تأكيد إن المفاوضات عدّت مرحلة استطلاع السوق الأولية، وإن السؤال الأوسع قدام ديكو وفليك هو إذا كان بيع ظهير خرّيج الأكاديمية في نص الموسم بيعزز الفريق بما يكفي في الدوري والكأس وأوروبا."
 ],
 "title_ary": "برشلونة: مانشستر يونايتد كيقترح صفقة تبادل بين ليساندرو مارتينيث وبالدي",
 "summary_ary": "موقع «مانجينغ بارسا» نقلًا على «فيشاخيس» قال بلي مانشستر يونايتد كيدرس صفقة تبادل شتوية كينتقل بها المدافع الأرجنتيني ليساندرو مارتينيث لبرشلونة والظهير أليخاندرو بالدي ل«أولد ترافورد»، بلا ما يحددو الطرفين قيم ولا تفاصيل رواتب ولا فروق مالية، وبلا تأكيد بلي المفاوضات دازات مرحلة جس النبض.",
 "body_ary": [
  "موقع «مانجينغ بارسا»، نقلًا على «فيشاخيس»، قال بلي مانشستر يونايتد كيدرس صفقة تبادل فسوق يناير كينتقل بها المدافع الأرجنتيني ليساندرو مارتينيث لبرشلونة، بينما كينتقل الظهير الإسباني أليخاندرو بالدي ل«أولد ترافورد».",
  "ووضّح بلي جاذبية الصفقة بالنسبة لإدارة برشلونة كتبدا من الحاجة الفنية، حيت هانزي فليك كيقلب على هدوء وشراسة وخروج بالكرة بالقدم اليسار من قلب الدفاع أكثر، وهي صفات مرتبطة باسم مارتينيث.",
  "وزاد بلي مكانة بالدي (23 عام) ولات محل نقاش من بعد ما جيرارد مارتين خدا نصيب أكبر من الدقايق فماتشات مهمة، وبلي هاد التراجع فالترتيب غذّى التكهنات على إمكان بلي بيئة جديدة تناسبو، مع حاجة مانشستر يونايتد لظهير يسار أصغر وأسرع باش يعالج مشاكلو الدفاعية.",
  "وأشار بلي الصفقة فيها تفاصيل كثيرة قبل ما تقرب من اتفاق قابل للتطبيق، حيت حتى واحد من الطرفين ما حدد تكافؤ القيمة ولا تعديلات الرواتب ولا مبالغ تكميلية، وما كاين حتى تأكيد بلي المفاوضات دازات مرحلة استطلاع السوق الأولية، وبلي السؤال الأوسع قدام ديكو وفليك هو واش بيع ظهير خرّيج الأكاديمية فنص الموسم كيعزز الفريق باللي كافي فالدوري والكأس وأوروبا."
 ],
 "title_arq": "برشلونة: مانشستر يونايتد يقترح صفقة تبادل بين ليساندرو مارتينيث وبالدي",
 "summary_arq": "موقع «مانجينغ بارسا» نقلًا على «فيشاخيس» قال بلي مانشستر يونايتد يدرس صفقة تبادل شتوية ينتقل بيها المدافع الأرجنتيني ليساندرو مارتينيث لبرشلونة والظهير أليخاندرو بالدي ل«أولد ترافورد»، بلا ما يحددو الطرفين قيم ولا تفاصيل رواتب ولا فروق مالية، وبلا تأكيد بلي المفاوضات دازات مرحلة جس النبض.",
 "body_arq": [
  "موقع «مانجينغ بارسا»، نقلًا على «فيشاخيس»، قال بلي مانشستر يونايتد يدرس صفقة تبادل في سوق جانفي ينتقل بيها المدافع الأرجنتيني ليساندرو مارتينيث لبرشلونة، بينما ينتقل الظهير الإسباني أليخاندرو بالدي ل«أولد ترافورد».",
  "ووضّح بلي جاذبية الصفقة بالنسبة لإدارة برشلونة تبدا من الحاجة الفنية، حيت هانزي فليك يقلب على هدوء وشراسة وخروج بالكرة بالقدم اليسار من قلب الدفاع أكثر، وهي صفات مرتبطة باسم مارتينيث.",
  "وزاد بلي مكانة بالدي (23 عام) ولات محل نقاش من بعد ما جيرارد مارتين خذا نصيب أكبر من الدقايق في ماتشات مهمة، وبلي هاد التراجع في الترتيب غذّى التكهنات على إمكان بلي بيئة جديدة تناسبو، مع حاجة مانشستر يونايتد لظهير يسار أصغر وأسرع باش يعالج مشاكلو الدفاعية.",
  "وأشار بلي الصفقة فيها تفاصيل كثيرة قبل ما تقرب من اتفاق قابل للتطبيق، حيت حتى واحد من الطرفين ما حدد تكافؤ القيمة ولا تعديلات الرواتب ولا مبالغ تكميلية، وما كاين حتى تأكيد بلي المفاوضات دازات مرحلة استطلاع السوق الأولية، وبلي السؤال الأوسع قدام ديكو وفليك هو واش بيع ظهير خرّيج الأكاديمية في نص الموسم يعزز الفريق باللي كافي في الدوري والكأس وأوروبا."
 ],
}

d['news'].insert(0, art)
d['photos']['cn419'] = {
 "src": "photos/cn419.jpg",
 "alt": "ليساندرو مارتينيث بقميص المنتخب الأرجنتيني",
 "pos": "50% 30%",
 "who": "ليساندرو مارتينيث بقميص المنتخب الأرجنتيني",
 "who_en": "Lisandro Martinez in Argentina colours",
 "who_fr": "Lisandro Martínez sous le maillot de l’Argentine",
 "author": "Bryan Berlin",
 "author_en": "Bryan Berlin",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Lisandro_Martinez_Argentina_v_Egypt_7_July_2026-175.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
