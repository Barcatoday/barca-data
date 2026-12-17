import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

a384 = {
 "id": "384",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-17T21:55:00Z",
 "photo": "cn384",
 "source": "موندو ديبورتيفو",
 "title": "كأس الملك: قرعة ثمن النهائي الجمعة... وبرشلونة يواجه أحد أندية الدرجة الأولى الفيدرالية",
 "summary": "ذكرت «موندو ديبورتيفو» أن قرعة ثمن نهائي كأس الملك تُجرى الجمعة عند الواحدة بعد الظهر بتوقيت إسبانيا، وإن الفرق المشاركة في كأس السوبر ستواجه أندية من درجة أدنى، ما يعني أن برشلونة سيلاقي أوروبا أو أنتقيرا أو رايو ماخاداهوندا من الدرجة الأولى الفيدرالية، على أن تُقام المباراة في 5 أو 6 أو 7 يناير.",
 "body": [
  "تُجرى قرعة ثمن نهائي كأس الملك يوم الجمعة عند الواحدة بعد الظهر بتوقيت إسبانيا، أي الثالثة بعد الظهر بتوقيت مكة، بحسب ما ذكرته «موندو ديبورتيفو».",
  "وأوضحت الصحيفة أن القرعة ستكون مشروطة مرة أخرى، بحيث يواجه الفرق الأربعة المشاركة في كأس السوبر الإسباني، وهي برشلونة وريال مدريد وأتلتيكو مدريد وريال سوسييداد، أندية من درجة أدنى، وتحديدًا واحدًا من أندية الدرجة الأولى الفيدرالية الثلاثة: أوروبا وأنتقيرا ورايو ماخاداهوندا.",
  "وأضافت أن الفريق الذي لن يواجه أحد أندية الدرجة الأولى الفيدرالية سيلاقي فريقًا من دوري الدرجة الثانية، مثل كاستيون وسبورتنغ وتينيريفي، وأن أندية الدرجة الأولى المتبقية، وهي ريال بيتيس وإشبيلية وألافيس وفالنسيا وديبورتيفو وأتلتيك بلباو، ستواجه بعضها في بقية المواجهات.",
  "وتُقام مباريات ثمن النهائي في 5 أو 6 أو 7 يناير، بحسب الصحيفة."
 ],
 "title_en": "Copa del Rey: round-of-16 draw on Friday, with Barcelona to face a Primera Federación side",
 "summary_en": "Mundo Deportivo reported that the Copa del Rey round-of-16 draw is held on Friday at 1pm Spanish time, that the four Supercopa teams will be paired with lower-division opponents, meaning Barcelona will face Europa, Antequera or Rayo Majadahonda of the Primera Federación, and that the tie will be played on 5, 6 or 7 January.",
 "body_en": [
  "The Copa del Rey round-of-16 draw is held on Friday at 1pm Spanish time, 3pm Mecca time, according to Mundo Deportivo.",
  "The newspaper said the draw will again be conditioned so that the four teams playing the Spanish Supercopa, Barcelona, Real Madrid, Atlético Madrid and Real Sociedad, face lower-division opponents, specifically one of the three Primera Federación sides: Europa, Antequera and Rayo Majadahonda.",
  "It added that the team not drawn against a Primera Federación side will face a Segunda División club such as Castellón, Sporting or Tenerife, and that the remaining top-flight clubs, Real Betis, Sevilla, Alavés, Valencia, Deportivo and Athletic, will face each other.",
  "The round-of-16 ties will be played on 5, 6 or 7 January, according to the newspaper."
 ],
 "title_fr": "Coupe du Roi : tirage des huitièmes vendredi, avec un adversaire de Primera Federación pour le Barça",
 "summary_fr": "Mundo Deportivo indique que le tirage des huitièmes de finale de la Coupe du Roi a lieu vendredi à 13 heures, heure espagnole, que les quatre équipes de la Supercoupe affronteront des adversaires de division inférieure, ce qui signifie que le Barça affrontera Europa, Antequera ou Rayo Majadahonda, et que la rencontre se jouera les 5, 6 ou 7 janvier.",
 "body_fr": [
  "Le tirage des huitièmes de finale de la Coupe du Roi a lieu vendredi à 13 heures, heure espagnole, soit 15 heures à La Mecque, selon Mundo Deportivo.",
  "Le journal précise que le tirage sera de nouveau conditionné pour que les quatre équipes disputant la Supercoupe d'Espagne, Barcelone, le Real Madrid, l'Atlético Madrid et la Real Sociedad, affrontent des adversaires de division inférieure, en l'occurrence l'une des trois équipes de Primera Federación : Europa, Antequera et Rayo Majadahonda.",
  "Il ajoute que l'équipe qui ne sera pas opposée à un club de Primera Federación affrontera une formation de Segunda División comme Castellón, Sporting ou Tenerife, et que les autres clubs de première division, le Betis, Séville, Alavés, Valence, Deportivo et l'Athletic, se rencontreront entre eux.",
  "Les matches des huitièmes se joueront les 5, 6 ou 7 janvier, selon le journal."
 ],
 "title_arz": "كأس الملك: قرعة دور الـ16 الجمعة... وبرشلونة هيلاقي فريق من الدرجة الأولى الفيدرالية",
 "summary_arz": "«موندو ديبورتيفو» قالت إن قرعة دور الـ16 في كأس الملك هتتعمل الجمعة الساعة 1 الضهر بتوقيت إسبانيا، وإن الفرق اللي بتلعب السوبر هتلاقي فرق من درجة أقل، وده معناه إن برشلونة هيلاقي أوروبا أو أنتقيرا أو رايو ماخاداهوندا من الدرجة الأولى الفيدرالية، والماتش هيتلعب 5 أو 6 أو 7 يناير.",
 "body_arz": [
  "قرعة دور الـ16 في كأس الملك هتتعمل يوم الجمعة الساعة 1 الضهر بتوقيت إسبانيا، يعني 3 العصر بتوقيت مكة، حسب ما قالت «موندو ديبورتيفو».",
  "والصحيفة وضّحت إن القرعة هتكون مشروطة تاني، بحيث الفرق الأربعة اللي بتلعب كأس السوبر الإسباني، وهم برشلونة وريال مدريد وأتلتيكو مدريد وريال سوسييداد، يلاقوا فرق من درجة أقل، وتحديدًا واحد من فرق الدرجة الأولى الفيدرالية التلاتة: أوروبا وأنتقيرا ورايو ماخاداهوندا.",
  "وزادت إن الفريق اللي مش هيلاقي فريق من الدرجة الأولى الفيدرالية هيلاقي فريق من الدرجة التانية، زي كاستيون وسبورتنغ وتينيريفي، وإن باقي فرق الدرجة الأولى، وهم ريال بيتيس وإشبيلية وألافيس وفالنسيا وديبورتيفو وأتلتيك بلباو، هيلاقوا بعض في باقي المواجهات.",
  "وماتشات دور الـ16 هتتلعب 5 أو 6 أو 7 يناير، حسب الصحيفة."
 ],
 "title_ary": "كأس الملك: قرعة دور الـ16 نهار الجمعة... وبرشلونة غادي يلاقي فريق من الدرجة الأولى الفيدرالية",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي قرعة دور الـ16 فكأس الملك غادي تتدار نهار الجمعة فالساعة 1 دالنص النهار بتوقيت إسبانيا، وبلي الفرق اللي كتلقب فالسوبر غادي يلاقيو فرق من درجة أقل، وهادشي كيعني بلي برشلونة غادي يلاقي أوروبا ولا أنتقيرا ولا رايو ماخاداهوندا من الدرجة الأولى الفيدرالية، والماتش غادي يتلعب 5 ولا 6 ولا 7 يناير.",
 "body_ary": [
  "قرعة دور الـ16 فكأس الملك غادي تتدار نهار الجمعة فالساعة 1 دالنص النهار بتوقيت إسبانيا، يعني 3 دالعشية بتوقيت مكة، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال وضحات بلي القرعة غادي تكون مشروطة مرة أخرى، بحيث الفرق الأربعة اللي كتلقب فكأس السوبر الإسباني، وهوما برشلونة وريال مدريد وأتلتيكو مدريد وريال سوسييداد، غادي يلاقيو فرق من درجة أقل، وبالضبط واحد من فرق الدرجة الأولى الفيدرالية التلاتة: أوروبا وأنتقيرا ورايو ماخاداهوندا.",
  "وزادت بلي الفريق اللي ماشي غادي يلاقي فريق من الدرجة الأولى الفيدرالية غادي يلاقي فريق من الدرجة الثانية، بحال كاستيون وسبورتنغ وتينيريفي، وبلي باقي فرق الدرجة الأولى، وهوما ريال بيتيس وإشبيلية وألافيس وفالنسيا وديبورتيفو وأتلتيك بلباو، غادي يلاقيو بعضياتهم فباقي المواجهات.",
  "وماتشات دور الـ16 غادي يتلعبو 5 ولا 6 ولا 7 يناير، حسب الجورنال."
 ],
 "title_arq": "كأس الملك: قرعة دور الـ16 نهار الجمعة... وبرشلونة غادي يلاقي فريق من الدرجة الأولى الفيدرالية",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي قرعة دور الـ16 في كأس الملك غادي تتدار نهار الجمعة في الساعة 1 تاع النص النهار بتوقيت إسبانيا، وبلي الفرق اللي تلعب السوبر غادي تلاقي فرق من درجة أقل، وهادشي يعطي بلي برشلونة غادي يلاقي أوروبا ولا أنتقيرا ولا رايو ماخاداهوندا من الدرجة الأولى الفيدرالية، والماتش غادي يتلعب 5 ولا 6 ولا 7 جانفي.",
 "body_arq": [
  "قرعة دور الـ16 في كأس الملك غادي تتدار نهار الجمعة في الساعة 1 تاع النص النهار بتوقيت إسبانيا، يعني 3 تاع العشية بتوقيت مكة، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال وضحت بلي القرعة غادي تكون مشروطة مرة أخرى، بحيث الفرق الأربعة اللي تلعب كأس السوبر الإسباني، وهوما برشلونة وريال مدريد وأتلتيكو مدريد وريال سوسييداد، غادي تلاقي فرق من درجة أقل، وبالضبط واحد من فرق الدرجة الأولى الفيدرالية التلاتة: أوروبا وأنتقيرا ورايو ماخاداهوندا.",
  "وزادت بلي الفريق اللي ماشي غادي يلاقي فريق من الدرجة الأولى الفيدرالية غادي يلاقي فريق من الدرجة الثانية، بحال كاستيون وسبورتنغ وتينيريفي، وبلي باقي فرق الدرجة الأولى، وهوما ريال بيتيس وإشبيلية وألافيس وفالنسيا وديبورتيفو وأتلتيك بلباو، غادي يلاقيو بعضاهم في باقي المواجهات.",
  "وماتشات دور الـ16 غادي يتلعبو 5 ولا 6 ولا 7 جانفي، حسب الجورنال."
 ],
}

