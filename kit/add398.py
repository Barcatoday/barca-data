import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "398",
 "category": "انتقالات (إشاعة)",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T08:17:34Z",
 "photo": "cn398",
 "source": "بي بي سي (نقلًا عن «موندو ديبورتيفو»)",
 "title": "برشلونة: النادي يتابع هالاند... و«موندو» تتحدث عن إمكان التحرك نهاية الموسم",
 "summary": "ذكرت نشرة الشائعات في موقع «بي بي سي» نقلًا عن صحيفة «موندو ديبورتيفو» أن برشلونة يتابع مهاجم مانشستر سيتي إيرلينغ هالاند (26 عامًا)، وأنه قد يتحرك لضمه في نهاية الموسم، من دون أن تتحدث عن عرض أو مفاوضات أو اتصالات.",
 "body": [
  "ذكرت نشرة الشائعات في موقع «بي بي سي» نقلًا عن صحيفة «موندو ديبورتيفو» أن برشلونة يتابع مهاجم مانشستر سيتي إيرلينغ هالاند، وأنه قد يتحرك لضم النرويجي (26 عامًا) في نهاية الموسم.",
  "والسطر جاء في عمود يجمع أخبار الصحافة الأوروبية، ونُسب فيه إلى «موندو ديبورتيفو»، من دون أن يتحدث عن عرض أو مفاوضات أو اتصالات بين النادي واللاعب أو ناديه.",
  "وكانت «موندو ديبورتيفو» قد ذكرت في تحليل سابق أن أحد أهداف الإدارة الرياضية في برشلونة الصيف الماضي كان التعاقد مع مهاجم صريح بعد نهاية دورة روبرت ليفاندوفسكي ورحيل فيران توريس، وأنه بعد عدم وصول أي مهاجم اعتمد هانزي فليك على رافينيا في قلب الهجوم.",
  "ويتصدر برشلونة ترتيب الدوري الإسباني قبل مواجهة ريال سوسيداد غدًا السبت في الجولة السابعة عشرة، في آخر مباراة له هذا العام."
 ],
 "title_en": "Barcelona: the club are monitoring Haaland, with Mundo Deportivo floating a move at the end of the season",
 "summary_en": "The BBC's gossip column, citing Mundo Deportivo, reported that Barcelona are keeping tabs on Manchester City striker Erling Haaland, 26, and could move for the Norway international at the end of the season, without mentioning an offer, negotiations or contact.",
 "body_en": [
  "The BBC's gossip column, citing Mundo Deportivo, reported that Barcelona are keeping tabs on Manchester City striker Erling Haaland and could move for the 26-year-old Norwegian at the end of the season.",
  "The line appeared in a column rounding up the European press and was attributed to Mundo Deportivo, without mention of an offer, negotiations or contact between the club and the player or his side.",
  "Mundo Deportivo had said in an earlier analysis that one of Barcelona's sporting department's aims last summer was to sign an out-and-out striker after Robert Lewandowski's cycle ended and Ferran Torres left, and that with nobody arriving Hansi Flick used Raphinha through the middle.",
  "Barcelona top the LaLiga table before Saturday's game against Real Sociedad in the 17th round, their last match of the year."
 ],
 "title_fr": "Barcelone : le club suit Haaland, Mundo Deportivo évoquant une offensive en fin de saison",
 "summary_fr": "La rubrique des rumeurs de la BBC, citant Mundo Deportivo, rapporte que le Barça suit l'attaquant de Manchester City Erling Haaland, 26 ans, et pourrait passer à l'action en fin de saison, sans mentionner d'offre, de négociations ni de contacts.",
 "body_fr": [
  "La rubrique des rumeurs de la BBC, citant Mundo Deportivo, rapporte que le Barça suit l'attaquant de Manchester City Erling Haaland et pourrait passer à l'action pour le Norvégien de 26 ans en fin de saison.",
  "L'information figure dans une rubrique qui compile la presse européenne et est attribuée à Mundo Deportivo, sans mention d'offre, de négociations ni de contacts entre le club et le joueur ou son club.",
  "Mundo Deportivo avait indiqué dans une précédente analyse que l'un des objectifs de la direction sportive l'été dernier était de recruter un avant-centre après la fin du cycle de Robert Lewandowski et le départ de Ferran Torres, et que, faute d'arrivée, Hansi Flick avait utilisé Raphinha dans l'axe.",
  "Le Barça est leader de la Liga avant le match de samedi contre la Real Sociedad, 17e journée et dernier match de l'année."
 ],
 "title_arz": "برشلونة: النادي بيتابع هالاند... و«موندو» بتتكلم عن إمكان التحرك آخر الموسم",
 "summary_arz": "نشرة الشائعات في موقع «بي بي سي» نقلًا عن صحيفة «موندو ديبورتيفو» قالت إن برشلونة بيتابع مهاجم مانشستر سيتي إيرلينغ هالاند (26 سنة)، وإنه ممكن يتحرك لضمه آخر الموسم، من غير ما تتكلم عن عرض ولا مفاوضات ولا اتصالات.",
 "body_arz": [
  "نشرة الشائعات في موقع «بي بي سي» نقلًا عن صحيفة «موندو ديبورتيفو» قالت إن برشلونة بيتابع مهاجم مانشستر سيتي إيرلينغ هالاند، وإنه ممكن يتحرك لضم النرويجي (26 سنة) آخر الموسم.",
  "والسطر جه في عمود بيجمع أخبار الصحافة الأوروبية، واتنسب فيه لـ«موندو ديبورتيفو»، من غير ما يتكلم عن عرض ولا مفاوضات ولا اتصالات بين النادي واللاعب أو ناديه.",
  "وكانت «موندو ديبورتيفو» قالت في تحليل قبل كده إن واحد من أهداف الإدارة الرياضية في برشلونة الصيف اللي فات كان التعاقد مع مهاجم صريح بعد نهاية دورة روبرت ليفاندوفسكي ومشية فيران توريس، وإنه بعد ما مجاش مهاجم هانزي فليك اعتمد على رافينيا في قلب الهجوم.",
  "وبرشلونة متصدر الدوري الإسباني قبل ماتش ريال سوسيداد بكرة السبت في الجولة 17، في آخر ماتش ليه السنة دي."
 ],
 "title_ary": "برشلونة: النادي كيتبع هالاند... و«موندو» كتهدر على إمكان التحرك فآخر الموسم",
 "summary_ary": "نشرة الشائعات فموقع «بي بي سي» نقلًا على صحيفة «موندو ديبورتيفو» قالت بلي برشلونة كيتبع مهاجم مانشستر سيتي إيرلينغ هالاند (26 عام)، وبلي ممكن يتحرك باش يضمو فآخر الموسم، بلا ما تهدر على عرض ولا مفاوضات ولا اتصالات.",
 "body_ary": [
  "نشرة الشائعات فموقع «بي بي سي» نقلًا على صحيفة «موندو ديبورتيفو» قالت بلي برشلونة كيتبع مهاجم مانشستر سيتي إيرلينغ هالاند، وبلي ممكن يتحرك باش يضم النرويجي (26 عام) فآخر الموسم.",
  "والسطر جا فعمود كيجمع أخبار الصحافة الأوروبية، واتنسب فيه ل«موندو ديبورتيفو»، بلا ما تهدر على عرض ولا مفاوضات ولا اتصالات بين النادي واللاعب ولا ناديه.",
  "وكانت «موندو ديبورتيفو» قالت فتحليل قبل كده بلي واحد من أهداف الإدارة الرياضية فبرشلونة الصيف اللي فات كان التعاقد مع مهاجم صريح من بعد نهاية دورة روبرت ليفاندوفسكي ومشية فيران توريس، وبلي من بعد ما جا حتى مهاجم هانزي فليك عوّل على رافينيا فقلب الهجوم.",
  "وبرشلونة متصدر الليغا قبل ماتش ريال سوسيداد غدا السبت فالدورة 17، فآخر ماتش ليه هاد العام."
 ],
 "title_arq": "برشلونة: النادي يتبع هالاند... و«موندو» تهدر على إمكان التحرك في آخر الموسم",
 "summary_arq": "نشرة الشائعات في موقع «بي بي سي» نقلًا على صحيفة «موندو ديبورتيفو» قالت بلي برشلونة يتبع مهاجم مانشستر سيتي إيرلينغ هالاند (26 عام)، وبلي ممكن يتحرك باش يضمو في آخر الموسم، بلا ما تهدر على عرض ولا مفاوضات ولا اتصالات.",
 "body_arq": [
  "نشرة الشائعات في موقع «بي بي سي» نقلًا على صحيفة «موندو ديبورتيفو» قالت بلي برشلونة يتبع مهاجم مانشستر سيتي إيرلينغ هالاند، وبلي ممكن يتحرك باش يضم النرويجي (26 عام) في آخر الموسم.",
  "والسطر جا في عمود يجمع أخبار الصحافة الأوروبية، واتنسب فيه ل«موندو ديبورتيفو»، بلا ما تهدر على عرض ولا مفاوضات ولا اتصالات بين النادي واللاعب ولا ناديه.",
  "وكانت «موندو ديبورتيفو» قالت في تحليل قبل كده بلي واحد من أهداف الإدارة الرياضية في برشلونة الصيف اللي فات كان التعاقد مع مهاجم صريح من بعد نهاية دورة روبرت ليفاندوفسكي ومشية فيران توريس، وبلي من بعد ما جا حتى مهاجم هانزي فليك عوّل على رافينيا في قلب الهجوم.",
  "وبرشلونة متصدر الليغا قبل ماتش ريال سوسيداد غدا السبت في الدورة 17، في آخر ماتش ليه هاد العام."
 ],
}

d['news'].insert(0, art)
d['photos']['cn398'] = {
 "src": "photos/cn398.jpg",
 "alt": "مدخل ملعب كامب نو وشعار النادي، صورة توضيحية",
 "pos": "50% 50%",
 "who": "مدخل ملعب كامب نو وشعار النادي (صورة توضيحية)",
 "who_en": "The Camp Nou entrance with the club crest (illustrative photo)",
 "who_fr": "L’entrée du Camp Nou et l’écusson du club (photo d’illustration)",
 "author": "Oh-Barcelona.com",
 "author_en": "Oh-Barcelona.com",
 "license": "CC BY 2.0",
 "page": "https://commons.wikimedia.org/wiki/File:Entrance_Camp_Nou_(7400299302).jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
