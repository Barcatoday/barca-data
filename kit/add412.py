import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "412",
 "category": "انتقالات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T13:20:39Z",
 "photo": "cn412",
 "source": "موندو ديبورتيفو",
 "evidence": "official",
 "title": "فليك عن سوق يناير: «إذا لم يتغير شيء سأكون سعيدًا»... ويرحب ببقاء بالدي",
 "summary": "ذكرت «موندو ديبورتيفو» أن هانزي فليك قال إنه سيكون سعيدًا إذا لم يصل أي تعزيز في سوق يناير الذي يفتح في 2 يناير، وإن الفريق يضم لاعبين أصحاب جودة، وإنه سيكون راضيًا أيضًا إذا قرر بالدي، الذي لديه عروض للرحيل، البقاء في «سبوتيفاي كامب نو».",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن هانزي فليك تحدث عن سوق الانتقالات الذي يفتح في 2 يناير، وأنه سُئل بعد المستوى الدفاعي الجيد في الأسابيع الأخيرة عما إذا كان سيعتبر نفسه راضيًا إذا لم يصل أي تعزيز في يناير، فأجاب: «أنا سعيد بالفريق، وبالنسبة لي الأمور واضحة. هناك لاعبون أصحاب جودة. إذا لم يتغير شيء سأكون سعيدًا».",
  "وأضافت الصحيفة أنه من دون أن يُسأل عن الاسم صراحة، أوضح فليك أنه سيكون راضيًا إذا قرر بالدي، الذي لديه عروض للرحيل، البقاء في «سبوتيفاي كامب نو»: «نحن هنا لمساعدة اللاعبين والعمل على نقاط الضعف. أنا سعيد جدًا بكل أفراد الفريق، وبالنسبة لي هذا رائع. إذا لم يرحل أحد فالوضع جيد».",
  "وأشارت إلى أن تصريحات المدرب الألماني تأتي في وقت يرتبط فيه بالدي باحتمال الرحيل في يناير، بينما يبحث النادي عن حلول للتخلص من بعض اللاعبين غير المرغوب فيهم."
 ],
 "title_en": "Flick on the January market: if nothing changes I'll be happy, and he welcomes Balde staying",
 "summary_en": "Mundo Deportivo reported that Hansi Flick said he would be happy if no reinforcement arrived in the January window that opens on 2 January, that the squad has quality players, and that he would also be satisfied if Balde, who has offers to leave, decided to stay at Spotify Camp Nou.",
 "body_en": [
  "Mundo Deportivo reported that Hansi Flick addressed the transfer window that opens on 2 January, and when asked after the strong defensive run of recent weeks whether he would consider himself satisfied if no reinforcement arrived in January, he replied: 'I am happy with the team, for me things are clear. There are quality players. If nothing changes, I will be happy.'",
  "The newspaper added that without being asked about the name directly, Flick made clear he would be satisfied if Balde, who has offers to leave, decided to stay at Spotify Camp Nou: 'We are here to help the players and work on the weak points. I am very happy with every member of the squad, for me it is fantastic. If nobody leaves, the situation is good.'",
  "It noted that the German coach's comments come at a time when Balde is linked with a possible January exit, while the club are looking for ways to offload some unwanted players."
 ],
 "title_fr": "Flick sur le marché de janvier : si rien ne change, je serai heureux, et il accueille bien un maintien de Balde",
 "summary_fr": "Mundo Deportivo rapporte que Hansi Flick a déclaré qu'il serait heureux si aucune recrue n'arrivait lors du mercato de janvier qui ouvre le 2 janvier, que l'effectif compte des joueurs de qualité, et qu'il serait aussi satisfait si Balde, qui a des offres de départ, décidait de rester au Spotify Camp Nou.",
 "body_fr": [
  "Mundo Deportivo rapporte que Hansi Flick s'est exprimé sur le mercato qui ouvre le 2 janvier, et qu'interrogé, après la bonne tenue défensive des dernières semaines, sur le fait de savoir s'il serait satisfait sans recrue en janvier, il a répondu : « Je suis content de l'équipe, pour moi les choses sont claires. Il y a des joueurs de qualité. Si rien ne change, je serai content. »",
  "Le journal ajoute que, sans être interrogé directement sur son nom, Flick a clairement indiqué qu'il serait satisfait si Balde, qui a des offres de départ, décidait de rester au Spotify Camp Nou : « Nous sommes là pour aider les joueurs et travailler les points faibles. Je suis très content de tous les membres de l'équipe, pour moi c'est fantastique. Si personne ne part, la situation est bonne. »",
  "Il note que ces propos de l'entraîneur allemand interviennent alors que Balde est associé à un possible départ en janvier, le club cherchant par ailleurs des solutions pour se séparer de joueurs indésirables."
 ],
 "title_arz": "فليك عن سوق يناير: «لو ما اتغيرش حاجة هكون مبسوط»... ويرحب ببقاء بالدي",
 "summary_arz": "«موندو ديبورتيفو» قالت إن هانزي فليك قال إنه هيكون مبسوط لو ما وصلش أي تعزيز في سوق يناير اللي بيفتح 2 يناير، وإن الفريق عنده لاعيبة أصحاب جودة، وإنه هيكون راضي كمان لو بالدي، اللي عنده عروض يمشي، قرر يفضل في «سبوتيفاي كامب نو».",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن هانزي فليك اتكلم عن سوق الانتقالات اللي بيفتح 2 يناير، وإنه اتسأل بعد المستوى الدفاعي الكويس في الأسابيع الأخيرة إذا كان هيعتبر نفسه راضي لو ما وصلش أي تعزيز في يناير، فرد: «أنا مبسوط بالفريق، وبالنسبة لي الأمور واضحة. فيه لاعيبة أصحاب جودة. لو ما اتغيرش حاجة هكون مبسوط».",
  "والصحيفة زادت إنه من غير ما يتسأل عن الاسم صريح، فليك وضّح إنه هيكون راضي لو بالدي، اللي عنده عروض يمشي، قرر يفضل في «سبوتيفاي كامب نو»: «إحنا هنا علشان نساعد اللاعيبة ونشتغل على نقاط الضعف. أنا مبسوط جدًا بكل فرد في الفريق، وبالنسبة لي ده رائع. لو ما مشيش حد فالوضع كويس».",
  "وأشارت إن تصريحات المدرب الألماني جاية في وقت بالدي مرتبط باحتمال الرحيل في يناير، بينما النادي بيدور على حلول يتخلص بيها من بعض اللاعيبة اللي مش مرغوب فيهم."
 ],
 "title_ary": "فليك على سوق يناير: «إلا ما تبدل حتى شي غادي نكون فرحان»... وكيرحب ببقاء بالدي",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي هانزي فليك قال بلي غادي يكون فرحان إلا ما وصلش حتى تعزيز فسوق يناير اللي كيفتح ف2 يناير، وبلي الفريق عندو لاعبين أصحاب جودة، وبلي غادي يكون راضي حتى إلا بالدي، اللي عندو عروض يمشي، قرر يبقى ف«سبوتيفاي كامب نو».",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي هانزي فليك هدر على سوق الانتقالات اللي كيفتح ف2 يناير، وبلي سولوه من بعد المستوى الدفاعي المزيان فالأسابيع الأخيرة واش غادي يعتبر راسو راضي إلا ما وصلش حتى تعزيز فيناير، فجاوب: «أنا فرحان بالفريق، وبالنسبة ليا الأمور واضحة. كاينين لاعبين أصحاب جودة. إلا ما تبدل حتى شي غادي نكون فرحان».",
  "والجورنال زادت بلي بلا ما يتسول على الاسم نيشان، فليك وضّح بلي غادي يكون راضي إلا بالدي، اللي عندو عروض يمشي، قرر يبقى ف«سبوتيفاي كامب نو»: «حنا هنا باش نعاونو اللاعبين ونخدمو على نقاط الضعف. أنا فرحان بزاف بكل فرد فالفريق، وبالنسبة ليا هادشي رائع. إلا ما مشى حتى واحد فالوضع مزيان».",
  "وأشارت بلي تصريحات المدرب الألماني جايين فوقتاش بالدي مرتبط باحتمال الرحيل فيناير، بينما النادي كيقلب على حلول باش يتخلص من بعض اللاعبين اللي ماشي مرغوب فيهم."
 ],
 "title_arq": "فليك على سوق جانفي: «إذا ما تبدل حتى شي غادي نكون فرحان»... ويرحب ببقاء بالدي",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي هانزي فليك قال بلي غادي يكون فرحان إذا ما وصلش حتى تعزيز في سوق جانفي اللي يفتح في 2 جانفي، وبلي الفريق عندو لاعبين أصحاب جودة، وبلي غادي يكون راضي حتى إذا بالدي، اللي عندو عروض يمشي، قرر يبقى في «سبوتيفاي كامب نو».",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي هانزي فليك هدر على سوق الانتقالات اللي يفتح في 2 جانفي، وبلي سولوه من بعد المستوى الدفاعي المزيان في الأسابيع الأخيرة واش غادي يعتبر راسو راضي إذا ما وصلش حتى تعزيز في جانفي، فجاوب: «أنا فرحان بالفريق، وبالنسبة ليا الأمور واضحة. كاينين لاعبين أصحاب جودة. إذا ما تبدل حتى شي غادي نكون فرحان».",
  "والجورنال زادت بلي بلا ما يتسول على الاسم نيشان، فليك وضّح بلي غادي يكون راضي إذا بالدي، اللي عندو عروض يمشي، قرر يبقى في «سبوتيفاي كامب نو»: «حنا هنا باش نعاونو اللاعبين ونخدمو على نقاط الضعف. أنا فرحان بزاف بكل فرد في الفريق، وبالنسبة ليا هادشي رائع. إذا ما مشى حتى واحد فالوضع مزيان».",
  "وأشارت بلي تصريحات المدرب الألماني جايين في وقتاش بالدي مرتبط باحتمال الرحيل في جانفي، بينما النادي يقلب على حلول باش يتخلص من بعض اللاعبين اللي ماشي مرغوب فيهم."
 ],
}

d['news'].insert(0, art)
d['photos']['cn412'] = {
 "src": "photos/cn412.jpg",
 "alt": "الواجهة الخارجية لملعب كامب نو، صورة توضيحية",
 "pos": "50% 50%",
 "who": "الواجهة الخارجية لملعب كامب نو (صورة توضيحية)",
 "who_en": "The exterior of the Camp Nou (illustrative photo)",
 "who_fr": "L’extérieur du Camp Nou (photo d’illustration)",
 "author": "CAPTAIN RAJU",
 "author_en": "CAPTAIN RAJU",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_in_2021.05.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
