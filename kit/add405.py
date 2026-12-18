import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "405",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T11:24:37Z",
 "photo": "cn405",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: طقس غوردون قبل كل مباراة... يتخيل التسديدة وحيدًا عند حدود منطقة الجزاء",
 "summary": "ذكرت «موندو ديبورتيفو» أن أنتوني غوردون اعتاد قبل كل مباراة أن يبتعد عن زملائه في الدقائق التي يقضيها الفريق على أرض الملعب قبل ساعة ونصف من البداية، ويقف وحده عند حدود منطقة الجزاء التي سيهاجمها من اليسار بقدمه اليمنى، ويستحضر في ذهنه قطع الكرة والتصويب، وأنه يدرس عادات المدافع الذي يواجهه.",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن أنتوني غوردون، مهاجم برشلونة (25 عامًا) الذي وصل الصيف الماضي من نيوكاسل، معروف بولعه بعلم النفس الرياضي والتأمل، وأن أحد تمارينه المعتادة تخيّل المباراة قبل 48 ساعة في غرفة خالية، واستحضار المواقف التي قد تطرأ فيها.",
  "وأوضحت الصحيفة أن مصورها بيري بونتي اكتشف طقسه قبل كل لقاء: حين يصل الفريق إلى الملعب، سواء في «سبوتيفاي كامب نو» أو في التنقلات، ينزل اللاعبون إلى أرض الملعب قبل ساعة ونصف من المباراة وهم ما زالوا بملابس التدريب ودون المرور بغرفة تغيير الملابس، ولكل واحد طريقته في تلك اللحظات، بينما يخصص غوردون دقائق للتخيل لكن على أرض الملعب نفسها.",
  "وأضافت أن الدولي الإنجليزي يتوجه إلى زاوية منطقة الجزاء، تحديدًا المساحة التي سيهاجمها حين يدخل من اليسار بقدمه اليمنى، ويقف هناك وحده وسماعاته رفيقه الوحيد، ويراقب المنطقة والمرمى ويتخيل قطعه للكرة إلى الخارج وتسديدته، وهي إحدى مهاراته المميزة، وأنه فعل ذلك في مباريات أخيرة قبل «برشلونة-مانشستر سيتي» في دوري أبطال أوروبا وقبل «مالقة-برشلونة» في «لا روزاليدا».",
  "وأشارت إلى أنه إلى جانب تخيل المباراة يميل إلى دراسة منافسيه وعاداتهم، فيحلل طريقة دفاع المدافع الذي يواجهه وبأي قدم يذهب إلى الكرة وما إذا كان يصعد كثيرًا في الهجوم.",
  "وذكّرت الصحيفة بما قاله غوردون في مقابلة مع غاري نيفيل في 2024: «بعض اللاعبين يخرجون فقط ليلعبوا ويركنون إلى الحدس. أنا لا. وأحب ذلك. سمعت محمد صلاح يتحدث عن الأمر واهتممت أكثر لأنه آلة مطلقة وفائز»."
 ],
 "title_en": "Barcelona: Gordon's pre-match ritual, picturing his shot alone at the edge of the box",
 "summary_en": "Mundo Deportivo reported that Anthony Gordon makes a habit before every match of stepping away from his team-mates on the pitch, standing alone at the corner of the box he will attack from the left with his right foot, picturing his cut inside and shot, and studying the habits of the defender facing him.",
 "body_en": [
  "Mundo Deportivo reported that Anthony Gordon, the 25-year-old Barcelona forward who arrived from Newcastle last summer, is known for his passion for sports psychology and meditation, and that one of his regular exercises is visualising the match 48 hours earlier in a lonely room, imagining situations that may arise.",
  "The newspaper said its photographer Pere Puntí discovered his ritual before every game: when the team arrive at the stadium, at Spotify Camp Nou or away, the players step onto the pitch 90 minutes before kick-off still in tracksuits without going through the dressing room, and each handles those moments his own way, while Gordon spends minutes visualising on the pitch itself.",
  "It added that the England international heads for the corner of the penalty area, specifically the space he will attack when he comes in from the left on his right foot, stands there alone with his headphones for company, watches the area and the goal and pictures his cut outside and his shot, one of his specialities, and that he did so before recent games including Barcelona-Manchester City in the Champions League and Malaga-Barcelona at La Rosaleda.",
  "It noted that besides visualising the match he tends to study his opponents and their habits, analysing how his marker defends, which foot he uses to go for the ball and whether he pushes forward a lot.",
  "The newspaper recalled what Gordon said in a 2024 interview with Gary Neville: 'Some just go out and play on instinct. I don't. And I love it. I heard Mohamed Salah talk about it and got more interested because he's an absolute machine and a winner.'"
 ],
 "title_fr": "Barcelone : le rituel d'avant-match de Gordon, qui imagine sa frappe seul à l'entrée de la surface",
 "summary_fr": "Mundo Deportivo rapporte qu'Anthony Gordon a l'habitude, avant chaque match, de s'écarter de ses coéquipiers sur la pelouse, de se placer seul à l'angle de la surface qu'il attaquera depuis la gauche de son pied droit, d'y imaginer son crochet et sa frappe, et d'étudier les habitudes du défenseur qu'il affronte.",
 "body_fr": [
  "Mundo Deportivo rapporte qu'Anthony Gordon, attaquant de 25 ans du Barça arrivé de Newcastle l'été dernier, est connu pour sa passion pour la psychologie du sport et la méditation, et que l'un de ses exercices habituels consiste à visualiser le match 48 heures avant dans une pièce solitaire, en imaginant les situations possibles.",
  "Le journal indique que son photographe Pere Puntí a découvert son rituel d'avant-match : quand l'équipe arrive au stade, au Spotify Camp Nou ou à l'extérieur, les joueurs foulent la pelouse une heure et demie avant le coup d'envoi, encore en survêtement et sans passer par le vestiaire, chacun vivant ce moment à sa manière, Gordon y consacrant quelques minutes de visualisation sur la pelouse elle-même.",
  "Il ajoute que l'international anglais se dirige vers l'angle de la surface, précisément l'espace qu'il attaquera en entrant de la gauche sur son pied droit, s'y tient seul avec ses écouteurs pour seule compagnie, observe la zone et le but et imagine son crochet extérieur et sa frappe, l'une de ses spécialités, ce qu'il a fait avant des matches récents dont Barça-Manchester City en Ligue des champions et Malaga-Barça à La Rosaleda.",
  "Il note qu'outre la visualisation du match, il étudie ses adversaires et leurs habitudes, analysant la défense de son vis-à-vis, le pied avec lequel il va au ballon et sa propension à monter.",
  "Le journal rappelle ce que Gordon avait déclaré dans un entretien avec Gary Neville en 2024 : « Certains sortent simplement jouer à l'instinct. Moi, non. Et j'adore ça. J'ai entendu Mohamed Salah en parler et je me suis intéressé davantage parce que c'est une machine absolue et un gagnant. »"
 ],
 "title_arz": "برشلونة: طقس غوردون قبل كل ماتش... بيتخيل التسديدة لوحده على حدود منطقة الجزاء",
 "summary_arz": "«موندو ديبورتيفو» قالت إن أنتوني غوردون اتعوّد قبل كل ماتش يبعد عن زمايله في الدقايق اللي الفريق بيقضيها على الملعب قبل ساعة ونص من البداية، ويقف لوحده عند حدود منطقة الجزاء اللي هيهاجمها من الشمال بقدمه اليمين، ويستحضر في دماغه قطع الكرة والتسديدة، وإنه بيدرس عادات المدافع اللي بيواجهه.",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن أنتوني غوردون، مهاجم برشلونة (25 سنة) اللي وصل الصيف اللي فات من نيوكاسل، معروف بحبه لعلم النفس الرياضي والتأمل، وإن واحد من تمارينه المعتادة إنه يتخيل الماتش قبل 48 ساعة في أوضة فاضية، ويستحضر المواقف اللي ممكن تحصل.",
  "والصحيفة قالت إن مصورها بيري بونتي اكتشف طقسه قبل كل لقاء: لما الفريق يوصل الملعب، سواء في «سبوتيفاي كامب نو» أو في التنقلات، اللاعيبة بينزلوا الملعب قبل ساعة ونص من الماتش وهم لسه بلبس التمرين ومن غير ما يعدوا على غرفة تغيير الملابس، وكل واحد ليه طريقته في اللحظات دي، وغوردون بيخصص دقايق للتخيل بس على الملعب نفسه.",
  "وزادت إن الدولي الإنجليزي بيروح لزاوية منطقة الجزاء، تحديدًا المساحة اللي هيهاجمها لما يدخل من الشمال بقدمه اليمين، ويقف هناك لوحده والسماعات رفيقه الوحيد، ويراقب المنطقة والمرمى ويتخيل قطعه للكرة للخارج وتسديدته، وهي واحدة من مهاراته المميزة، وإنه عمل كده في ماتشات أخيرة قبل «برشلونة-مانشستر سيتي» في دوري أبطال أوروبا وقبل «مالقة-برشلونة» في «لا روزاليدا».",
  "وأشارت إنه جانب تخيل الماتش بيميل يدرس منافسيه وعاداتهم، فبيحلل طريقة دفاع المدافع اللي بيواجهه وبأي قدم بيروح للكرة وإذا كان بيطلع كتير في الهجوم.",
  "والصحيفة فكّرت باللي قاله غوردون في مقابلة مع غاري نيفيل في 2024: «بعض اللاعيبة بيطلعوا بس يلعبوا ويركنوا للحدس. أنا لأ. وبحب ده. سمعت محمد صلاح بيتكلم عن الموضوع واهتميت أكتر لأنه آلة مطلقة وفايز»."
 ],
 "title_ary": "برشلونة: طقس غوردون قبل كل ماتش... كيتخيل التسديدة بوحدو على حدود منطقة الجزاء",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي أنتوني غوردون تعوّد قبل كل ماتش يبعد على زملاؤه فالدقايق اللي كيديرها الفريق فالتيران قبل ساعة ونص من البداية، وكيقف بوحدو عند حدود منطقة الجزاء اللي غادي يهاجمها من اليسار بقدمه اليمين، وكيستحضر فبالو قطع الكرة والتسديدة، وبلي كيدرس عادات المدافع اللي كيواجهو.",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي أنتوني غوردون، مهاجم برشلونة (25 عام) اللي وصل الصيف اللي فات من نيوكاسل، معروف بحبو لعلم النفس الرياضي والتأمل، وبلي واحد من تمارينو المعتادة هو يتخيل الماتش قبل 48 ساعة فبيت خاوي، وكيستحضر المواقف اللي ممكن توقع.",
  "والجورنال قالت بلي مصورها بيري بونتي كتشف الطقس ديالو قبل كل لقاء: منين الفريق كيوصل للتيران، سواء ف«سبوتيفاي كامب نو» ولا فالتنقلات، اللاعبين كينزلو للتيران قبل ساعة ونص من الماتش وهم مازال بلباس التمرين وبلا ما يدوزو على بيت تبديل اللباس، وكل واحد عندو طريقتو فهاد اللحظات، وغوردون كيخصص دقايق للتخيل ولكن فالتيران نفسو.",
  "وزادت بلي الدولي الإنجليزي كيمشي لزاوية منطقة الجزاء، بالضبط المساحة اللي غادي يهاجمها منين كيدخل من اليسار بقدمه اليمين، وكيقف تما بوحدو والسماعات رفيقو الوحيد، وكيراقب المنطقة والمرمى وكيتخيل قطعو للكرة للخارج وتسديدتو، وهي واحدة من مهاراتو المميزة، وبلي دار هادشي فماتشات أخيرة قبل «برشلونة-مانشستر سيتي» فدوري أبطال أوروبا وقبل «مالقة-برشلونة» ف«لا روزاليدا».",
  "وأشارت بلي حدا تخيل الماتش كيميل يدرس منافسيه وعاداتهم، فكيحلل طريقة دفاع المدافع اللي كيواجهو وبأي قدم كيمشي للكرة وواش كيطلع بزاف فالهجوم.",
  "والجورنال ذكّرات باللي قالو غوردون فمقابلة مع غاري نيفيل ف2024: «بعض اللاعبين كيخرجو غير يلعبو وكيعتمدو على الحدس. أنا لا. وكنحب هادشي. سمعت محمد صلاح كيهدر على الموضوع واهتميت أكثر حيت هو آلة مطلقة وفايز»."
 ],
 "title_arq": "برشلونة: طقس غوردون قبل كل ماتش... يتخيل التسديدة بوحدو على حدود منطقة الجزاء",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي أنتوني غوردون تعوّد قبل كل ماتش يبعد على زملاؤه في الدقايق اللي يديرها الفريق في التيران قبل ساعة ونص من البداية، ويقف بوحدو عند حدود منطقة الجزاء اللي غادي يهاجمها من اليسار بقدمه اليمين، ويستحضر في بالو قطع الكرة والتسديدة، وبلي يدرس عادات المدافع اللي يواجهو.",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي أنتوني غوردون، مهاجم برشلونة (25 عام) اللي وصل الصيف اللي فات من نيوكاسل، معروف بحبو لعلم النفس الرياضي والتأمل، وبلي واحد من تمارينو المعتادة هو يتخيل الماتش قبل 48 ساعة في بيت خاوي، ويستحضر المواقف اللي ممكن توقع.",
  "والجورنال قالت بلي مصورها بيري بونتي كتشف الطقس تاعو قبل كل لقاء: منين الفريق يوصل للتيران، سواء في «سبوتيفاي كامب نو» ولا في التنقلات، اللاعبين ينزلو للتيران قبل ساعة ونص من الماتش وهم مازال بلباس التمرين وبلا ما يدوزو على بيت تبديل اللباس، وكل واحد عندو طريقتو في هاد اللحظات، وغوردون يخصص دقايق للتخيل ولكن في التيران نفسو.",
  "وزادت بلي الدولي الإنجليزي يمشي لزاوية منطقة الجزاء، بالضبط المساحة اللي غادي يهاجمها منين يدخل من اليسار بقدمه اليمين، ويقف تما بوحدو والسماعات رفيقو الوحيد، ويراقب المنطقة والمرمى ويتخيل قطعو للكرة للخارج وتسديدتو، وهي واحدة من مهاراتو المميزة، وبلي دار هادشي في ماتشات أخيرة قبل «برشلونة-مانشستر سيتي» في دوري أبطال أوروبا وقبل «مالقة-برشلونة» في «لا روزاليدا».",
  "وأشارت بلي حدا تخيل الماتش يميل يدرس منافسيه وعاداتهم، فيحلل طريقة دفاع المدافع اللي يواجهو وبأي قدم يمشي للكرة وواش يطلع بزاف في الهجوم.",
  "والجورنال ذكّرات باللي قالو غوردون في مقابلة مع غاري نيفيل في 2024: «بعض اللاعبين يخرجو غير يلعبو ويعتمدو على الحدس. أنا لا. ونحب هادشي. سمعت محمد صلاح يهدر على الموضوع واهتميت أكثر حيت هو آلة مطلقة وفايز»."
 ],
}

d['news'].insert(0, art)
d['photos']['cn405'] = {
 "src": "photos/cn405.jpg",
 "alt": "أنتوني غوردون (رقم 18) مع منتخب إنجلترا في مونديال 2026",
 "pos": "50% 30%",
 "who": "أنتوني غوردون (رقم 18) مع منتخب إنجلترا أمام غانا في مونديال 2026",
 "who_en": "Anthony Gordon (18) with England against Ghana at the 2026 World Cup",
 "who_fr": "Anthony Gordon (18) avec l’Angleterre contre le Ghana au Mondial 2026",
 "author": "YantsImages",
 "author_en": "YantsImages",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Anthony_Gordon_18_England_v_Ghana_at_2026_Fifa_World_Cup_by_YantsImages_01.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
