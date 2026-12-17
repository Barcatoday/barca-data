import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "381",
 "category": "الفريق",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T17:33:00Z",
 "photo": "cn381",
 "source": "بارسا يونيفرسال",
 "title": "برشلونة يدرس خوض مباراة ودية في السلفادور... والقرار النهائي لفليك",
 "summary": "ذكر تقرير أن برشلونة يدرس خوض مباراة ودية في السلفادور بعد عرض من الدولة الواقعة في أمريكا الوسطى، وأن الفكرة نوقشت في اجتماع مجلس الإدارة اليوم الخميس دون اتفاق أو موعد محدد، وأن أي قرار بتنظيم ودية خارج البلاد يحتاج إلى موافقة هانسي فليك.",
 "body": [
  "يدرس برشلونة إمكان خوض مباراة ودية في السلفادور بعد تلقيه عرضًا من الدولة الواقعة في أمريكا الوسطى، بحسب ما نقله موقع بارسا يونيفرسال.",
  "وبحسب التقرير، نوقشت الفكرة في اجتماع مجلس الإدارة اليوم الخميس في مكاتب النادي، من دون التوصل إلى اتفاق، ولا يوجد حتى الآن موعد محدد للمباراة المحتملة.",
  "وأضاف التقرير أن الدولة الواقعة في أمريكا الوسطى متحمسة لاستقبال أحد أكثر الأندية شهرة في العالم، وأن الأمر يُنظر إليه كفرصة لجذب انتباه عالمي وإتاحة مشاهدة نجوم برشلونة للجماهير المحلية، مع قاعدة جماهيرية كبيرة للنادي هناك.",
  "لكن الاقتراح في مرحلة مبكرة جدًا، وقد ناقش المجلس الاحتمال بدل إقرار خطة ملموسة، وأي قرار بتنظيم ودية خارج البلاد يحتاج إلى موافقة المدرب هانسي فليك.",
  "ويولي فليك أهمية كبيرة لتعافي اللاعبين ويأخذ في الحسبان التزامات السفر التي قد تعطّل تحضير الفريق، كما أن المسافة إلى أمريكا الوسطى ستكون عاملًا مهمًا، إضافة إلى الحاجة إلى إيجاد نافذة مناسبة في تقويم مزدحم، بحسب التقرير.",
  "وحتى الآن يبقى السفر المحتمل مجرد فكرة قيد الدراسة: لا اتفاق بين الطرفين ولا موعد مؤكد، والمناقشة في اجتماع اليوم خطوة أولى لا التزامًا بتنظيم المباراة."
 ],
 "title_en": "Barcelona consider a friendly in El Salvador, with the final decision left to Flick",
 "summary_en": "A report said Barcelona are considering playing a friendly in El Salvador after a proposal from the Central American country, that the idea was discussed at Thursday's board meeting with no agreement or date, and that any overseas friendly needs Hansi Flick's approval.",
 "body_en": [
  "Barcelona are considering the possibility of playing a friendly in El Salvador after receiving a proposal from the Central American country, according to Barca Universal.",
  "The idea was discussed at Thursday's board meeting at the club's offices, with no agreement reached and no date set for a possible match, according to the report.",
  "The report said the Central American country is keen to host one of the world's most recognisable clubs, seeing it as a chance to attract global attention and let local supporters watch Barcelona's stars in person, with a large Barcelona fanbase there.",
  "The proposal is at a very early stage, with the board having discussed the possibility rather than approved a concrete plan, and any decision to organise an overseas friendly would require the approval of coach Hansi Flick.",
  "Flick places great importance on player recovery and is mindful of travel commitments that could disrupt the team's preparation, with the distance to Central America a significant factor, along with the need to find a suitable window in a crowded calendar, according to the report.",
  "For now a possible trip remains only an idea under consideration: no agreement between the parties and no confirmed date, with Thursday's discussion an initial step rather than a commitment to play the match."
 ],
 "title_fr": "Le Barça étudie un match amical au Salvador, la décision finale revenant à Flick",
 "summary_fr": "Un article indique que le Barça étudie la possibilité de jouer un match amical au Salvador après une proposition de ce pays d'Amérique centrale, que l'idée a été discutée lors de la réunion du conseil jeudi sans accord ni date, et que tout amical à l'étranger nécessite l'accord de Hansi Flick.",
 "body_fr": [
  "Le Barça étudie la possibilité de disputer un match amical au Salvador après avoir reçu une proposition de ce pays d'Amérique centrale, selon Barca Universal.",
  "L'idée a été discutée lors de la réunion du conseil d'administration de jeudi au siège du club, sans accord conclu ni date fixée pour un éventuel match, selon l'article.",
  "Le pays d'Amérique centrale souhaite accueillir l'un des clubs les plus connus au monde, y voyant une occasion d'attirer l'attention internationale et de permettre aux supporters locaux de voir les stars du Barça, avec une importante base de fans sur place.",
  "La proposition reste à un stade très précoce, le conseil ayant discuté de la possibilité plutôt qu'approuvé un plan concret, et toute décision d'organiser un amical à l'étranger nécessiterait l'accord de l'entraîneur Hansi Flick.",
  "Flick accorde une grande importance à la récupération des joueurs et tient compte des contraintes de déplacement qui pourraient perturber la préparation, la distance vers l'Amérique centrale étant un facteur important, tout comme la nécessité de trouver une fenêtre dans un calendrier chargé, selon l'article.",
  "Pour l'instant, un éventuel voyage reste une simple idée à l'étude : aucun accord entre les parties et aucune date confirmée, la discussion de jeudi étant une première étape et non un engagement à jouer ce match."
 ],
 "title_arz": "برشلونة بيدرس ماتش ودي في السلفادور... والقرار الأخير لفليك",
 "summary_arz": "تقرير قال إن برشلونة بيدرس يلعب ماتش ودي في السلفادور بعد عرض من البلد اللي في أمريكا الوسطى، وإن الفكرة اتناقشت في اجتماع مجلس الإدارة النهارده الخميس من غير اتفاق ولا موعد محدد، وإن أي قرار بتنظيم ودي بره البلاد محتاج موافقة هانسي فليك.",
 "body_arz": [
  "برشلونة بيدرس إمكان يلعب ماتش ودي في السلفادور بعد ما خد عرض من البلد اللي في أمريكا الوسطى، زي ما نقل موقع بارسا يونيفرسال.",
  "وحسب التقرير، الفكرة اتناقشت في اجتماع مجلس الإدارة النهارده الخميس في مكاتب النادي، من غير ما يوصلوا لاتفاق، ومفيش لحد دلوقتي موعد محدد للماتش المحتمل.",
  "والتقرير زاد إن البلد اللي في أمريكا الوسطى متحمس يستقبل واحد من أشهر أندية العالم، وإن الموضوع بيتشوف كفرصة تجذب انتباه عالمي وتخلي الجماهير المحلية تشوف نجوم برشلونة، مع قاعدة جماهيرية كبيرة للنادي هناك.",
  "بس الاقتراح لسه في مرحلة مبكرة جدًا، والمجلس ناقش الاحتمال بدل ما يقر خطة ملموسة، وأي قرار بتنظيم ودي بره البلاد محتاج موافقة المدرب هانسي فليك.",
  "وفليك بيدي أهمية كبيرة لتعافي اللاعبين وبياخد في حسابه التزامات السفر اللي ممكن تعطّل تحضير الفريق، وكمان المسافة لأمريكا الوسطى هتكون عامل مهم، غير الحاجة لإيجاد نافذة مناسبة في تقويم مزحوم، حسب التقرير.",
  "ولحد دلوقتي السفر المحتمل مجرد فكرة بتتدرس: مفيش اتفاق بين الطرفين ولا موعد مؤكد، والمناقشة في اجتماع النهارده خطوة أولى مش التزام بتنظيم الماتش."
 ],
 "title_ary": "برشلونة كيدرس يلعب ماتش ودي فالسالفادور... والقرار النهائي لفليك",
 "summary_ary": "تقرير قال بلي برشلونة كيدرس يلعب ماتش ودي فالسالفادور من بعد عرض من البلاد اللي فأمريكا الوسطى، وبلي الفكرة تناقشات فاجتماع مجلس الإدارة اليوم الخميس بلا اتفاق ولا موعد محدد، وبلي أي قرار باش ينظّم ودي برّا البلاد خاصو موافقة هانسي فليك.",
 "body_ary": [
  "برشلونة كيدرس إمكان يلعب ماتش ودي فالسالفادور من بعد ما خدا عرض من البلاد اللي فأمريكا الوسطى، حسب ما نقل موقع بارسا يونيفرسال.",
  "وحسب التقرير، الفكرة تناقشات فاجتماع مجلس الإدارة اليوم الخميس فمكاتب النادي، بلا ما يوصلو لاتفاق، وما كاينش دابا موعد محدد للماتش المحتمل.",
  "والتقرير زاد بلي البلاد اللي فأمريكا الوسطى متحمسة تستقبل واحد من أشهر أندية العالم، وبلي الأمر كيتشاف كفرصة باش تجذب انتباه عالمي وتخلي الجماهير المحلية تشوف نجوم برشلونة، مع قاعدة جماهيرية كبيرة ديال النادي تما.",
  "ولكن الاقتراح باقي فمرحلة مبكرة بزاف، والمجلس ناقش الاحتمال بدل ما يقرر خطة ملموسة، وأي قرار باش ينظّم ودي برّا البلاد خاصو موافقة المدرب هانسي فليك.",
  "وفليك كيعطي أهمية كبيرة للتعافي ديال اللاعبين وكياخد فالحساب التزامات السفر اللي ممكن تعطّل التحضير ديال الفريق، وحتى المسافة لأمريكا الوسطى غادي تكون عامل مهم، زيادة على الحاجة باش يتلقى نافذة مناسبة فتقويم عامر، حسب التقرير.",
  "ودابا السفر المحتمل باقي غير فكرة كتدرس: ما كاين حتى اتفاق بين الطرفين ولا موعد مؤكد، والمناقشة فاجتماع اليوم خطوة أولى ماشي التزام باش ينظّم الماتش."
 ],
 "title_arq": "برشلونة يدرس يلعب ماتش ودي في السالفادور... والقرار النهائي لفليك",
 "summary_arq": "تقرير قال بلي برشلونة يدرس يلعب ماتش ودي في السالفادور من بعد عرض من البلاد اللي في أمريكا الوسطى، وبلي الفكرة تناقشت في اجتماع مجلس الإدارة اليوم الخميس بلا اتفاق ولا موعد محدد، وبلي أي قرار باش ينظّم ودي برّا البلاد يحتاج موافقة هانسي فليك.",
 "body_arq": [
  "برشلونة يدرس إمكان يلعب ماتش ودي في السالفادور من بعد ما خذا عرض من البلاد اللي في أمريكا الوسطى، حسب ما نقل موقع بارسا يونيفرسال.",
  "وحسب التقرير، الفكرة تناقشت في اجتماع مجلس الإدارة اليوم الخميس في مكاتب النادي، بلا ما يوصلو لاتفاق، وما كاينش درك موعد محدد للماتش المحتمل.",
  "والتقرير زاد بلي البلاد اللي في أمريكا الوسطى متحمسة تستقبل واحد من أشهر أندية العالم، وبلي الأمر يتشاف كفرصة باش تجذب انتباه عالمي وتخلي الجماهير المحلية تشوف نجوم برشلونة، مع قاعدة جماهيرية كبيرة تاع النادي تما.",
  "بصح الاقتراح باقي في مرحلة مبكرة بزاف، والمجلس ناقش الاحتمال بدل ما يقرر خطة ملموسة، وأي قرار باش ينظّم ودي برّا البلاد يحتاج موافقة المدرب هانسي فليك.",
  "وفليك يعطي أهمية كبيرة للتعافي تاع اللاعبين وياخذ في الحساب التزامات السفر اللي ممكن تعطّل التحضير تاع الفريق، وحتى المسافة لأمريكا الوسطى غادي تكون عامل مهم، زيادة على الحاجة باش يتلقى نافذة مناسبة في تقويم عامر، حسب التقرير.",
  "ودرك السفر المحتمل باقي غير فكرة تتدرس: ما كاين حتى اتفاق بين الطرفين ولا موعد مؤكد، والمناقشة في اجتماع اليوم خطوة أولى ماشي التزام باش ينظّم الماتش."
 ],
}

d['news'].insert(0, art)
d['photos']['cn381'] = {
 "src": "photos/cn381.jpg",
 "alt": "ملعب ماغيكو غونزاليس في سان سلفادور",
 "pos": "50% 50%",
 "who": "ملعب ماغيكو غونزاليس في سان سلفادور (صورة من الأرشيف)",
 "who_en": "Estadio Magico Gonzalez in San Salvador (archive photo)",
 "who_fr": "L'Estadio Magico Gonzalez à San Salvador (photo d'archive)",
 "author": "Mario Pleitez, Wikimedia Commons",
 "author_en": "Mario Pleitez, Wikimedia Commons",
 "license": "CC BY 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:Estadio_M%C3%A1gico_Gonzalez.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