a385 = {
 "id": "385",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-17T21:49:30Z",
 "photo": "cn385",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: لابورتا يجمع فرق النادي في عشاء عيد الميلاد التقليدي",
 "summary": "ذكرت «موندو ديبورتيفو» أن رئيس برشلونة خوان لابورتا استضاف العشاء التقليدي لعيد الميلاد في صالة بالاو بلوغرانا، بحضور لاعبي الفريق الأول للرجال والفريق الأول للنساء وبقية رياضيّي الفرق المحترفة والموظفين وأعضاء المجلس، وأنه وجّه في كلمته رسالة طموحة تجاه عام 2027.",
 "body": [
  "استضاف رئيس برشلونة خوان لابورتا العشاء التقليدي لعيد الميلاد في صالة بالاو بلوغرانا، بحسب ما ذكرته «موندو ديبورتيفو».",
  "وجمع العشاء لاعبي الفريق الأول للرجال والفريق الأول للنساء مع بقية رياضيّي الفرق المحترفة في النادي، إلى جانب الموظفين وأعضاء مجلس الإدارة.",
  "ووجّه لابورتا في كلمته رسالة وصفها التقرير بأنها طموحة جدًا تجاه عام 2027 الذي يقترب، من دون أن ينشر تفاصيلها.",
  "ووصفت الصحيفة الأمسية بأنها «عشاء أخوّة» بمناسبة عيد الميلاد، ونشرت مجموعة صور منها."
 ],
 "title_en": "Barcelona: Laporta gathers the club's teams for the traditional Christmas dinner",
 "summary_en": "Mundo Deportivo reported that Barcelona president Joan Laporta hosted the club's traditional Christmas dinner at the Palau Blaugrana, with the men's and women's first-team players joined by the club's other professional athletes, staff and board members, and that he delivered an ambitious message about 2027.",
 "body_en": [
  "Barcelona president Joan Laporta hosted the club's traditional Christmas dinner at the Palau Blaugrana, according to Mundo Deportivo.",
  "The dinner brought together the men's and women's first-team players with the club's other professional athletes, along with staff and board members.",
  "In his speech Laporta delivered a message the report described as very ambitious about the approaching year 2027, without publishing its details.",
  "The newspaper described the evening as a Christmas dinner of togetherness and published a gallery of photographs from it."
 ],
 "title_fr": "Barcelone : Laporta réunit les équipes du club pour le dîner de Noël traditionnel",
 "summary_fr": "Mundo Deportivo rapporte que le président du Barça, Joan Laporta, a organisé le dîner de Noël traditionnel du club au Palau Blaugrana, en présence des joueurs des équipes premières masculine et féminine, des autres sportifs professionnels du club, du personnel et des membres du conseil d'administration, et qu'il a adressé un message ambitieux pour 2027.",
 "body_fr": [
  "Le président du Barça, Joan Laporta, a organisé le dîner de Noël traditionnel du club au Palau Blaugrana, selon Mundo Deportivo.",
  "Le dîner a réuni les joueurs des équipes premières masculine et féminine avec les autres sportifs professionnels du club, ainsi que le personnel et les membres du conseil d'administration.",
  "Dans son discours, Laporta a adressé un message que l'article qualifie de très ambitieux pour l'année 2027 qui approche, sans en publier les détails.",
  "Le journal décrit la soirée comme un dîner de Noël de fraternité et publie une galerie de photos."
 ],
 "title_arz": "برشلونة: لابورتا جمع فرق النادي في عشاء الكريسماس التقليدي",
 "summary_arz": "«موندو ديبورتيفو» قالت إن رئيس برشلونة خوان لابورتا استضاف العشاء التقليدي للكريسماس في صالة بالاو بلوغرانا، بحضور لاعيبة الفريق الأول رجالة والفريق الأول نساء وباقي رياضيي الفرق المحترفة والموظفين وأعضاء المجلس، وإنه قال في كلمته رسالة طموحة عن 2027.",
 "body_arz": [
  "رئيس برشلونة خوان لابورتا استضاف العشاء التقليدي للكريسماس في صالة بالاو بلوغرانا، حسب ما قالت «موندو ديبورتيفو».",
  "والعشاء جمع لاعيبة الفريق الأول رجالة والفريق الأول نساء مع باقي رياضيي الفرق المحترفة في النادي، ومعاهم الموظفين وأعضاء مجلس الإدارة.",
  "ولابورتا قال في كلمته رسالة التقرير وصفها إنها طموحة جدًا عن سنة 2027 اللي قربت، من غير ما ينشر تفاصيلها.",
  "والصحيفة وصفت الليلة إنها «عشاء أخوة» بمناسبة الكريسماس، ونشرت مجموعة صور منها."
 ],
 "title_ary": "برشلونة: لابورتا جمع فرق النادي فالعشاء التقليدي ديال عيد الميلاد",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي رئيس برشلونة خوان لابورتا ضيّف العشاء التقليدي ديال عيد الميلاد فقاعة بالاو بلوغرانا، بحضور لعابة الفريق الأول رجال والفريق الأول نساء وباقي رياضيي الفرق المحترفة والموظفين وأعضاء المجلس، وبلي قال فكلمتو رسالة طموحة على 2027.",
 "body_ary": [
  "رئيس برشلونة خوان لابورتا ضيّف العشاء التقليدي ديال عيد الميلاد فقاعة بالاو بلوغرانا، حسب ما قالت «موندو ديبورتيفو».",
  "والعشاء جمع لعابة الفريق الأول رجال والفريق الأول نساء مع باقي رياضيي الفرق المحترفة فالنادي، ومعاهم الموظفين وأعضاء مجلس الإدارة.",
  "ولابورتا قال فكلمتو رسالة التقرير وصفها بلي هي طموحة بزاف على عام 2027 اللي قرب، من غير ما ينشر التفاصيل ديالها.",
  "والجورنال وصفت السهرة بلي هي «عشاء الأخوة» بمناسبة عيد الميلاد، ونشرت مجموعة تصاور منها."
 ],
 "title_arq": "برشلونة: لابورتا جمع فرق النادي في العشاء التقليدي تاع عيد الميلاد",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي رئيس برشلونة خوان لابورتا ضيّف العشاء التقليدي تاع عيد الميلاد في قاعة بالاو بلوغرانا، بحضور لعابة الفريق الأول رجال والفريق الأول نساء وباقي رياضيي الفرق المحترفة والموظفين وأعضاء المجلس، وبلي قال في كلمتو رسالة طموحة على 2027.",
 "body_arq": [
  "رئيس برشلونة خوان لابورتا ضيّف العشاء التقليدي تاع عيد الميلاد في قاعة بالاو بلوغرانا، حسب ما قالت «موندو ديبورتيفو».",
  "والعشاء جمع لعابة الفريق الأول رجال والفريق الأول نساء مع باقي رياضيي الفرق المحترفة في النادي، ومعاهم الموظفين وأعضاء مجلس الإدارة.",
  "ولابورتا قال في كلمتو رسالة التقرير وصفها بلي هي طموحة بزاف على عام 2027 اللي قرب، من غير ما ينشر التفاصيل تاعها.",
  "والجورنال وصفت السهرة بلي هي «عشاء الأخوة» بمناسبة عيد الميلاد، ونشرت مجموعة تصاور منها."
 ],
}

