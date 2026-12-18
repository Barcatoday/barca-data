import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "396",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T07:43:28Z",
 "photo": "cn396",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: كوبارسي يقدّم «غولدن بوي» للجمهور قبل مواجهة سوسيداد",
 "summary": "ذكرت «موندو ديبورتيفو» أن باو كوبارسي سيخصص جائزة «غولدن بوي» لأفضل لاعب أوروبي تحت 21 عامًا للجمهور في احتفال قبل مباراة برشلونة وريال سوسيداد غدًا في «سبوتيفاي كامب نو»، وأن مؤسس الجائزة ماسيمو فرانكي وجّه في حفل تورينو رسالة بالكاتالونية إلى خوان لابورتا يقول فيها إن البارسا «أكثر من ناد» وإن الجائزة «أكثر من جائزة».",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن باو كوبارسي سيخصص جائزة «غولدن بوي» للجمهور في الاحتفالات التي تسبق مباراة برشلونة وريال سوسيداد غدًا السبت في الجولة السابعة عشرة من الدوري الإسباني في «سبوتيفاي كامب نو»، عند التاسعة مساءً بتوقيت إسبانيا، أي الحادية عشرة بتوقيت مكة.",
  "وأوضحت الصحيفة أن صحيفة «توتوسبورت» الإيطالية سلّمت الجائزة للاعب يوم الاثنين الماضي في حفل لم يستطع حضوره شخصيًا في تورينو، بينما كان خوان لابورتا حاضرًا هناك بعد تكريمه أيضًا كأفضل رئيس أوروبي.",
  "وأضافت أن الحفل شهد حديثًا بين ماسيمو فرانكي، مؤسس الجائزة، ورئيس برشلونة، وجّه فيه الصحافي رسالة بالكاتالونية تأثر بها لابورتا وشكره عليها: «البارسا هو بالتحديد أكثر من نادٍ، وغولدن بوي أكثر من جائزة».",
  "وكانت الرسالة إشارة إلى الصلة التي قامت بين الجائزة، التي تمنح لأفضل لاعب أوروبي تحت 21 عامًا، ولا ماسيا التي فاز لاعبوها بالجائزة خمس مرات: ليو ميسي (2005) وبيدري (2021) وغافي (2022) ولامين يامال (2024) وباو كوبارسي (2026).",
  "وأشارت الصحيفة إلى أن مانشستر يونايتد وبوروسيا دورتموند، وهما الناديان التاليان في عدد الفائزين، يملك كل منهما ثلاثة فائزين فقط."
 ],
 "title_en": "Barcelona: Cubarsí to present his Golden Boy to the fans before the Real Sociedad game",
 "summary_en": "Mundo Deportivo reported that Pau Cubarsí will dedicate his Golden Boy award for the best European player under 21 to the fans in the ceremony before Saturday's Barcelona-Real Sociedad match at Spotify Camp Nou, and that the award's founder Massimo Franchi sent Joan Laporta a message in Catalan at the Turin gala saying Barça is 'more than a club' and the award 'more than a prize'.",
 "body_en": [
  "Mundo Deportivo reported that Pau Cubarsí will dedicate his Golden Boy award to the fans in the ceremony before Saturday's Barcelona-Real Sociedad match in LaLiga's 17th round at Spotify Camp Nou, which kicks off at 9pm Spanish time, 11pm Mecca time.",
  "The newspaper said the Italian paper Tuttosport handed the player the award last Monday at a gala he could not attend in person in Turin, where Joan Laporta was present after also being honoured as best European president.",
  "It added that the gala included a conversation between Massimo Franchi, the award's founder, and the Barcelona president, in which the journalist addressed him in Catalan with a message that moved Laporta and which he thanked him for: 'Barça is precisely more than a club, and the Golden Boy is more than a prize.'",
  "The message referred to the link between the award, given to the best European player under 21, and La Masia, whose players have won it five times: Leo Messi (2005), Pedri (2021), Gavi (2022), Lamine Yamal (2024) and Pau Cubarsí (2026).",
  "The newspaper noted that Manchester United and Borussia Dortmund, the next clubs on the list of winners, have three each."
 ],
 "title_fr": "Barcelone : Cubarsí offrira son Golden Boy au public avant le match contre la Real Sociedad",
 "summary_fr": "Mundo Deportivo rapporte que Pau Cubarsí dédiera son trophée Golden Boy du meilleur joueur européen de moins de 21 ans au public lors de la cérémonie précédant le match Barcelone-Real Sociedad samedi au Spotify Camp Nou, et que le fondateur du prix, Massimo Franchi, a adressé à Joan Laporta un message en catalan affirmant que le Barça est « plus qu'un club » et le Golden Boy « plus qu'un prix ».",
 "body_fr": [
  "Mundo Deportivo rapporte que Pau Cubarsí dédiera son Golden Boy au public lors de la cérémonie qui précède le match Barcelone-Real Sociedad samedi, pour la 17e journée de Liga au Spotify Camp Nou, à 21 heures, heure espagnole, soit 23 heures à La Mecque.",
  "Le journal précise que le quotidien italien Tuttosport a remis le trophée au joueur lundi dernier lors d'un gala qu'il n'a pas pu suivre en personne à Turin, où Joan Laporta était présent après avoir lui aussi été distingué comme meilleur président européen.",
  "Il ajoute que le gala a donné lieu à un échange entre Massimo Franchi, fondateur du prix, et le président du Barça, au cours duquel le journaliste lui a adressé en catalan un message qui a ému Laporta et qu'il a remercié : « Le Barça est justement plus qu'un club, et le Golden Boy est plus qu'un prix. »",
  "Ce message faisait référence au lien entre le trophée, décerné au meilleur joueur européen de moins de 21 ans, et La Masia, dont les joueurs l'ont remporté cinq fois : Leo Messi (2005), Pedri (2021), Gavi (2022), Lamine Yamal (2024) et Pau Cubarsí (2026).",
  "Le journal note que Manchester United et le Borussia Dortmund, les clubs suivants au palmarès, comptent trois lauréats chacun."
 ],
 "title_arz": "برشلونة: كوبارسي هيدّي «جولدن بوي» للجمهور قبل ماتش سوسيداد",
 "summary_arz": "«موندو ديبورتيفو» قالت إن باو كوبارسي هيخصص جوايز «جولدن بوي» لأحسن لاعب أوروبي تحت 21 سنة للجمهور في احتفال قبل ماتش برشلونة وريال سوسيداد بكرة في «سبوتيفاي كامب نو»، وإن مؤسس الجايزة ماسيمو فرانكي بعت في حفل تورينو رسالة بالكاتالوني لخوان لابورتا بيقول فيها إن البارسا «أكتر من نادي» وإن الجايزة «أكتر من جايزة».",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن باو كوبارسي هيخصص جايزة «جولدن بوي» للجمهور في الاحتفالات اللي قبل ماتش برشلونة وريال سوسيداد بكرة السبت في الجولة 17 من الدوري الإسباني في «سبوتيفاي كامب نو»، الساعة 9 بالليل بتوقيت إسبانيا، يعني 11 بالليل بتوقيت مكة.",
  "والصحيفة قالت إن صحيفة «توتوسبورت» الإيطالية سلّمت الجايزة للاعب يوم الاتنين اللي فات في حفل ما قدرش يحضره بنفسه في تورينو، في وقت كان خوان لابورتا موجود هناك بعد ما اتكرم هو كمان كأحسن رئيس أوروبي.",
  "وزادت إن الحفل شاف كلام بين ماسيمو فرانكي، مؤسس الجايزة، ورئيس برشلونة، والصحافي بعت فيه رسالة بالكاتالوني اتأثر بيها لابورتا وشكره عليها: «البارسا هو بالتحديد أكتر من نادي، وجولدن بوي أكتر من جايزة».",
  "والرسالة كانت إشارة للصلة اللي قامت بين الجايزة، اللي بتتمنح لأحسن لاعب أوروبي تحت 21 سنة، ولا ماسيا اللي لاعيبتها كسبوها خمس مرات: ليو ميسي (2005) وبيدري (2021) وغافي (2022) ولامين يامال (2024) وباو كوبارسي (2026).",
  "وأشارت الصحيفة إن مانشستر يونايتد وبوروسيا دورتموند، وهما الناديين اللي بعدهم في عدد الفايزين، عند كل واحد فيهم تلات فايزين بس."
 ],
 "title_ary": "برشلونة: كوبارسي غادي يقدّم «غولدن بوي» للجمهور قبل ماتش سوسيداد",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي باو كوبارسي غادي يخصص جايزة «غولدن بوي» لأحسن لاعب أوروبي تحت 21 عام للجمهور فاحتفال قبل ماتش برشلونة وريال سوسيداد غدا ف«سبوتيفاي كامب نو»، وبلي مؤسس الجايزة ماسيمو فرانكي بعت فحفل تورينو رسالة بالكاتالونية لخوان لابورتا كيقول فيها بلي البارسا «أكثر من نادي» وبلي الجايزة «أكثر من جايزة».",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي باو كوبارسي غادي يخصص جايزة «غولدن بوي» للجمهور فالاحتفالات اللي قبل ماتش برشلونة وريال سوسيداد غدا السبت فالدورة 17 من الليغا ف«سبوتيفاي كامب نو»، فالساعة 9 دالليل بتوقيت إسبانيا، يعني 11 دالليل بتوقيت مكة.",
  "والجورنال قالت بلي صحيفة «توتوسبورت» الإيطالية سلّمت الجايزة للاعب نهار الاتنين اللي فات فحفل ما قدرش يحضرو بنفسو فتورينو، فوقتاش خوان لابورتا كان حاضر هناك من بعد ما تكرم هو حتى هو كأحسن رئيس أوروبي.",
  "وزادت بلي الحفل شاف هدرة بين ماسيمو فرانكي، مؤسس الجايزة، ورئيس برشلونة، والصحافي بعت فيها رسالة بالكاتالونية تأثر بها لابورتا وشكرو عليها: «البارسا هو بالضبط أكثر من نادي، وغولدن بوي أكثر من جايزة».",
  "والرسالة كانت إشارة للصلة اللي قامت بين الجايزة، اللي كتعطى لأحسن لاعب أوروبي تحت 21 عام، ولا ماسيا اللي لاعبينها ربحوها خمس مرات: ليو ميسي (2005) وبيدري (2021) وغافي (2022) ولامين يامال (2024) وباو كوبارسي (2026).",
  "وأشارت الجورنال بلي مانشستر يونايتد وبوروسيا دورتموند، وهوما الناديين اللي من بعدهم فعدد الفايزين، عند كل واحد فيهم ثلاثة فايزين غير."
 ],
 "title_arq": "برشلونة: كوبارسي غادي يقدّم «غولدن بوي» للجمهور قبل ماتش سوسيداد",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي باو كوبارسي غادي يخصص جايزة «غولدن بوي» لأحسن لاعب أوروبي تحت 21 عام للجمهور في احتفال قبل ماتش برشلونة وريال سوسيداد غدا في «سبوتيفاي كامب نو»، وبلي مؤسس الجايزة ماسيمو فرانكي بعت في حفل تورينو رسالة بالكاتالونية لخوان لابورتا يقول فيها بلي البارسا «أكثر من نادي» وبلي الجايزة «أكثر من جايزة».",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي باو كوبارسي غادي يخصص جايزة «غولدن بوي» للجمهور في الاحتفالات اللي قبل ماتش برشلونة وريال سوسيداد غدا السبت في الدورة 17 من الليغا في «سبوتيفاي كامب نو»، في الساعة 9 تاع الليل بتوقيت إسبانيا، يعني 11 تاع الليل بتوقيت مكة.",
  "والجورنال قالت بلي صحيفة «توتوسبورت» الإيطالية سلّمت الجايزة للاعب نهار الاتنين اللي فات في حفل ما قدرش يحضرو بنفسو في تورينو، في وقت خوان لابورتا كان حاضر هناك من بعد ما تكرم هو حتى هو كأحسن رئيس أوروبي.",
  "وزادت بلي الحفل شاف هدرة بين ماسيمو فرانكي، مؤسس الجايزة، ورئيس برشلونة، والصحافي بعت فيها رسالة بالكاتالونية تأثر بها لابورتا وشكرو عليها: «البارسا هو بالضبط أكثر من نادي، وغولدن بوي أكثر من جايزة».",
  "والرسالة كانت إشارة للصلة اللي قامت بين الجايزة، اللي تتعطى لأحسن لاعب أوروبي تحت 21 عام، ولا ماسيا اللي لاعبينها ربحوها خمس مرات: ليو ميسي (2005) وبيدري (2021) وغافي (2022) ولامين يامال (2024) وباو كوبارسي (2026).",
  "وأشارت الجورنال بلي مانشستر يونايتد وبوروسيا دورتموند، وهوما الناديين اللي من بعدهم في عدد الفايزين، عند كل واحد فيهم ثلاثة فايزين غير."
 ],
}

d['news'].insert(0, art)
d['photos']['cn396'] = {
 "src": "photos/cn396.jpg",
 "alt": "مبنى لا ماسيا، مركز التكوين أوريول تورت، صورة توضيحية",
 "pos": "50% 50%",
 "who": "مبنى لا ماسيا، مركز التكوين أوريول تورت (صورة توضيحية)",
 "who_en": "The La Masia Oriol Tort training centre building (illustrative photo)",
 "who_fr": "Le bâtiment de La Masia, centre de formation Oriol Tort (photo d’illustration)",
 "author": "Enric",
 "author_en": "Enric",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:027_La_Masia,_centre_de_formaci%C3%B3_Oriol_Tort,_ciutat_esportiva_Joan_Gamper_(Sant_Joan_Desp%C3%AD).jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
