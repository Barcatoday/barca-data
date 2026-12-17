import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "371",
 "category": "الفريق",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T12:44:00Z",
 "photo": "cn371",
 "source": "موندو ديبورتيفو",
 "evidence": "training",
 "title": "تونكارا وبيسكير يتدربان مع الفريق الأول بعد ميدالية الوصافة في مونديال تحت 17",
 "summary": "عاد سبعة من لاعبي لا ماسيا من كأس العالم تحت 17 سنة في قطر بميدالية الوصافة، وتدرّب إبريما تونكارا وجوردي بيسكير اليوم تحت إشراف هانسي فليك مع الفريق الأول بعد أن دخلا التشكيل المثالي للبطولة، بينما استعاد خوفينيل أ أربعة لاعبين وفاز 7-1.",
 "body": [
  "عاد سبعة من لاعبي لا ماسيا من كأس العالم تحت 17 سنة في قطر بميدالية الوصافة، وفي اليوم التالي لعودتهم شارك عدد منهم في التدريب، بحسب ما نشرته موندو ديبورتيفو.",
  "وشهد تدريب اليوم مشاركة إبريما تونكارا وجوردي بيسكير مع الفريق الأول تحت إشراف هانسي فليك، بعد أن قدّما بطولة جيدة، وضمّهما التقرير إلى التشكيل المثالي للبطولة.",
  "وذكر التقرير أن فليك فكّر في استدعاء أحد العائدين لمباراة كأس الملك في سرقسطة، وأن تونكارا، الذي استعد للبطولة بعد تعافيه من إصابة، يُدرس منحه راحة في نهاية هذا الأسبوع لتفادي خطر الإصابة.",
  "أما بيسكير، الظهير، فكان من أبرز لاعبي البطولة، بينما تدرّب سيرجي مايانس، وهو اسم آخر في المونديال، تحت إشراف جوليانو بيليتي مع برشلونة أتلتيك، بعد متابعة النادي لمشاركته ورضاه عن مستواه.",
  "وفي برشلونة أتلتيك، ما زال المدرب يعتمد على أليكس كامبوس، على أن يحل الفريق ضيفًا على كالاموتشا، متذيل الترتيب، يوم الأحد.",
  "واستعاد فريق خوفينيل أ بقيادة ألبرت بيريس أربعة لاعبين رفعوا سقفه التنافسي بعد شهر من الغياب: راؤول إكسبوسيتو وبابا كوروما وروبرتو توماس وإيو مارتينيس، وشاركوا جميعًا في الفوز 7-1 على فالي دي أرنغورين، حيث بدأ كوروما وإكسبوسيتو في الدفاع ولعب توماس المباراة كاملة وسجّل هدفًا، ودخل مارتينيس بديلًا وأضاف هدفين."
 ],
 "title_en": "Tunkara and Pesquer train with the first team after the Under-17 World Cup silver",
 "summary_en": "Seven La Masia players returned from the Under-17 World Cup in Qatar with silver medals, and Ebrima Tunkara and Jordi Pesquer trained with the first team under Hansi Flick on Thursday after both made the tournament's ideal XI, while Juvenil A got four players back and won 7-1.",
 "body_en": [
  "Seven La Masia players returned from the Under-17 World Cup in Qatar with silver medals, and the day after getting back several of them took part in training, according to Mundo Deportivo.",
  "Thursday's session included Ebrima Tunkara and Jordi Pesquer working with the first team under Hansi Flick, after good tournaments, and the report placed both in the tournament's ideal XI.",
  "The report said Flick considered calling up one of the returning players for the Copa del Rey match in Zaragoza, and that Tunkara, who prepared for the World Cup shortly after recovering from an injury, is being considered for a rest this weekend to avoid the risk of injury.",
  "Pesquer, a full-back, was one of the standout players of the tournament, while Sergi Mayans, another of the World Cup names, trained under Juliano Belletti with Barça Atlètic after the club followed his tournament closely and was pleased with his performances.",
  "At Barça Atlètic, the coach is still relying on Àlex Campos, and the team plays away at bottom club Calamocha on Sunday.",
  "Juvenil A under Albert Peris got four players back who raised its competitive level after a month out: Raúl Expósito, Baba Kourouma, Roberto Tomás and Ïu Martínez all played in the 7-1 win over Valle de Aranguren, with Kourouma and Expósito starting in defence, Tomás playing the whole match and scoring, and Martínez coming off the bench to add two goals."
 ],
 "title_fr": "Tunkara et Pesquer s'entraînent avec l'équipe première après l'argent au Mondial des moins de 17 ans",
 "summary_fr": "Sept joueurs de La Masia sont revenus du Mondial des moins de 17 ans au Qatar avec la médaille d'argent, et Ebrima Tunkara et Jordi Pesquer se sont entraînés jeudi avec l'équipe première sous Hansi Flick après avoir tous deux figuré dans l'équipe type du tournoi, tandis que le Juvenil A a récupéré quatre joueurs et gagné 7-1.",
 "body_fr": [
  "Sept joueurs de La Masia sont revenus du Mondial des moins de 17 ans au Qatar avec la médaille d'argent, et le lendemain de leur retour plusieurs d'entre eux ont pris part à l'entraînement, selon Mundo Deportivo.",
  "La séance de jeudi a vu Ebrima Tunkara et Jordi Pesquer travailler avec l'équipe première sous les ordres de Hansi Flick, après de bons tournois, et le compte rendu les place tous les deux dans l'équipe type de la compétition.",
  "Le compte rendu indique que Flick a envisagé de convoquer l'un des revenants pour le match de Coupe du Roi à Saragosse, et que Tunkara, qui a préparé le Mondial peu après avoir guéri d'une blessure, pourrait être ménagé ce week-end pour éviter tout risque de blessure.",
  "Pesquer, latéral, a été l'un des joueurs les plus en vue du tournoi, tandis que Sergi Mayans, autre nom du Mondial, s'est entraîné sous Juliano Belletti avec le Barça Atlètic, le club ayant suivi son tournoi de près et étant satisfait de ses performances.",
  "Au Barça Atlètic, l'entraîneur continue de s'appuyer sur Àlex Campos, et l'équipe se déplace dimanche chez le dernier, Calamocha.",
  "Le Juvenil A d'Albert Peris a récupéré quatre joueurs qui ont relevé son niveau de compétition après un mois d'absence : Raúl Expósito, Baba Kourouma, Roberto Tomás et Ïu Martínez ont tous joué la victoire 7-1 contre Valle de Aranguren, avec Kourouma et Expósito titulaires en défense, Tomás sur toute la rencontre et buteur, et Martínez entré en jeu pour inscrire deux buts."
 ],
 "title_arz": "تونكارا وبيسكير بيتدربوا مع الفريق الأول بعد ميدالية الوصافة في مونديال تحت 17",
 "summary_arz": "سبعة من لاعيبة لا ماسيا رجعوا من كأس العالم تحت 17 سنة في قطر بميدالية الوصافة، وإبريما تونكارا وجوردي بيسكير اتدربوا النهارده مع الفريق الأول تحت إشراف هانسي فليك بعد ما دخلوا التشكيل المثالي للبطولة، وخوفينيل أ رجّع أربعة لعيبة وكسب 7-1.",
 "body_arz": [
  "سبعة من لاعيبة لا ماسيا رجعوا من كأس العالم تحت 17 سنة في قطر بميدالية الوصافة، وتاني يوم بعد رجوعهم كذا واحد منهم شارك في التدريب، زي ما نشرت موندو ديبورتيفو.",
  "وتدريب النهارده شاف إبريما تونكارا وجوردي بيسكير مع الفريق الأول تحت إشراف هانسي فليك، بعد ما قدموا بطولة كويسة، والتقرير حطّهم في التشكيل المثالي للبطولة.",
  "والتقرير قال إن فليك فكّر يستدعي واحد من الراجعين لماتش كأس الملك في سرقسطة، وإن تونكارا، اللي استعد للبطولة بعد ما خرج من إصابة، بيتدرس إنه ياخد راحة آخر الأسبوع عشان مايتعرضش لخطر إصابة.",
  "أما بيسكير، الظهير، فكان من أبرز لعيبة البطولة، وسيرجي مايانس، اسم تاني في المونديال، اتدرب تحت إشراف جوليانو بيليتي مع برشلونة أتلتيك، بعد ما النادي تابع مشاركته وكان راضي عن مستواه.",
  "وفي برشلونة أتلتيك، المدرب لسه بيعتمد على أليكس كامبوس، والفريق بيلعب الأحد بره عند كالاموتشا اللي في آخر الترتيب.",
  "وفريق خوفينيل أ بقيادة ألبرت بيريس رجّع أربعة لعيبة رفعوا مستوى الفريق بعد شهر غياب: راؤول إكسبوسيتو وبابا كوروما وروبرتو توماس وإيو مارتينيس، وكلهم شاركوا في الفوز 7-1 على فالي دي أرنغورين، كوروما وإكسبوسيتو بدأوا في الدفاع وتوماس لعب الماتش كله وسجّل هدف، ومارتينيس دخل بديل وحطّ هدفين."
 ],
 "title_ary": "تونكارا وپيسكير كيتدرّبو مع الفريق الأول من بعد ميدالية الوصافة فمونديال تحت 17",
 "summary_ary": "سبعة من لعّابة لا ماسيا رجعو من كأس العالم تحت 17 سنة فقطر بميدالية الوصافة، وإبريما تونكارا وجوردي پيسكير تدرّبو اليوم مع الفريق الأول تحت إشراف هانسي فليك من بعد ما دخلو التشكيل المثالي ديال البطولة، وخوفينيل أ رجّع أربعة لعّابة وفاز 7-1.",
 "body_ary": [
  "سبعة من لعّابة لا ماسيا رجعو من كأس العالم تحت 17 سنة فقطر بميدالية الوصافة، وفنهار من بعد ما رجعو شارك بعضهم فالتدريب، حسب ما نشرات موندو ديبورتيفو.",
  "وتدريب اليوم شاف إبريما تونكارا وجوردي پيسكير مع الفريق الأول تحت إشراف هانسي فليك، من بعد ما دارو بطولة مزيانة، والتقرير حطّهوم فالتشكيل المثالي ديال البطولة.",
  "والتقرير قال إن فليك فكّر يستدعي واحد من الراجعين لماتش كأس الملك فسرقسطة، وإن تونكارا، اللي وجّد البطولة من بعد ما برا من إصابة، كيتدرس باش ياخد راحة فآخر الأسبوع باش مايتعرضش لخطر إصابة.",
  "أما پيسكير، الظهير، فكان من أبرز لعّابة البطولة، وسيرجي مايانس، سميّة أخرى فالمونديال، تدرّب تحت إشراف جوليانو بيليتي مع برشلونة أتلتيك، من بعد ما النادي تابع مشاركته وكان راضي على مستواه.",
  "وفبرشلونة أتلتيك، المدرب باقي كيعوّل على أليكس كامپوس، والفريق كيلعب الأحد برّا عند كالاموتشا اللي فآخر الترتيب.",
  "وفريق خوفينيل أ بقيادة ألبرت پيريس رجّع أربعة لعّابة رفعو المستوى ديال الفريق من بعد شهر ديال الغياب: راؤول إكسبوسيتو وبابا كوروما وروبرتو توماس وإيو مارتينيس، وكلهم شاركو فالفوز 7-1 على فالي دي أرنغورين، كوروما وإكسبوسيتو بداو فالدفاع وتوماس لعب الماتش كامل وسجّل هدف، ومارتينيس دخل بديل وزاد هدفين."
 ]
}

d['news'].insert(0, art)
d['photos']['cn371'] = {
 "src": "photos/cn371.jpg",
 "alt": "شعار برشلونة على مبنى في المدينة الرياضية خوان غامبر",
 "pos": "50% 45%",
 "who": "شعار برشلونة على مبنى في المدينة الرياضية خوان غامبر (صورة توضيحية)",
 "who_en": "Barcelona's crest on a building at the Joan Gamper training base (illustrative photo)",
 "who_fr": "L'écusson du Barça sur un bâtiment du centre d'entraînement Joan Gamper (photo d'illustration)",
 "author": "EKSRX, Wikimedia Commons",
 "author_en": "EKSRX, Wikimedia Commons",
 "license": "CC BY 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:FC_Barcelona_training_facility_(33630127961).jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