d['news'][0:0] = [a384, a385]
d['photos']['cn384'] = {
 "src": "photos/cn384.jpg",
 "alt": "كأس الملك في خزانة عرض، صورة توضيحية",
 "pos": "50% 50%",
 "who": "كأس الملك في خزانة عرض، صورة توضيحية",
 "who_en": "The Copa del Rey trophy on display (illustrative photo)",
 "who_fr": "Le trophée de la Coupe du Roi exposé (photo d’illustration)",
 "author": "CarlosVdeHabsburgo",
 "author_en": "CarlosVdeHabsburgo",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Copa_del_Rey_2010.jpg",
}
d['photos']['cn385'] = {
 "src": "photos/cn385.jpg",
 "alt": "قاعة بالاو بلوغرانا من الداخل، صورة توضيحية",
 "pos": "50% 50%",
 "who": "قاعة بالاو بلوغرانا من الداخل، صورة توضيحية",
 "who_en": "Inside the Palau Blaugrana (illustrative photo)",
 "who_fr": "L’intérieur du Palau Blaugrana (photo d’illustration)",
 "author": "Armin Kübelbeck",
 "author_en": "Armin Kübelbeck",
 "license": "CC BY-SA 3.0",
 "page": "https://commons.wikimedia.org/wiki/File:Palau_Blaugrana_02.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first ids', [n['id'] for n in d['news'][:3]])
