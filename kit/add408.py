import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "408",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T12:27:00Z",
 "photo": "cn408",
 "source": "«أس» نقلًا عن «بارسا يونيفرسال»",
 "evidence": "official",
 "title": "فليك: البطاقة الحمراء لكانسيلو لم تكن عادلة... وأنا سعيد بهذا الفريق",
 "summary": "قال هانزي فليك في مؤتمر صحافي قبل مواجهة ريال سوسيداد إنه لا يعتقد أن البطاقة الحمراء لجواو كانسيلو أمام سرقسطة كانت عادلة وإنه لم يحبذ القرار، وأشاد بقدرات اللاعب، وأكد أن بيدري وتشافي إسبارت متاحان، وأنه سعيد بالفريق ولا يطلب تعزيزات، ووصف غوردون وأديمي بأنهما صفقتان رائعتان.",
 "body": [
  "قال هانزي فليك، مدرب برشلونة، في مؤتمر صحافي قبل مواجهة ريال سوسيداد في ختام 2026 إن فريقه لا يستطيع التراخي: «هذا يمكن أن يتغير بسرعة كبيرة، علينا أن نكون مركزين جدًا. هذه طريقتنا في التفكير، نحن نتوقع الأفضل دائمًا من هذا الفريق».",
  "وأكد المدرب الألماني أن بيدري سيكون متاحًا في مباراة الغد ويمكن أن يحصل على وقت لعب، وكذلك تشافي إسبارت: «أعتقد أنه وقت جيد لإعادتهما إلى القائمة. بدا لي أنهما في حالة جيدة، ومن الرائع رؤيتهما يلعبان بهذا المستوى».",
  "وفي شأن طرد جواو كانسيلو أمام ريال سرقسطة في كأس الملك، قال فليك إنه لا يعتقد أن القرار كان عادلًا: «قام بحركة، لكن هكذا هي الأمور، الحكام فسروها بهذه الطريقة. لم يعجبني ذلك»، مضيفًا: «كانسيلو لاعب جيد جدًا، وهو رائع بالكرة، تمريرته الأخيرة وعرضياته ممتازة».",
  "وعن سوق الانتقالات وحاجة الفريق إلى مدافع، قال: «بالنسبة لي الأمر واضح، أنا سعيد جدًا بهذا الفريق. علينا أن نعمل مع الجميع لمواصلة التحسن ورفع مستوانا. وإذا أراد أحدهم الرحيل فعلينا أن نقيّم الوضع».",
  "وأشاد فليك بمهاجميه أنتوني غوردون وكاريم أديمي: «لعبا بشكل جيد جدًا خلال الأشهر الخمسة الأخيرة، وهما خياران رائعان في الهجوم. أديمي يضيف مباشرة أكبر، وغوردون يمنح سيطرة أكبر. الأمر يتوقف على الحالة، فهما قادران على خلق الفرص فورًا. أنا سعيد جدًا بهما، كانتا صفقتين رائعتين، ويقدمان ما نحتاجه».",
  "وعن لامين يامال قال إنه يأمل أن يعود لمباراة إسبانيول: «سيعمل بجد، ونحن نتطلع لرؤيته في الديربي»، وعن رسالة خوان لابورتا في أعياد الميلاد قال: «الطريق طويل. يمكننا أن نحلم، وهذا رائع، لكن علينا أن نعمل بجد لتحقيق أهدافنا، وأن نمضي خطوة بخطوة وأن نستحقها. علينا أن نبذل كل ما لدينا»."
 ],
 "title_en": "Flick: Cancelo's red card was not fair, and I am happy with this team",
 "summary_en": "Hansi Flick said in his pre-match press conference before Real Sociedad that he does not think Joao Cancelo's red card against Zaragoza was fair and that he did not like the decision, praised the defender's qualities, confirmed Pedri and Xavi Espart are available, said he is happy with the squad and not asking for signings, and described Gordon and Adeyemi as great signings.",
 "body_en": [
  "Hansi Flick, the Barcelona coach, said in his press conference before the Real Sociedad match that closes 2026 that his team cannot afford to relax: 'This can change very quickly; we have to be very, very focused. That's our mindset. We always expect the best from this team.'",
  "The German coach confirmed that Pedri will be available tomorrow and could get some playing time, as could Xavi Espart: 'I think it's a good time to bring them back into the squad. They've looked good to me. It's great to see them performing at this level.'",
  "On Joao Cancelo's red card against Real Zaragoza in the Copa del Rey, Flick said he does not think the decision was fair: 'He made a gesture. But that's the way it is. The referees interpreted it that way. I didn't like it', adding: 'Cancelo is a very good player; he's fantastic on the ball. His final pass and his crosses are brilliant.'",
  "On the transfer market and whether the team need a defender, he said: 'For me, it's clear. I'm very happy with this team. We have to work with everyone to keep improving and raising our standards. If anyone wants to leave, we'll have to assess the situation.'",
  "Flick praised his forwards Anthony Gordon and Karim Adeyemi: 'Both have been performing very well over the last five months. They're both fantastic options in attack. Adeyemi brings more directness, whilst Gordon offers more control. It depends on the situation; they can create chances straight away. I'm very happy with both of them. They've been great signings. They deliver when we need them.'",
  "On Lamine Yamal he said he hopes the player returns for the Espanyol match: 'He will work hard; we're looking forward to seeing him in the derby', and on Joan Laporta's Christmas message: 'There's a long way to go. We can dream - it's fantastic. But we have to work hard to achieve our goals. We have to take it step by step and earn it. We have to give it our all.'"
 ],
 "title_fr": "Flick : le rouge de Cancelo n'était pas juste, et je suis heureux avec cette équipe",
 "summary_fr": "Hansi Flick a déclaré en conférence de presse avant la Real Sociedad qu'il ne pense pas que le carton rouge de Joao Cancelo contre Saragosse était juste et que la décision ne lui a pas plu, a loué les qualités du défenseur, confirmé que Pedri et Xavi Espart sont disponibles, affirmé être heureux de l'effectif sans réclamer de recrues, et qualifié Gordon et Adeyemi de très bonnes recrues.",
 "body_fr": [
  "Hansi Flick, l'entraîneur du Barça, a déclaré en conférence de presse avant le match contre la Real Sociedad qui clôt 2026 que son équipe ne peut pas se relâcher : « Cela peut changer très vite ; nous devons être très, très concentrés. C'est notre état d'esprit. Nous attendons toujours le meilleur de cette équipe. »",
  "L'entraîneur allemand a confirmé que Pedri sera disponible demain et pourrait avoir du temps de jeu, comme Xavi Espart : « Je pense que c'est le bon moment pour les réintégrer au groupe. Ils m'ont paru bien. C'est formidable de les voir à ce niveau. »",
  "Sur le carton rouge de Joao Cancelo contre Saragosse en Coupe du Roi, Flick a dit ne pas trouver la décision juste : « Il a fait un geste. Mais c'est ainsi. Les arbitres l'ont interprété comme ça. Cela ne m'a pas plu », ajoutant : « Cancelo est un très bon joueur ; il est fantastique balle au pied. Sa dernière passe et ses centres sont brillants. »",
  "Sur le marché des transferts et le besoin d'un défenseur, il a déclaré : « Pour moi, c'est clair. Je suis très heureux avec cette équipe. Nous devons travailler avec tout le monde pour continuer à progresser et élever notre niveau. Si quelqu'un veut partir, nous devrons évaluer la situation. »",
  "Flick a loué ses attaquants Anthony Gordon et Karim Adeyemi : « Les deux ont très bien joué ces cinq derniers mois. Ce sont deux options fantastiques en attaque. Adeyemi apporte plus de verticalité, Gordon plus de contrôle. Cela dépend de la situation ; ils peuvent créer des occasions immédiatement. Je suis très heureux des deux. Ce sont de très bonnes recrues. Ils répondent quand nous en avons besoin. »",
  "Sur Lamine Yamal, il a dit espérer son retour pour le match contre l'Espanyol : « Il va travailler dur ; nous avons hâte de le voir dans le derby », et sur le message de Noël de Joan Laporta : « Il reste un long chemin. Nous pouvons rêver, c'est formidable. Mais nous devons travailler dur pour atteindre nos objectifs. Nous devons avancer pas à pas et le mériter. Nous devons tout donner. »"
 ],
 "title_arz": "فليك: الكارت الأحمر لكانسيلو ما كانش عادل... وأنا مبسوط بالفريق ده",
 "summary_arz": "هانزي فليك قال في مؤتمر صحافي قبل ماتش ريال سوسيداد إنه مش شايف إن الكارت الأحمر لجواو كانسيلو قدام سرقسطة كان عادل وإن القرار ما عجبوش، وأشاد بقدرات اللاعب، وأكد إن بيدري وتشافي إسبارت متاحين، وإنه مبسوط بالفريق ومش بيطلب تعزيزات، ووصف غوردون وأديمي بإنهم صفقتين حلوين.",
 "body_arz": [
  "هانزي فليك، مدرب برشلونة، قال في مؤتمر صحافي قبل ماتش ريال سوسيداد اللي بيقفل 2026 إن فريقه ما يقدرش يتراخى: «ده ممكن يتغير بسرعة كبيرة، لازم نكون مركزين جدًا. دي طريقتنا في التفكير، إحنا بنتوقع الأفضل دايمًا من الفريق ده».",
  "والمدرب الألماني أكد إن بيدري هيكون متاح في ماتش بكرة وممكن ياخد وقت لعب، وكمان تشافي إسبارت: «أعتقد إنه وقت كويس نرجّعهم للقائمة. شفتهم في حالة كويسة، وجميل جدًا نشوفهم بيلعبوا بالمستوى ده».",
  "وعن طرد جواو كانسيلو قدام ريال سرقسطة في كأس الملك، فليك قال إنه مش شايف القرار عادل: «عمل حركة، بس كده الأمور ماشية، الحكام فسروها بالطريقة دي. ما عجبنيش»، وزاد: «كانسيلو لاعب كويس جدًا، وهو رائع بالكرة، تمريرته الأخيرة وعرضياته ممتازة».",
  "وعن سوق الانتقالات وحاجة الفريق لمدافع، قال: «بالنسبة لي الموضوع واضح، أنا مبسوط جدًا بالفريق ده. لازم نشتغل مع الكل علشان نتحسن ونرفع مستوانا. ولو حد عايز يمشي لازم نقيّم الوضع».",
  "وفليك أشاد بمهاجميه أنتوني غوردون وكاريم أديمي: «اتألقوا جدًا في الخمس شهور الأخيرة، وهما خيارين حلوين في الهجوم. أديمي بيضيف مباشرة أكتر، وغوردون بيدي سيطرة أكتر. الموضوع بيتوقف على الحالة، وهما قادرين يخلقوا فرص فورًا. أنا مبسوط جدًا بيهم، كانوا صفقتين حلوين، وبيقدموا اللي محتاجينه».",
  "وعن لامين يامال قال إنه بيتمنى رجوعه لماتش إسبانيول: «هيشتغل بجد، وإحنا متشوقين نشوفه في الديربي»، وعن رسالة خوان لابورتا في الكريسماس قال: «الطريق طويل. نقدر نحلم، وده حلو، بس لازم نشتغل بجد علشان نحقق أهدافنا، ونمشي خطوة بخطوة ونستاهلها. لازم ندّي كل اللي عندنا»."
 ],
 "title_ary": "فليك: الكارت الأحمر ديال كانسيلو ما كانش عادل... وأنا فرحان بهاد الفريق",
 "summary_ary": "هانزي فليك قال فمؤتمر صحافي قبل ماتش ريال سوسيداد بلي ماشي شايف بلي الكارت الأحمر ديال جواو كانسيلو قدام سرقسطة كان عادل وبلي القرار ما عجبوش، وأشاد بقدرات اللاعب، وأكد بلي بيدري وتشافي إسبارت متاحين، وبلي فرحان بالفريق وما كيطلبش تعزيزات، ووصف غوردون وأديمي بجوج صفقات زوينين.",
 "body_ary": [
  "هانزي فليك، مدرب برشلونة، قال فمؤتمر صحافي قبل ماتش ريال سوسيداد اللي كيسد 2026 بلي فريقو ما يقدرش يتراخى: «هادشي ممكن يتبدل بسرعة كبيرة، خاصنا نكونو مركزين بزاف. هادي طريقتنا فالتفكير، حنا دايما كنتوقعو الأحسن من هاد الفريق».",
  "والمدرب الألماني أكد بلي بيدري غادي يكون متاح فماتش غدا وممكن ياخد وقت لعب، وكذلك تشافي إسبارت: «كنشوف بلي هادا وقت مزيان باش نرجعوهم للائحة. بانو ليا فحالة مزيانة، وزوين بزاف نراهم كيلعبو بهاد المستوى».",
  "وعلى الطرد ديال جواو كانسيلو قدام ريال سرقسطة فكأس الملك، فليك قال بلي ماشي شايف القرار عادل: «دار حركة، ولكن هكا هي الأمور، الحكام فسروها بهاد الطريقة. ما عجبانيش»، وزاد: «كانسيلو لاعب مزيان بزاف، وهو رائع بالكرة، التمريرة الأخيرة ديالو والعرضيات ديالو ممتازين».",
  "وعلى سوق الانتقالات وحاجة الفريق لمدافع، قال: «بالنسبة ليا الأمر واضح، أنا فرحان بزاف بهاد الفريق. خاصنا نخدمو مع الجميع باش نتحسنو ونرفعو مستوانا. وإلا بغى شي واحد يمشي خاصنا نقيّمو الوضع».",
  "وفليك أشاد بمهاجميه أنتوني غوردون وكاريم أديمي: «لعبو مزيان بزاف فهاد الخمسة شهور الأخيرة، وهما جوج خيارات زوينين فالهجوم. أديمي كيزيد مباشرة أكثر، وغوردون كيعطي سيطرة أكثر. الأمر كيتوقف على الحالة، وهما قادرين يخلقو فرص دغيا. أنا فرحان بزاف بجوجهم، كانو جوج صفقات زوينين، وكيعطيو اللي محتاجين».",
  "وعلى لامين يامال قال بلي كيتمنى رجوعو لماتش إسبانيول: «غادي يخدم بجد، وحنا متشوقين نشوفوه فالديربي»، وعلى رسالة خوان لابورتا فعيد الميلاد قال: «الطريق طويل. نقدر نحلمو، وهادشي زوين، ولكن خاصنا نخدمو بجد باش نحققو أهدافنا، ونمشيو خطوة بخطوة ونستاحقوها. خاصنا نعطيو كلشي اللي عندنا»."
 ],
 "title_arq": "فليك: الكارت الأحمر تاع كانسيلو ما كانش عادل... وأنا فرحان بهاد الفريق",
 "summary_arq": "هانزي فليك قال في مؤتمر صحافي قبل ماتش ريال سوسيداد بلي ماشي شايف بلي الكارت الأحمر تاع جواو كانسيلو قدام سرقسطة كان عادل وبلي القرار ما عجبوش، وأشاد بقدرات اللاعب، وأكد بلي بيدري وتشافي إسبارت متاحين، وبلي فرحان بالفريق وما يطلبش تعزيزات، ووصف غوردون وأديمي بزوج صفقات زوينين.",
 "body_arq": [
  "هانزي فليك، مدرب برشلونة، قال في مؤتمر صحافي قبل ماتش ريال سوسيداد اللي يسد 2026 بلي فريقو ما يقدرش يتراخى: «هادشي ممكن يتبدل بسرعة كبيرة، خاصنا نكونو مركزين بزاف. هادي طريقتنا في التفكير، حنا دايما نتوقعو الأحسن من هاد الفريق».",
  "والمدرب الألماني أكد بلي بيدري غادي يكون متاح في ماتش غدا وممكن ياخد وقت لعب، وكذلك تشافي إسبارت: «كنشوف بلي هادا وقت مزيان باش نرجعوهم للائحة. بانو ليا في حالة مزيانة، وزوين بزاف نراهم يلعبو بهاد المستوى».",
  "وعلى الطرد تاع جواو كانسيلو قدام ريال سرقسطة في كأس الملك، فليك قال بلي ماشي شايف القرار عادل: «دار حركة، ولكن هكا هي الأمور، الحكام فسروها بهاد الطريقة. ما عجبانيش»، وزاد: «كانسيلو لاعب مزيان بزاف، وهو رائع بالكرة، التمريرة الأخيرة تاعو والعرضيات تاعو ممتازين».",
  "وعلى سوق الانتقالات وحاجة الفريق لمدافع، قال: «بالنسبة ليا الأمر واضح، أنا فرحان بزاف بهاد الفريق. خاصنا نخدمو مع الجميع باش نتحسنو ونرفعو مستوانا. وإذا بغى شي واحد يمشي خاصنا نقيّمو الوضع».",
  "وفليك أشاد بمهاجميه أنتوني غوردون وكاريم أديمي: «لعبو مزيان بزاف في هاد الخمسة شهور الأخيرة، وهما زوج خيارات زوينين في الهجوم. أديمي يزيد مباشرة أكثر، وغوردون يعطي سيطرة أكثر. الأمر يتوقف على الحالة، وهما قادرين يخلقو فرص دغيا. أنا فرحان بزاف بزوجهم، كانو زوج صفقات زوينين، ويعطيو اللي محتاجين».",
  "وعلى لامين يامال قال بلي يتمنى رجوعو لماتش إسبانيول: «غادي يخدم بجد، وحنا متشوقين نشوفوه في الديربي»، وعلى رسالة خوان لابورتا في عيد الميلاد قال: «الطريق طويل. نقدر نحلمو، وهادشي زوين، ولكن خاصنا نخدمو بجد باش نحققو أهدافنا، ونمشيو خطوة بخطوة ونستاحقوها. خاصنا نعطيو كلشي اللي عندنا»."
 ],
}

d['news'].insert(0, art)
d['photos']['cn408'] = {
 "src": "photos/cn408.jpg",
 "alt": "الواجهة الخارجية لملعب كامب نو، صورة توضيحية",
 "pos": "50% 50%",
 "who": "الواجهة الخارجية لملعب كامب نو (صورة توضيحية)",
 "who_en": "The exterior of the Camp Nou (illustrative photo)",
 "who_fr": "L’extérieur du Camp Nou (photo d’illustration)",
 "author": "CAPTAIN RAJU",
 "author_en": "CAPTAIN RAJU",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_in_2021.04.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
