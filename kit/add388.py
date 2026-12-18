import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "388",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-17T22:56:00Z",
 "photo": "cn388",
 "source": "الجزيرة نت",
 "title": "برشلونة: فليك على بعد فوز واحد من رقمه القياسي... وسوسيداد تنتظر لإيقافه",
 "summary": "ذكر موقع «الجزيرة نت» أن برشلونة يستضيف ريال سوسيداد السبت في الجولة 17 من الدوري الإسباني بسلسلة 11 انتصارًا متتاليًا، وأن فوزًا واحدًا يجعل هانزي فليك يتجاوز أفضل سلسلة له مع النادي (11 انتصارًا) للمرة الأولى منذ 2024، وأن سوسيداد هي التي أوقفت سلسلته الأولى مطلع 2026.",
 "body": [
  "يستضيف برشلونة ريال سوسيداد يوم السبت على ملعب «سبوتيفاي كامب نو» في الجولة السابعة عشرة من الدوري الإسباني، في آخر مباراة له هذا العام قبل التوقف بمناسبة أعياد الميلاد، بحسب ما ذكره موقع «الجزيرة نت».",
  "ويدخل الفريق المباراة بسلسلة 11 انتصارًا متتاليًا في مختلف المسابقات، بعد فوزه على ريال سرقسطة 3-0 في دور الـ32 من كأس الملك، ما يجعل المدرب هانزي فليك على بعد فوز واحد من رقمه القياسي الشخصي مع النادي.",
  "ووفق الموقع الرسمي للنادي، قاد فليك برشلونة إلى 11 انتصارًا متتاليًا في مناسبتين مختلفتين، ويملك الآن فرصة الوصول إلى 12 للمرة الأولى منذ توليه قيادة الفريق صيف 2024.",
  "وكانت السلسلة الأولى قد بدأت أواخر نوفمبر 2025 بعد خسارة 0-3 أمام تشيلسي في مرحلة الدوري من دوري الأبطال، وانتهت في يناير 2026 بخسارة 1-2 أمام ريال سوسيداد على ملعب «ريالي أرينا»، أما السلسلة الثانية فبدأت في أغسطس الماضي بفوز 5-0 على إلتشي وتوقفت بخسارة 2-4 أمام باريس سان جيرمان.",
  "وبحسب صحيفة «آس»، فإن ريال سوسيداد سيكون أمام فرصة جديدة لإيقاف فليك، بعدما كان الفريق نفسه قد وضع حدًا لسلسلته الأولى، ما يمنح المباراة طابعًا خاصًا للمدرب الألماني.",
  "وأشارت صحيفة «موندو ديبورتيفو» إلى أن برشلونة حقق 22 فوزًا في آخر 24 مباراة في مختلف البطولات، وسجل 91 هدفًا بمعدل 3.8 أهداف في المباراة وزّعها 15 لاعبًا مختلفًا.",
  "ويتصدر برشلونة ترتيب الدوري الإسباني بـ48 نقطة، بفارق ثماني نقاط عن ريال مدريد الثاني، قبل المباراة التي تُلعب في الحادية عشرة مساءً بتوقيت مكة."
 ],
 "title_en": "Barcelona: Flick one win from his record, with Real Sociedad out to stop him again",
 "summary_en": "Al Jazeera Net reported that Barcelona host Real Sociedad on Saturday in LaLiga's 17th round on an 11-match winning run, that one more win would take Hansi Flick past his best run with the club (11) for the first time since 2024, and that it was Sociedad who ended his first such run in early 2026.",
 "body_en": [
  "Barcelona host Real Sociedad on Saturday at Spotify Camp Nou in the 17th round of LaLiga, their last match of the year before the Christmas break, according to Al Jazeera Net.",
  "The team go into the game on an 11-match winning run in all competitions after beating Real Zaragoza 3-0 in the Copa del Rey round of 32, leaving coach Hansi Flick one win from his personal record at the club.",
  "According to the club's official website, Flick has led Barcelona to 11 straight wins on two separate occasions and now has the chance to reach 12 for the first time since taking charge in the summer of 2024.",
  "The first run began in late November 2025 after a 0-3 defeat to Chelsea in the Champions League league phase and ended in January 2026 with a 1-2 loss to Real Sociedad at the Reale Arena, while the second began last August with a 5-0 win over Elche and was stopped by a 2-4 loss to Paris Saint-Germain.",
  "According to AS, Real Sociedad will have another chance to stop Flick, having been the side that ended his first run, which gives the match a special edge for the German coach.",
  "Mundo Deportivo noted that Barcelona have won 22 of their last 24 matches in all competitions, scoring 91 goals at 3.8 per game, shared among 15 different players.",
  "Barcelona top the LaLiga table with 48 points, eight ahead of second-placed Real Madrid, before a match that kicks off at 11pm Mecca time."
 ],
 "title_fr": "Barcelone : Flick à une victoire de son record, avec la Real Sociedad de nouveau sur sa route",
 "summary_fr": "Al Jazeera Net rapporte que le Barça reçoit la Real Sociedad samedi lors de la 17e journée de Liga sur une série de 11 victoires consécutives, qu'une victoire de plus permettrait à Hansi Flick de dépasser sa meilleure série avec le club (11) pour la première fois depuis 2024, et que c'est la Real Sociedad qui avait mis fin à sa première série début 2026.",
 "body_fr": [
  "Le Barça reçoit la Real Sociedad samedi au Spotify Camp Nou lors de la 17e journée de Liga, son dernier match de l'année avant la trêve de Noël, selon Al Jazeera Net.",
  "L'équipe aborde ce match sur une série de 11 victoires consécutives toutes compétitions confondues, après son succès 3-0 contre le Real Saragosse en 32es de finale de la Coupe du Roi, ce qui laisse l'entraîneur Hansi Flick à une victoire de son record personnel au club.",
  "Selon le site officiel du club, Flick a déjà mené le Barça à 11 victoires de suite à deux reprises et peut désormais atteindre 12 pour la première fois depuis son arrivée à l'été 2024.",
  "La première série avait débuté fin novembre 2025 après une défaite 0-3 contre Chelsea en phase de ligue de la Ligue des champions et s'était achevée en janvier 2026 par une défaite 1-2 contre la Real Sociedad au Reale Arena ; la deuxième avait commencé en août par un 5-0 contre Elche et avait été stoppée par une défaite 2-4 contre le Paris Saint-Germain.",
  "Selon AS, la Real Sociedad aura une nouvelle occasion d'arrêter Flick, elle qui avait mis fin à sa première série, ce qui donne un relief particulier à ce match pour l'entraîneur allemand.",
  "Mundo Deportivo souligne que le Barça a gagné 22 de ses 24 derniers matches toutes compétitions confondues, avec 91 buts marqués à 3,8 par match, répartis entre 15 joueurs différents.",
  "Le Barça est leader de la Liga avec 48 points, huit de plus que le Real Madrid, deuxième, avant un match qui débutera à 23 heures, heure de La Mecque."
 ],
 "title_arz": "برشلونة: فليك على بعد فوز واحد من رقمه القياسي... وسوسيداد مستنية توقفه",
 "summary_arz": "موقع «الجزيرة نت» قال إن برشلونة بيستضيف ريال سوسيداد السبت في الجولة 17 من الدوري الإسباني بسلسلة 11 انتصار ورا بعض، وإن فوز واحد بيخلي هانزي فليك يعدي أفضل سلسلة ليه مع النادي (11 انتصار) لأول مرة من 2024، وإن سوسيداد هي اللي وقفت سلسلته الأولى في أول 2026.",
 "body_arz": [
  "برشلونة بيستضيف ريال سوسيداد يوم السبت على ملعب «سبوتيفاي كامب نو» في الجولة 17 من الدوري الإسباني، في آخر ماتش ليه السنة دي قبل وقفة الكريسماس، حسب ما قال موقع «الجزيرة نت».",
  "والفريق داخل الماتش بسلسلة 11 انتصار ورا بعض في كل المسابقات، بعد ما كسب ريال سرقسطة 3-0 في دور الـ32 من كأس الملك، وده بيخلي المدرب هانزي فليك على بعد فوز واحد من رقمه القياسي الشخصي مع النادي.",
  "وحسب الموقع الرسمي للنادي، فليك قاد برشلونة لـ11 انتصار ورا بعض في مناسبتين مختلفتين، وعنده دلوقتي فرصة يوصل لـ12 لأول مرة من ما استلم الفريق صيف 2024.",
  "والسلسلة الأولى بدأت آخر نوفمبر 2025 بعد خسارة 0-3 من تشيلسي في دوري الأبطال، وخلصت في يناير 2026 بخسارة 1-2 من ريال سوسيداد على ملعب «ريالي أرينا»، والسلسلة التانية بدأت في أغسطس اللي فات بفوز 5-0 على إلتشي ووقفت بخسارة 2-4 من باريس سان جيرمان.",
  "وحسب صحيفة «آس»، ريال سوسيداد هيكون قدامه فرصة جديدة يوقف فليك، بعد ما هو نفسه كان وقّف سلسلته الأولى، وده بيدي الماتش طعم خاص للمدرب الألماني.",
  "وصحيفة «موندو ديبورتيفو» أشارت إن برشلونة كسب 22 ماتش من آخر 24 في كل البطولات، وسجل 91 هدف بمعدل 3.8 هدف في الماتش، وزّعهم 15 لاعب مختلف.",
  "وبرشلونة متصدر الدوري الإسباني بـ48 نقطة، بفارق تمانية نقاط عن ريال مدريد التاني، قبل الماتش اللي بيتلعب 11 بالليل بتوقيت مكة."
 ],
 "title_ary": "برشلونة: فليك على بعد فوز واحد من الرقم القياسي ديالو... وسوسيداد كتسنى توقفو",
 "summary_ary": "موقع «الجزيرة نت» قال بلي برشلونة كيستقبل ريال سوسيداد نهار السبت فالدورة 17 من الليغا بسلسلة 11 انتصار متتابع، وبلي فوز واحد كيخلي هانزي فليك يفوت أحسن سلسلة ديالو مع النادي (11 انتصار) لأول مرة من 2024، وبلي سوسيداد هي اللي وقفات سلسلتو الأولى فبداية 2026.",
 "body_ary": [
  "برشلونة كيستقبل ريال سوسيداد نهار السبت فملعب «سبوتيفاي كامب نو» فالدورة 17 من الليغا، فآخر ماتش ليه هاد العام قبل وقفة عيد الميلاد، حسب ما قال موقع «الجزيرة نت».",
  "والفريق داخل للماتش بسلسلة 11 انتصار متتابع فكل المسابقات، من بعد ما ربح ريال سرقسطة 3-0 فدور الـ32 من كأس الملك، وهادشي كيخلي المدرب هانزي فليك على بعد فوز واحد من الرقم القياسي الشخصي ديالو مع النادي.",
  "وحسب الموقع الرسمي ديال النادي، فليك قاد برشلونة ل11 انتصار متتابع فجوج مناسبات مختلفين، ودابا عندو فرصة يوصل ل12 لأول مرة من ما تعيّن صيف 2024.",
  "والسلسلة الأولى بدات فآخر نونبر 2025 من بعد خسارة 0-3 من تشيلسي فدوري الأبطال، وسالات فيناير 2026 بخسارة 1-2 من ريال سوسيداد فملعب «ريالي أرينا»، والسلسلة الثانية بدات فغشت اللي فات بفوز 5-0 على إلتشي وتوقفات بخسارة 2-4 من باريس سان جيرمان.",
  "وحسب صحيفة «آس»، ريال سوسيداد غادي تكون عندو فرصة جديدة باش يوقف فليك، من بعد ما هو نفسه وقف سلسلتو الأولى، وهادشي كيعطي للماتش طابع خاص للمدرب الألماني.",
  "وصحيفة «موندو ديبورتيفو» أشارت بلي برشلونة ربح 22 ماتش من آخر 24 فكل البطولات، وسجل 91 هدف بمعدل 3.8 هدف فالماتش، وزعهم 15 لاعب مختلف.",
  "وبرشلونة متصدر الليغا بـ48 نقطة، بفارق تمانية نقط على ريال مدريد التاني، قبل الماتش اللي كيتلعب ف11 ديال الليل بتوقيت مكة."
 ],
 "title_arq": "برشلونة: فليك على بعد فوز واحد من الرقم القياسي تاعو... وسوسيداد كتسنى توقفو",
 "summary_arq": "موقع «الجزيرة نت» قال بلي برشلونة يستقبل ريال سوسيداد نهار السبت في الدورة 17 من الليغا بسلسلة 11 انتصار متتابع، وبلي فوز واحد يخلي هانزي فليك يفوت أحسن سلسلة تاعو مع النادي (11 انتصار) لأول مرة من 2024، وبلي سوسيداد هي اللي وقفات سلسلتو الأولى في بداية 2026.",
 "body_arq": [
  "برشلونة يستقبل ريال سوسيداد نهار السبت في ملعب «سبوتيفاي كامب نو» في الدورة 17 من الليغا، في آخر ماتش ليه هاد العام قبل وقفة عيد الميلاد، حسب ما قال موقع «الجزيرة نت».",
  "والفريق داخل للماتش بسلسلة 11 انتصار متتابع في كل المسابقات، من بعد ما ربح ريال سرقسطة 3-0 في دور الـ32 من كأس الملك، وهادشي يخلي المدرب هانزي فليك على بعد فوز واحد من الرقم القياسي الشخصي تاعو مع النادي.",
  "وحسب الموقع الرسمي تاع النادي، فليك قاد برشلونة ل11 انتصار متتابع في زوج مناسبات مختلفين، ودابا عندو فرصة يوصل ل12 لأول مرة من ما تعيّن صيف 2024.",
  "والسلسلة الأولى بدات في آخر نوفمبر 2025 من بعد خسارة 0-3 من تشيلسي في دوري الأبطال، وسالات في جانفي 2026 بخسارة 1-2 من ريال سوسيداد في ملعب «ريالي أرينا»، والسلسلة الثانية بدات في أوت اللي فات بفوز 5-0 على إلتشي وتوقفات بخسارة 2-4 من باريس سان جيرمان.",
  "وحسب صحيفة «آس»، ريال سوسيداد غادي تكون عندو فرصة جديدة باش يوقف فليك، من بعد ما هو نفسه وقف سلسلتو الأولى، وهادشي يعطي للماتش طابع خاص للمدرب الألماني.",
  "وصحيفة «موندو ديبورتيفو» أشارت بلي برشلونة ربح 22 ماتش من آخر 24 في كل البطولات، وسجل 91 هدف بمعدل 3.8 هدف في الماتش، وزعهم 15 لاعب مختلف.",
  "وبرشلونة متصدر الليغا بـ48 نقطة، بفارق تمانية نقط على ريال مدريد التاني، قبل الماتش اللي يتلعب في 11 تاع الليل بتوقيت مكة."
 ],
}

d['news'].insert(0, art)
d['photos']['cn388'] = {
 "src": "photos/cn388.jpg",
 "alt": "ملعب كامب نو من الجو، صورة أرشيفية",
 "pos": "50% 50%",
 "who": "ملعب كامب نو من الجو (صورة أرشيفية)",
 "who_en": "Camp Nou from the air (archive photo)",
 "who_fr": "Le Camp Nou vu du ciel (photo d’archive)",
 "author": "Oh-Barcelona.com",
 "author_en": "Oh-Barcelona.com",
 "license": "CC BY 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_aerial.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
