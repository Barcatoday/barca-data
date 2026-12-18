import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "417",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T14:30:00Z",
 "photo": "cn417",
 "source": "بارسا يونيفرسال",
 "title": "فليك يعيد اختراع اللاعبين: 13 من 20 أساسيًا لعبوا في مراكز مختلفة هذا الموسم",
 "summary": "ذكر موقع «بارسا يونيفرسال» في تحليل أن 13 لاعبًا من أصل 20 يعتمد عليهم هانزي فليك بانتظام لعبوا في مراكز مختلفة هذا الموسم، وأن المدرب الألماني نقل رافينيا إلى قلب الهجوم (27 هدفًا وأربع تمريرات حاسمة في أول 21 مباراة في المركز) وكانسيلو إلى الجناح وتشافي إسبارت إلى الظهير الأيسر وجيرارد مارتين إلى قلب الدفاع وإريك غارسيا إلى كل مركز في الدفاع.",
 "body": [
  "ذكر موقع «بارسا يونيفرسال» في تحليل أن تأثير هانزي فليك في برشلونة لا يُقاس بالألقاب وحدها، بل بقدرته على إيجاد أدوار جديدة للاعبين وتطوير خرّيجي لا ماسيا واستخراج المزيد من الموارد المتاحة، وأن هذا النهج ناتج في جزء كبير منه عن القيود المالية في سوق الانتقالات.",
  "وأوضح أن 13 لاعبًا من أصل 20 يعتمد عليهم فليك بانتظام لعبوا في مراكز مختلفة هذا الموسم، وأن فرينكي دي يونغ وبريان فارينياس لعبا خارج مركزيهما الطبيعيين في الوسط، قبل أن يعرض خمس حالات تشرح الفكرة.",
  "وأشار إلى أن أبرز التجارب نقل رافينيا من الجناح إلى قلب الهجوم بعد تعذّر التعاقد مع مهاجم صريح الصيف الماضي، وأن المدرب جرّبه في المركز التاسع خلال التحضير، وأن البرازيلي سجل 27 هدفًا وقدم أربع تمريرات حاسمة في أول 21 مباراة له في الدور هذا الموسم.",
  "وأضاف أن جواو كانسيلو خرج من ترتيب الظهيرين الأيسرين هذا الموسم ولُعب جناحًا أيسر، وأنه قدّم أربع تمريرات حاسمة في مباراتي ملقة وسرقسطة الأخيرتين، ما يجعله منافسًا لأنتوني غوردون وقد يقلل الحاجة إلى تعزيز هجومي إضافي.",
  "وذكر أن تشافي إسبارت تكوّن لاعب وسط مدافع ثم انتقل إلى الظهير الأيمن بسبب الإصابات في فرق الشبان، قبل أن يثق به فليك في الجهة اليسرى رغم وجود بالدي وكانسيلو، وأن قدمه اليمنى لم تمنعه من النجاح هناك بفضل وعيه وتمريره ودخوله إلى المناطق الوسطى كظهير مقلوب، وأنه جمع ثماني مشاركات أساسية في الدوري قبل أن توقفه الإصابة.",
  "وأشار إلى أن جيرارد مارتين تحول من الظهير الأيسر إلى قلب دفاع بعد رحيل إينيغو مارتينيث، وأن التجربة بدأت في موسم 2025-2026 وأُثيرت خلال جولة الفريق في كوريا الجنوبية، وأن قدمه اليسرى تمنح التوازن في قلب الدفاع مع احتفاظ الفريق بعمق في الجهة اليسرى، بينما يبقى إريك غارسيا المثال الأبرز على المرونة إذ يُستخدم في الظهير الأيمن والأيسر وفي الوسط المدافع إضافة إلى مركزه الأصلي في قلب الدفاع."
 ],
 "title_en": "Flick reinventing players: 13 of 20 regulars have played in different positions this season",
 "summary_en": "Barca Universal said in an analysis that 13 of the 20 players Hansi Flick uses regularly have operated in different positions this season, with the German moving Raphinha to centre-forward (27 goals and four assists in his first 21 games in the role), Cancelo to the wing, Xavi Espart to left-back, Gerard Martin to centre-back and Eric Garcia to every role in defence.",
 "body_en": [
  "Barca Universal said in an analysis that Hansi Flick's impact at Barcelona will not be measured by trophies alone but by his ability to find new roles for players, develop La Masia graduates and extract more from the resources available, an approach driven in large part by the club's financial limits in the transfer market.",
  "It noted that 13 of the 20 players Flick uses regularly have operated in different positions this season, with Frenkie de Jong and Brian Farinas playing outside their natural midfield roles, before setting out five cases that explain the idea.",
  "It said the most significant experiment moved Raphinha from the wing to centre-forward after the club failed to sign an out-and-out striker last summer, that Flick tested him as a No. 9 in pre-season, and that the Brazilian has scored 27 goals and provided four assists in his first 21 matches in the role this season.",
  "It added that Joao Cancelo has dropped down the left-back pecking order and been deployed as a left winger, supplying four assists across the last two matches against Malaga and Zaragoza, which puts him in competition with Anthony Gordon and could reduce the need for extra attacking depth.",
  "It said Xavi Espart developed as a holding midfielder and moved to right-back because of injuries in the youth teams before Flick trusted him on the left despite having Balde and Cancelo available, that his right foot has not stopped him succeeding there thanks to his awareness, passing and movement into central areas as an inverted full-back, and that he made eight La Liga starts before injury interrupted him.",
  "It noted that Gerard Martin moved from left-back to centre-back after Inigo Martinez left, an experiment that began in the 2025-26 season and was reportedly explored on the club's tour of South Korea, with his left foot giving balance in central defence while keeping depth on the left, and that Eric Garcia remains the clearest example of flexibility, used at right-back, left-back and in defensive midfield as well as his natural centre-back role."
 ],
 "title_fr": "Flick réinvente ses joueurs : 13 des 20 titulaires ont évolué à des postes différents cette saison",
 "summary_fr": "Le site Barca Universal explique dans une analyse que 13 des 20 joueurs utilisés régulièrement par Hansi Flick ont évolué à des postes différents cette saison, l'Allemand ayant déplacé Raphinha en avant-centre (27 buts et quatre passes décisives lors de ses 21 premiers matches au poste), Cancelo sur l'aile, Xavi Espart au poste d'arrière gauche, Gerard Martin en défense centrale et Eric Garcia à tous les postes de la défense.",
 "body_fr": [
  "Le site Barca Universal explique dans une analyse que l'impact de Hansi Flick à Barcelone ne se mesurera pas seulement aux trophées mais à sa capacité à trouver de nouveaux rôles aux joueurs, à faire progresser les jeunes de La Masia et à tirer davantage des ressources disponibles, une approche largement dictée par les limites financières du club sur le marché.",
  "Il note que 13 des 20 joueurs utilisés régulièrement par Flick ont évolué à des postes différents cette saison, Frenkie de Jong et Brian Fariñas ayant joué en dehors de leurs rôles naturels au milieu, avant de détailler cinq cas qui expliquent la démarche.",
  "Il indique que l'expérience la plus marquante a déplacé Raphinha de l'aile à l'avant-centre après l'échec du recrutement d'un attaquant de pointe l'été dernier, que Flick l'a testé en numéro 9 pendant la préparation, et que le Brésilien a marqué 27 buts et délivré quatre passes décisives lors de ses 21 premiers matches au poste cette saison.",
  "Il ajoute que Joao Cancelo est descendu dans la hiérarchie des arrières gauches et a été utilisé comme ailier gauche, avec quatre passes décisives lors des deux derniers matches contre Malaga et Saragosse, ce qui le met en concurrence avec Anthony Gordon et pourrait réduire le besoin de renfort offensif.",
  "Il précise que Xavi Espart a été formé comme milieu défensif puis est passé arrière droit à cause des blessures dans les équipes de jeunes avant que Flick ne lui fasse confiance à gauche malgré la présence de Balde et Cancelo, que son pied droit ne l'a pas empêché d'y réussir grâce à sa lecture, sa passe et ses déplacements dans l'axe comme arrière inversé, et qu'il avait huit titularisations en Liga avant que la blessure ne l'arrête.",
  "Il note que Gerard Martin est passé d'arrière gauche à défenseur central après le départ d'Iñigo Martínez, une expérience lancée lors de la saison 2025-2026 et évoquée pendant la tournée du club en Corée du Sud, son pied gauche apportant l'équilibre dans l'axe tout en conservant de la profondeur à gauche, et qu'Eric Garcia reste l'exemple le plus net de polyvalence, utilisé à droite, à gauche et en milieu défensif en plus de son poste naturel de défenseur central."
 ],
 "title_arz": "فليك بيعيد اختراع اللاعيبة: 13 من 20 أساسي لعبوا في مراكز مختلفة الموسم ده",
 "summary_arz": "موقع «بارسا يونيفرسال» قال في تحليل إن 13 لاعب من أصل 20 هانزي فليك بيعتمد عليهم بانتظام لعبوا في مراكز مختلفة الموسم ده، وإن المدرب الألماني نقل رافينيا لقلب الهجوم (27 هدف وأربع تمريرات حاسمة في أول 21 ماتش في المركز) وكانسيلو للجناح وتشافي إسبارت للظهير الشمال وجيرارد مارتين لقلب الدفاع وإريك غارسيا لكل مركز في الدفاع.",
 "body_arz": [
  "موقع «بارسا يونيفرسال» قال في تحليل إن تأثير هانزي فليك في برشلونة مش بيتقاس بالألقاب بس، لكن بقدرته على إيجاد أدوار جديدة للاعيبة وتطوير خرّيجي لا ماسيا واستخراج أكتر من الموارد المتاحة، وإن الطريقة دي ناتجة في جزء كبير منها عن القيود المالية في سوق الانتقالات.",
  "ووضّح إن 13 لاعب من أصل 20 هانزي فليك بيعتمد عليهم بانتظام لعبوا في مراكز مختلفة الموسم ده، وإن فرينكي دي يونغ وبريان فارينياس لعبوا بره مركزيهم الطبيعي في الوسط، قبل ما يعرض خمس حالات بتشرح الفكرة.",
  "وأشار إن أبرز التجارب نقل رافينيا من الجناح لقلب الهجوم بعد ما التعاقد مع مهاجم صريح ما تمش الصيف اللي فات، وإن المدرب جرّبه في المركز التاسع في التحضير، وإن البرازيلي سجل 27 هدف وقدّم أربع تمريرات حاسمة في أول 21 ماتش ليه في المركز الموسم ده.",
  "وزاد إن جواو كانسيلو خرج من ترتيب الظهيرين الشمال الموسم ده واتلعب جناح شمال، وإنه قدّم أربع تمريرات حاسمة في ماتشات ملقة وسرقسطة الأخيرة، وده بيخليه منافس لأنتوني غوردون وممكن يقلل الحاجة لتعزيز هجومي إضافي.",
  "وذكر إن تشافي إسبارت اتكوّن لاعب وسط مدافع وبعدها انتقل للظهير اليمين بسبب الإصابات في فرق الشبان، قبل ما فليك يثق بيه في الجهة الشمال رغم وجود بالدي وكانسيلو، وإن قدمه اليمين ما منعتهوش من النجاح هناك بفضل وعيه وتمريره ودخوله للمناطق الوسطى كظهير مقلوب، وإنه جمع تمن مشاركات أساسية في الدوري قبل ما الإصابة توقفه.",
  "وأشار إن جيرارد مارتين اتحول من الظهير الشمال لقلب دفاع بعد رحيل إينيغو مارتينيث، وإن التجربة بدأت في موسم 2025-2026 واتكلموا عنها في جولة الفريق في كوريا الجنوبية، وإن قدمه الشمال بتدي التوازن في قلب الدفاع مع احتفاظ الفريق بعمق في الجهة الشمال، بينما إريك غارسيا فاضل المثال الأبرز على المرونة لأنه بيتلعب في الظهير اليمين والشمال وفي الوسط المدافع جانب مركزه الأصلي في قلب الدفاع."
 ],
 "title_ary": "فليك كيعاود يخترع اللاعبين: 13 من 20 أساسي لعبو فمراكز مختلفة هاد الموسم",
 "summary_ary": "موقع «بارسا يونيفرسال» قال فتحليل بلي 13 لاعب من أصل 20 هانزي فليك كيعوّل عليهم بانتظام لعبو فمراكز مختلفة هاد الموسم، وبلي المدرب الألماني نقل رافينيا لقلب الهجوم (27 هدف وأربع تمريرات حاسمة فأول 21 ماتش فالمركز) وكانسيلو للجناح وتشافي إسبارت للظهير اليسار وجيرارد مارتين لقلب الدفاع وإريك غارسيا لكل مركز فالديفاع.",
 "body_ary": [
  "موقع «بارسا يونيفرسال» قال فتحليل بلي تأثير هانزي فليك فبرشلونة ماشي كيتقاس غير بالألقاب، ولكن بقدرتو على إيجاد أدوار جديدة للاعبين وتطوير خرّيجي لا ماسيا واستخراج أكثر من الموارد المتاحة، وبلي هاد الطريقة ناتجة فجزء كبير منها على القيود المالية فسوق الانتقالات.",
  "ووضّح بلي 13 لاعب من أصل 20 هانزي فليك كيعوّل عليهم بانتظام لعبو فمراكز مختلفة هاد الموسم، وبلي فرينكي دي يونغ وبريان فارينياس لعبو برا مركزيهم الطبيعي فالوسط، قبل ما يعرض خمس حالات كتشرح الفكرة.",
  "وأشار بلي أبرز التجارب نقل رافينيا من الجناح لقلب الهجوم من بعد ما التعاقد مع مهاجم صريح ما تمش الصيف اللي فات، وبلي المدرب جرّبو فالمركز التاسع فالتحضير، وبلي البرازيلي سجل 27 هدف وقدّم أربع تمريرات حاسمة فأول 21 ماتش ليه فالمركز هاد الموسم.",
  "وزاد بلي جواو كانسيلو خرج من ترتيب الظهيرين اليسار هاد الموسم وتلعب جناح يسار، وبلي قدّم أربع تمريرات حاسمة فماتشات ملقة وسرقسطة الأخيرة، وهادشي كيخليه منافس لأنتوني غوردون وممكن ينقص الحاجة لتعزيز هجومي إضافي.",
  "وذكر بلي تشافي إسبارت تكوّن لاعب وسط مدافع ومن بعد انتقل للظهير اليمين بسبب الإصابات ففرق الشبان، قبل ما فليك يثق بيه فالجهة اليسار رغم وجود بالدي وكانسيلو، وبلي قدمو اليمين ما منعتوش من النجاح تما بفضل وعيو وتمريرو ودخولو للمناطق الوسطى كظهير مقلوب، وبلي جمع تمنية مشاركات أساسية فالدوري قبل ما الإصابة توقفو.",
  "وأشار بلي جيرارد مارتين تحول من الظهير اليسار لقلب دفاع من بعد رحيل إينيغو مارتينيث، وبلي التجربة بدأت فموسم 2025-2026 وتهدر عليها فجولة الفريق فكوريا الجنوبية، وبلي قدمو اليسار كتعطي التوازن فقلب الدفاع مع احتفاظ الفريق بعمق فالجهة اليسار، بينما إريك غارسيا باقي المثال الأبرز على المرونة حيت كيتلعب فالظهير اليمين واليسار وفالوسط المدافع حدا مركزو الأصلي فقلب الدفاع."
 ],
 "title_arq": "فليك يعاود يخترع اللاعبين: 13 من 20 أساسي لعبو في مراكز مختلفة هاد الموسم",
 "summary_arq": "موقع «بارسا يونيفرسال» قال في تحليل بلي 13 لاعب من أصل 20 هانزي فليك يعوّل عليهم بانتظام لعبو في مراكز مختلفة هاد الموسم، وبلي المدرب الألماني نقل رافينيا لقلب الهجوم (27 هدف وأربع تمريرات حاسمة في أول 21 ماتش في المركز) وكانسيلو للجناح وتشافي إسبارت للظهير اليسار وجيرارد مارتين لقلب الدفاع وإريك غارسيا لكل مركز في الدفاع.",
 "body_arq": [
  "موقع «بارسا يونيفرسال» قال في تحليل بلي تأثير هانزي فليك في برشلونة ماشي يتقاس غير بالألقاب، ولكن بقدرتو على إيجاد أدوار جديدة للاعبين وتطوير خرّيجي لا ماسيا واستخراج أكثر من الموارد المتاحة، وبلي هاد الطريقة ناتجة في جزء كبير منها على القيود المالية في سوق الانتقالات.",
  "ووضّح بلي 13 لاعب من أصل 20 هانزي فليك يعوّل عليهم بانتظام لعبو في مراكز مختلفة هاد الموسم، وبلي فرينكي دي يونغ وبريان فارينياس لعبو برا مركزيهم الطبيعي في الوسط، قبل ما يعرض خمس حالات تشرح الفكرة.",
  "وأشار بلي أبرز التجارب نقل رافينيا من الجناح لقلب الهجوم من بعد ما التعاقد مع مهاجم صريح ما تمش الصيف اللي فات، وبلي المدرب جرّبو في المركز التاسع في التحضير، وبلي البرازيلي سجل 27 هدف وقدّم أربع تمريرات حاسمة في أول 21 ماتش ليه في المركز هاد الموسم.",
  "وزاد بلي جواو كانسيلو خرج من ترتيب الظهيرين اليسار هاد الموسم وتلعب جناح يسار، وبلي قدّم أربع تمريرات حاسمة في ماتشات ملقة وسرقسطة الأخيرة، وهادشي يخليه منافس لأنتوني غوردون وممكن ينقص الحاجة لتعزيز هجومي إضافي.",
  "وذكر بلي تشافي إسبارت تكوّن لاعب وسط مدافع ومن بعد انتقل للظهير اليمين بسبب الإصابات في فرق الشبان، قبل ما فليك يثق بيه في الجهة اليسار رغم وجود بالدي وكانسيلو، وبلي قدمو اليمين ما منعتوش من النجاح تما بفضل وعيو وتمريرو ودخولو للمناطق الوسطى كظهير مقلوب، وبلي جمع تمنية مشاركات أساسية في الدوري قبل ما الإصابة توقفو.",
  "وأشار بلي جيرارد مارتين تحول من الظهير اليسار لقلب دفاع من بعد رحيل إينيغو مارتينيث، وبلي التجربة بدأت في موسم 2025-2026 وتهدر عليها في جولة الفريق في كوريا الجنوبية، وبلي قدمو اليسار تعطي التوازن في قلب الدفاع مع احتفاظ الفريق بعمق في الجهة اليسار، بينما إريك غارسيا باقي المثال الأبرز على المرونة حيت يتلعب في الظهير اليمين واليسار وفي الوسط المدافع حدا مركزو الأصلي في قلب الدفاع."
 ],
}

d['news'].insert(0, art)
d['photos']['cn417'] = {
 "src": "photos/cn417.jpg",
 "alt": "كؤوس أوروبا في متحف النادي، صورة توضيحية",
 "pos": "50% 50%",
 "who": "كؤوس أوروبا في متحف النادي (صورة توضيحية)",
 "who_en": "The European Cups in the club museum (illustrative photo)",
 "who_fr": "Les Coupes d’Europe au musée du club (photo d’illustration)",
 "author": "Dr Salvus",
 "author_en": "Dr Salvus",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Dr_Salvus%27_Camp_Nou_Tour_19_July_2022_12.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
