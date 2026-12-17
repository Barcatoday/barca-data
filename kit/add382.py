import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "382",
 "category": "انتقالات (إشاعة)",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T18:50:00Z",
 "photo": "cn382",
 "source": "فابريزيو رومانو",
 "title": "رومانو: ليفربول تحدّث مع وكيل بالدي... وإنجلترا الوجهة المفضّلة للاعب",
 "summary": "ذكر فابريزيو رومانو أن ليفربول أجرى محادثات مع خورخي مينديز وكيل أليخاندرو بالدي، وأن ظهير برشلونة يستكشف خياراته وإنجلترا وجهته المفضّلة، مع بقاء الغموض حول المطالب المالية لبرشلونة وما إذا كان ليفربول سينتقل إلى مفاوضات رسمية.",
 "body": [
  "ذكر فابريزيو رومانو، في مقطع على قناته في يوتيوب، أن ليفربول أجرى محادثات مع خورخي مينديز، وكيل أليخاندرو بالدي، وهو ما يعطي اهتمام النادي الإنجليزي بظهير برشلونة أساسًا واقعيًا، بحسب ما نقله تقرير عن القناة.",
  "وبحسب التقرير، فإن بالدي يستكشف خياراته قبل سوق يناير، وإنجلترا هي وجهته المفضّلة، مع تأكيد أن ليفربول يبحث عن ظهير أيسر يناسب أسلوب مدربه الجديد أندوني إيراولا.",
  "وأضاف التقرير أن الغموض ما زال يحيط بالمطالب المالية لبرشلونة، وبما إذا كان ليفربول سيمضي في اهتمامه إلى مفاوضات رسمية، وأن الأمر سيتوقف على استعداد النادي الإنجليزي لدفع الثمن الذي يطلبه برشلونة.",
  "وأشار إلى أن ليفربول يبحث عن منافسة حقيقية لميلوش كيركيز في الجهة اليسرى، مع أسئلة حول مستقبل كوستاس تسيميكاس على المدى الطويل، وأن وجود ظهيرين سريعين يمنح المدرب مرونة أكبر في تقويم مزدحم.",
  "وذكّر التقرير بأن قدرة بالدي على الانطلاق بالكرة وتجاوز الخطوط ودعم الهجمات تجعله مناسبًا لأسلوب يعتمد على الكثافة والحركة العمودية، وأن فرصة العمل مع مدرب إسباني قد تكون عامل جذب إضافيًا له."
 ],
 "title_en": "Romano: Liverpool held talks with Balde's agent, with England the player's preferred destination",
 "summary_en": "Fabrizio Romano said Liverpool have held discussions with Jorge Mendes, Alejandro Balde's agent, that the Barcelona full-back is exploring his options with England his preferred destination, and that it remains unclear what Barcelona would demand or whether Liverpool will move to formal negotiations.",
 "body_en": [
  "Fabrizio Romano said in a video on his YouTube channel that Liverpool have held discussions with Jorge Mendes, Alejandro Balde's agent, giving the English club's interest in the Barcelona full-back some substance, according to a report on the channel.",
  "Balde is exploring his options before the January window and England is his preferred destination, with Liverpool looking for a left-back to suit new head coach Andoni Iraola, according to the report.",
  "The report said it remains unclear what Barcelona would demand financially and whether Liverpool will turn their interest into formal negotiations, with any deal depending on the English club's willingness to pay Barcelona's price.",
  "It added that Liverpool want real competition for Milos Kerkez on the left, with questions over Kostas Tsimikas's long-term future, and that two quick left-backs would give the coach more flexibility in a crowded calendar.",
  "The report noted that Balde's ability to carry the ball, break lines and support attacks fits a style built on intensity and vertical movement, and that working under a Spanish coach could be an added draw for him."
 ],
 "title_fr": "Romano : Liverpool a discuté avec l'agent de Balde, l'Angleterre étant la destination préférée du joueur",
 "summary_fr": "Fabrizio Romano a indiqué que Liverpool a eu des discussions avec Jorge Mendes, l'agent d'Alejandro Balde, que le latéral du Barça explore ses options avec l'Angleterre comme destination préférée, et que l'on ignore encore les exigences financières du Barça et si Liverpool passera à des négociations formelles.",
 "body_fr": [
  "Fabrizio Romano a indiqué dans une vidéo sur sa chaîne YouTube que Liverpool a eu des discussions avec Jorge Mendes, l'agent d'Alejandro Balde, ce qui donne une certaine consistance à l'intérêt du club anglais pour le latéral du Barça, selon un article consacré à la chaîne.",
  "Selon cet article, Balde explore ses options avant le mercato de janvier et l'Angleterre est sa destination préférée, Liverpool cherchant un latéral gauche adapté à son nouvel entraîneur Andoni Iraola.",
  "L'article indique que l'on ignore encore les exigences financières du Barça et si Liverpool transformera son intérêt en négociations formelles, tout dépendant de la volonté du club anglais de payer le prix demandé par Barcelone.",
  "Il ajoute que Liverpool veut une vraie concurrence pour Milos Kerkez à gauche, avec des questions sur l'avenir à long terme de Kostas Tsimikas, et que deux latéraux rapides donneraient plus de flexibilité à l'entraîneur dans un calendrier chargé.",
  "L'article note que la capacité de Balde à porter le ballon, à casser les lignes et à soutenir les attaques correspond à un style fondé sur l'intensité et les mouvements verticaux, et que travailler sous un entraîneur espagnol pourrait être un attrait supplémentaire pour lui."
 ],
 "title_arz": "رومانو: ليفربول اتكلم مع وكيل بالدي... وإنجلترا الوجهة المفضلة للاعب",
 "summary_arz": "فابريزيو رومانو قال إن ليفربول عمل محادثات مع خورخي مينديز وكيل أليخاندرو بالدي، وإن ظهير برشلونة بيشوف خياراته وإنجلترا وجهته المفضلة، وإن لسه مش واضح إيه مطالب برشلونة المالية ولا إذا ليفربول هيمشي لمفاوضات رسمية.",
 "body_arz": [
  "فابريزيو رومانو قال في فيديو على قناته في يوتيوب إن ليفربول عمل محادثات مع خورخي مينديز، وكيل أليخاندرو بالدي، وده بيدي اهتمام النادي الإنجليزي بظهير برشلونة أساس حقيقي، حسب ما نقله تقرير عن القناة.",
  "وحسب التقرير، بالدي بيشوف خياراته قبل سوق يناير، وإنجلترا هي وجهته المفضلة، في وقت ليفربول بيدور على ظهير شمال يناسب أسلوب مدربه الجديد أندوني إيراولا.",
  "والتقرير زاد إن الغموض لسه حوالين مطالب برشلونة المالية، وحوالين إذا كان ليفربول هيكمّل اهتمامه لمفاوضات رسمية، وإن الموضوع هيتوقف على استعداد النادي الإنجليزي يدفع التمن اللي برشلونة طالبه.",
  "وأشار إن ليفربول عايز منافسة حقيقية لميلوش كيركيز في الشمال، مع أسئلة على مستقبل كوستاس تسيميكاس على المدى الطويل، وإن وجود ظهيرين سريعين بيدي المدرب مرونة أكبر في تقويم مزحوم.",
  "والتقرير فكّر إن قدرة بالدي على الانطلاق بالكورة وتجاوز الخطوط ودعم الهجمات بتخليه مناسب لأسلوب بيعتمد على الكثافة والحركة العمودية، وإن فرصة الشغل مع مدرب إسباني ممكن تكون عامل جذب زيادة ليه."
 ],
 "title_ary": "رومانو: ليفربول هضر مع وكيل بالدي... وإنجلترا هي الوجهة المفضلة ديال اللاعب",
 "summary_ary": "فابريزيو رومانو قال بلي ليفربول دار محادثات مع خورخي مينديز وكيل أليخاندرو بالدي، وبلي ظهير برشلونة كيشوف الخيارات ديالو وإنجلترا هي الوجهة المفضلة ديالو، وبلي مازال ماشي واضح شنو المطالب المالية ديال برشلونة ولا واش ليفربول غادي يمشي لمفاوضات رسمية.",
 "body_ary": [
  "فابريزيو رومانو قال ففيديو على القناة ديالو في يوتيوب بلي ليفربول دار محادثات مع خورخي مينديز، وكيل أليخاندرو بالدي، وهادشي كيعطي اهتمام النادي الإنجليزي بظهير برشلونة أساس حقيقي، حسب ما نقلو تقرير على القناة.",
  "وحسب التقرير، بالدي كيشوف الخيارات ديالو قبل سوق يناير، وإنجلترا هي الوجهة المفضلة ديالو، فوقتاش ليفربول كيقلب على ظهير يسار كيمشي مع أسلوب المدرب الجديد ديالو أندوني إيراولا.",
  "والتقرير زاد بلي الغموض باقي على المطالب المالية ديال برشلونة، وعلى واش ليفربول غادي يكمّل الاهتمام ديالو لمفاوضات رسمية، وبلي الأمر غادي يتوقف على استعداد النادي الإنجليزي يخلص الثمن اللي طالب بيه برشلونة.",
  "وأشار بلي ليفربول باغي منافسة حقيقية لميلوش كيركيز فالجهة اليسار، مع أسئلة على مستقبل كوستاس تسيميكاس على المدى الطويل، وبلي وجود جوج ظهيرين سريعين كيعطي للمدرب مرونة كبرى فتقويم عامر.",
  "والتقرير ذكر بلي قدرة بالدي على الانطلاق بالكورة وتجاوز الخطوط ودعم الهجمات كتخلي مناسب لأسلوب كيعوّل على الكثافة والحركة العمودية، وبلي فرصة الخدمة مع مدرب إسباني ممكن تكون عامل جذب زايد ليه."
 ],
 "title_arq": "رومانو: ليفربول هدر مع وكيل بالدي... وإنجلترا هي الوجهة المفضلة تاع اللاعب",
 "summary_arq": "فابريزيو رومانو قال بلي ليفربول دار محادثات مع خورخي مينديز وكيل أليخاندرو بالدي، وبلي ظهير برشلونة يشوف الخيارات تاعو وإنجلترا هي الوجهة المفضلة تاعو، وبلي مازال ماشي واضح واش المطالب المالية تاع برشلونة ولا واش ليفربول غادي يمشي لمفاوضات رسمية.",
 "body_arq": [
  "فابريزيو رومانو قال في فيديو على القناة تاعو في يوتيوب بلي ليفربول دار محادثات مع خورخي مينديز، وكيل أليخاندرو بالدي، وهادشي يعطي اهتمام النادي الإنجليزي بظهير برشلونة أساس حقيقي، حسب ما نقلو تقرير على القناة.",
  "وحسب التقرير، بالدي يشوف الخيارات تاعو قبل سوق يناير، وإنجلترا هي الوجهة المفضلة تاعو، في وقت ليفربول يقلب على ظهير يسار يمشي مع أسلوب المدرب الجديد تاعو أندوني إيراولا.",
  "والتقرير زاد بلي الغموض باقي على المطالب المالية تاع برشلونة، وعلى واش ليفربول غادي يكمّل الاهتمام تاعو لمفاوضات رسمية، وبلي الأمر غادي يتوقف على استعداد النادي الإنجليزي يخلص الثمن اللي طالب بيه برشلونة.",
  "وأشار بلي ليفربول حاب منافسة حقيقية لميلوش كيركيز في الجهة اليسار، مع أسئلة على مستقبل كوستاس تسيميكاس على المدى الطويل، وبلي وجود زوج ظهيرين سريعين يعطي للمدرب مرونة كبرى في تقويم عامر.",
  "والتقرير ذكر بلي قدرة بالدي على الانطلاق بالكورة وتجاوز الخطوط ودعم الهجمات تخلي مناسب لأسلوب يعوّل على الكثافة والحركة العمودية، وبلي فرصة الخدمة مع مدرب إسباني ممكن تكون عامل جذب زايد ليه."
 ],
}

d['news'].insert(0, art)
d['photos']['cn382'] = {
 "src": "photos/cn382.jpg",
 "alt": "لاعبو برشلونة يحتفلون بلقب كأس الملك 2025",
 "pos": "50% 40%",
 "who": "لاعبو برشلونة يحتفلون بلقب كأس الملك 2025 (صورة توضيحية)",
 "who_en": "Barcelona players celebrating the 2025 Copa del Rey (illustrative photo)",
 "who_fr": "Les joueurs du Barça célébrant la Coupe du Roi 2025 (photo d'illustration)",
 "author": "Junta de Andalucía, Wikimedia Commons",
 "author_en": "Junta de Andalucía, Wikimedia Commons",
 "license": "CC BY-SA 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:2025_04_26_Final_de_la_Copa_del_Rey_(cropped).jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
