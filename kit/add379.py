import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "379",
 "category": "مباريات",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T16:39:00Z",
 "photo": "cn379",
 "source": "بارسا يونيفرسال",
 "evidence": "training",
 "title": "غيديش موضع شك أمام برشلونة بسبب مشكلة في الركبة... وسولير يتدرّب مع ريال سوسيداد",
 "summary": "ذكر تقرير نقلًا عن موندو ديبورتيفو أن غونسالو غيديش قد يغيب عن ريال سوسيداد في مباراة السبت أمام برشلونة بسبب مشكلة في الركبة، بعد غيابه عن حصة بدلاء الفريق اليوم، بينما شارك كارلوس سولير في التدريب بعد استبعاده من قائمة مباراة ريوس.",
 "body": [
  "قد يفتقد ريال سوسيداد لاعبه غونسالو غيديش في مباراة السبت أمام برشلونة في الليغا، بسبب مشكلة في الركبة تضع مشاركته موضع شك، بحسب ما نشرته موندو ديبورتيفو ونقله موقع بارسا يونيفرسال.",
  "ولم يشارك غيديش في مباراة فريقه أمام خيتافي الأحد الماضي، ولم يظهر في مباراة كأس الملك أمام ريوس مطلع الأسبوع، بحسب التقرير.",
  "وغاب الجناح البرتغالي اليوم أيضًا عن حصة تدريب بدلاء ريال سوسيداد في ثوبييتا، ويصف النادي وضعه بأنه إدارة للحمل، من دون وضوح إن كان الغياب احترازيًا أم أن مشكلة الركبة أكبر، بحسب التقرير.",
  "وخاض غيديش، 30 عامًا، 21 مباراة هذا الموسم في كل المسابقات، سجّل فيها ثلاثة أهداف وقدّم تمريرتين حاسمتين.",
  "وفي خبر أفضل للمدرب بليغرينو ماتارازو، شارك كارلوس سولير في حصة اليوم في ثوبييتا بعد استبعاده من قائمة مباراة ريوس، ما يفتح احتمال استخدامه أمام برشلونة، كما انضم ألفارو أودريوزولا إلى المجموعة مع الشابين أليكس لوباربييه ولاندر أولاساغاستي.",
  "ويعاني برشلونة بدوره من غيابات: لامين يامال حتى مطلع العام، وفرينكي دي يونغ وأندرياس كريستنسن خارج الحساب، بينما عاد بيدري إلى التدريب الجماعي اليوم ويُتوقع أن يعود تشافي إسبارت بعد غياب قارب الشهرين."
 ],
 "title_en": "Guedes a doubt for Real Sociedad against Barcelona with a knee problem, while Soler trains",
 "summary_en": "A report citing Mundo Deportivo said Goncalo Guedes could miss Real Sociedad's La Liga match against Barcelona on Saturday because of a knee problem, after he sat out the substitutes' session on Thursday, while Carlos Soler trained after being left out of the Reus squad.",
 "body_en": [
  "Real Sociedad could be without Goncalo Guedes for Saturday's La Liga match against Barcelona, with a knee problem leaving his availability in doubt, according to Mundo Deportivo as relayed by Barca Universal.",
  "Guedes did not feature against Getafe last Sunday and did not appear in the Copa del Rey match against Reus earlier in the week, according to the report.",
  "The Portuguese winger also missed Thursday's session for Real Sociedad's substitutes at Zubieta, and the club describes his situation as workload management, with no clarity over whether the absence is precautionary or the knee issue is more significant, according to the report.",
  "Guedes, 30, has played 21 matches in all competitions this season, scoring three goals and providing two assists.",
  "In better news for coach Pellegrino Matarazzo, Carlos Soler took part in Thursday's session at Zubieta after being left out of the Reus squad, opening the possibility of using him against Barcelona, while Alvaro Odriozola also joined the group alongside youngsters Alex Lebarbier and Lander Olasagasti.",
  "Barcelona have absences of their own: Lamine Yamal is out until the turn of the year, Frenkie de Jong and Andreas Christensen are sidelined, Pedri returned to group training on Thursday, and Xavi Espart is expected back after close to two months out."
 ],
 "title_fr": "Guedes incertain pour la Real Sociedad contre le Barça en raison d'un genou, Soler à l'entraînement",
 "summary_fr": "Un article citant Mundo Deportivo indique que Goncalo Guedes pourrait manquer le match de Liga de la Real Sociedad contre le Barça samedi en raison d'un problème au genou, après avoir manqué la séance des remplaçants jeudi, tandis que Carlos Soler s'est entraîné après avoir été écarté du groupe contre Reus.",
 "body_fr": [
  "La Real Sociedad pourrait être privée de Goncalo Guedes pour le match de Liga contre le Barça samedi, un problème au genou laissant planer un doute sur sa disponibilité, selon Mundo Deportivo relayé par Barca Universal.",
  "Guedes n'a pas joué contre Getafe dimanche dernier et n'est pas apparu lors du match de Coupe du Roi contre Reus en début de semaine, selon l'article.",
  "L'ailier portugais a également manqué jeudi la séance des remplaçants de la Real à Zubieta, et le club décrit sa situation comme une gestion de la charge de travail, sans préciser si l'absence est préventive ou si le genou est plus touché, selon l'article.",
  "Guedes, 30 ans, a disputé 21 matches toutes compétitions cette saison, marquant trois buts et délivrant deux passes décisives.",
  "Meilleure nouvelle pour l'entraîneur Pellegrino Matarazzo, Carlos Soler a participé à la séance de jeudi à Zubieta après avoir été écarté du groupe contre Reus, ce qui ouvre la possibilité de l'utiliser contre le Barça, Alvaro Odriozola rejoignant aussi le groupe avec les jeunes Alex Lebarbier et Lander Olasagasti.",
  "Le Barça a également ses absences : Lamine Yamal est absent jusqu'au début de l'année, Frenkie de Jong et Andreas Christensen sont indisponibles, Pedri a repris l'entraînement collectif jeudi et Xavi Espart est attendu après près de deux mois d'absence."
 ],
 "title_arz": "غيديش مشكوك فيه قدام برشلونة بسبب مشكلة في الركبة... وسولير بيتدرب مع ريال سوسيداد",
 "summary_arz": "تقرير نقلًا عن موندو ديبورتيفو قال إن غونسالو غيديش ممكن يغيب عن ريال سوسيداد في ماتش السبت قدام برشلونة بسبب مشكلة في الركبة، بعد ما غاب عن حصة البدلاء النهارده، في وقت شارك كارلوس سولير في التدريب بعد ما اتبعد من قايمة ماتش ريوس.",
 "body_arz": [
  "ريال سوسيداد ممكن يفتقد لاعبه غونسالو غيديش في ماتش السبت قدام برشلونة في الليغا، بسبب مشكلة في الركبة مخليّة مشاركته مشكوك فيها، زي ما نشرت موندو ديبورتيفو ونقله موقع بارسا يونيفرسال.",
  "وغيديش ما لعبش في ماتش فريقه قدام خيتافي الأحد اللي فات، وما ظهرش في ماتش كأس الملك قدام ريوس أول الأسبوع، حسب التقرير.",
  "والجناح البرتغالي غاب النهارده كمان عن حصة تدريب بدلاء ريال سوسيداد في ثوبييتا، والنادي بيوصف حالته إنها إدارة للحمل، من غير وضوح إذا كان الغياب احترازي ولا مشكلة الركبة أكبر، حسب التقرير.",
  "وغيديش، 30 سنة، لعب 21 ماتش الموسم ده في كل المسابقات، سجّل فيهم تلاتة أهداف وعمل تمريرتين حاسمتين.",
  "وفي خبر أحسن للمدرب بليغرينو ماتارازو، كارلوس سولير شارك في حصة النهارده في ثوبييتا بعد ما اتبعد من قايمة ماتش ريوس، وده بيفتح احتمال استخدامه قدام برشلونة، كمان ألفارو أودريوزولا انضم للمجموعة مع الشباب أليكس لوباربييه ولاندر أولاساغاستي.",
  "وبرشلونة كمان عنده غيابات: لامين يامال لحد أول السنة، وفرينكي دي يونغ وأندرياس كريستنسن بره الحساب، في وقت رجع بيدري للتدريب الجماعي النهارده ومتوقع رجوع تشافي إسبارت بعد غياب قريب من شهرين."
 ],
 "title_ary": "غيديش مشكوك فيه قدام برشلونة بسباب مشكل فالركبة... وسولير كيتدرّب مع ريال سوسيداد",
 "summary_ary": "تقرير نقلًا على موندو ديبورتيفو قال بلي غونسالو غيديش ممكن يغيب على ريال سوسيداد فماتش السبت قدام برشلونة بسباب مشكل فالركبة، من بعد ما غاب على حصة البدلاء اليوم، فوقتاش شارك كارلوس سولير فالتدريب من بعد ما تبعد من لائحة ماتش ريوس.",
 "body_ary": [
  "ريال سوسيداد ممكن يفتقد اللاعب ديالو غونسالو غيديش فماتش السبت قدام برشلونة فالليغا، بسباب مشكل فالركبة كيخلي المشاركة ديالو مشكوك فيها، حسب ما نشرات موندو ديبورتيفو ونقلو موقع بارسا يونيفرسال.",
  "وغيديش ما لعبش فماتش الفريق ديالو قدام خيتافي الأحد اللي فات، وما بانش فماتش كأس الملك قدام ريوس فبداية الأسبوع، حسب التقرير.",
  "والجناح البرتغالي غاب اليوم حتى هو على حصة تدريب البدلاء ديال ريال سوسيداد فثوبييتا، والنادي كيوصف الحالة ديالو بأنها إدارة للحمل، بلا ما يكون واضح واش الغياب احترازي ولا المشكل فالركبة كبر، حسب التقرير.",
  "وغيديش، 30 عام، لعب 21 ماتش هاد الموسم فكل المسابقات، سجّل فيهم تلاتة ديال الأهداف وعطى جوج تمريرات حاسمة.",
  "وفخبر أحسن للمدرب بليغرينو ماتارازو، كارلوس سولير شارك فحصة اليوم فثوبييتا من بعد ما تبعد من لائحة ماتش ريوس، وهادشي كيحل احتمال يستعملو قدام برشلونة، وحتى ألفارو أودريوزولا انضم للمجموعة مع الشباب أليكس لوباربييه ولاندر أولاساغاستي.",
  "وبرشلونة حتى هو عندو غيابات: لامين يامال حتى بداية العام، وفرينكي دي يونغ وأندرياس كريستنسن برّا الحساب، فوقتاش رجع بيدري للتدريب الجماعي اليوم ومتوقّع يرجع تشافي إسبارت من بعد غياب قريب من شهرين."
 ],
 "title_arq": "غيديش مشكوك فيه قدام برشلونة بسباب مشكل في الركبة... وسولير يتدرّب مع ريال سوسيداد",
 "summary_arq": "تقرير نقلًا على موندو ديبورتيفو قال بلي غونسالو غيديش ممكن يغيب على ريال سوسيداد في ماتش السبت قدام برشلونة بسباب مشكل في الركبة، من بعد ما غاب على حصة البدلاء اليوم، في وقت شارك كارلوس سولير في التدريب من بعد ما تبعد من لائحة ماتش ريوس.",
 "body_arq": [
  "ريال سوسيداد ممكن يفتقد اللاعب تاعو غونسالو غيديش في ماتش السبت قدام برشلونة في الليغا، بسباب مشكل في الركبة يخلي المشاركة تاعو مشكوك فيها، حسب ما نشرت موندو ديبورتيفو ونقلو موقع بارسا يونيفرسال.",
  "وغيديش ما لعبش في ماتش الفريق تاعو قدام خيتافي الأحد اللي فات، وما بانش في ماتش كأس الملك قدام ريوس في بداية الأسبوع، حسب التقرير.",
  "والجناح البرتغالي غاب اليوم حتى هو على حصة تدريب البدلاء تاع ريال سوسيداد في ثوبييتا، والنادي يوصف الحالة تاعو بأنها إدارة للحمل، بلا ما يكون واضح واش الغياب احترازي ولا المشكل في الركبة كبر، حسب التقرير.",
  "وغيديش، 30 سنة، لعب 21 ماتش هاد الموسم في كل المسابقات، سجّل فيهم تلاتة أهداف وعطى زوج تمريرات حاسمة.",
  "وفي خبر أحسن للمدرب بليغرينو ماتارازو، كارلوس سولير شارك في حصة اليوم في ثوبييتا من بعد ما تبعد من لائحة ماتش ريوس، وهادشي يحل احتمال يستعملو قدام برشلونة، وحتى ألفارو أودريوزولا انضم للمجموعة مع الشباب أليكس لوباربييه ولاندر أولاساغاستي.",
  "وبرشلونة حتى هو عندو غيابات: لامين يامال حتى بداية العام، وفرينكي دي يونغ وأندرياس كريستنسن برّا الحساب، في وقت رجع بيدري للتدريب الجماعي اليوم ومتوقّع يرجع تشافي إسبارت من بعد غياب قريب من شهرين."
 ],
}

d['news'].insert(0, art)
d['photos']['cn379'] = {
 "src": "photos/cn379.jpg",
 "alt": "ملعب أنويتا في سان سيباستيان",
 "pos": "50% 55%",
 "who": "ملعب أنويتا في سان سيباستيان (صورة توضيحية)",
 "who_en": "Anoeta stadium in San Sebastian (illustrative photo)",
 "who_fr": "Le stade d'Anoeta à Saint-Sébastien (photo d'illustration)",
 "author": "Euskaldunaa, Wikimedia Commons",
 "author_en": "Euskaldunaa, Wikimedia Commons",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Anoeta_estadioa,_Donostia,_Euskal_Herria.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
