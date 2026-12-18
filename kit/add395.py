import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "395",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T07:00:00Z",
 "photo": "cn395",
 "source": "بارسا يونيفرسال (عبر ياهو سبورتس)",
 "title": "برشلونة: لابورتا يردّ على مورينيو بـ«القطط المختبئة»... وتميمة النادي عضو رسمي",
 "summary": "ذكر موقع «بارسا يونيفرسال» أن رئيس برشلونة خوان لابورتا ردّ على تكرار جوزيه مورينيو تعبير «القطط المختبئة» بمزحة عن تميمة النادي «كات»، فقال إن من يبحث عن قطة فها هي واحدة، وإن النادي جعلها عضوًا رسميًا فيه، في إشارة إلى بطاقة العضوية التي منحها لها في عيد ميلادها الثاني خارج كامب نو.",
 "body": [
  "ردّ رئيس برشلونة خوان لابورتا على تكرار مدرب ريال مدريد جوزيه مورينيو تعبير «القطط المختبئة» في حديثه عن التحكيم، بمزحة عن تميمة النادي «كات»، بحسب ما ذكره موقع «بارسا يونيفرسال» نقلًا عن «إف سي بي وورلد».",
  "وقال لابورتا في المزحة: «لمن يبحثون عن القطط، هذه واحدة. لقد جعلناها عضوًا في برشلونة».",
  "وأوضح التقرير أن مورينيو يستخدم تعبيرًا برتغاليًا عن «القطط المختبئة» عند حديثه عن قرارات التحكيم وعن الظلم الذي يرى أن ريال مدريد يتعرض له، وقد شرح سابقًا أن التعبير يشير إلى قطة تحاول الاختباء فيبقى ذيلها ظاهرًا، أي إن أمورًا في الدوري صارت أوضح من أن تُخفى.",
  "وأضاف أن المزحة كانت مناسبة أكثر لأن لابورتا سلّم التميمة «كات» بنفسه بطاقة عضوية رسمية في النادي خلال احتفالها بعيد ميلادها الثاني خارج «سبوتيفاي كامب نو» الشهر الماضي.",
  "وذكّر التقرير بأن ديكو ردّ قبل أسابيع على إيحاءات ريال مدريد بالقول إن الأخير يتبع نصًا معدًا مسبقًا في مؤتمراته الصحافية، وأن أقوى ردّ لبرشلونة في هذا الجدل يأتي في الملعب."
 ],
 "title_en": "Barcelona: Laporta answers Mourinho's 'hidden cats' with the club mascot - and CAT is an official member",
 "summary_en": "Barca Universal reported that Barcelona president Joan Laporta answered Jose Mourinho's repeated 'hidden cats' line with a joke about the club mascot CAT, saying that anyone looking for a cat has one here and that the club has made it an official member, a nod to the membership card he gave the mascot at its second birthday outside Camp Nou.",
 "body_en": [
  "Barcelona president Joan Laporta answered Real Madrid coach Jose Mourinho's repeated use of the 'hidden cats' expression about refereeing with a joke about the club mascot CAT, according to Barca Universal, citing FCB World.",
  "Laporta's joke ran: 'To those who are looking for cats, here's one. We've even made it a member of FC Barcelona.'",
  "The report explained that Mourinho uses a Portuguese expression about 'hidden cats' when discussing refereeing decisions and the injustice he believes Real Madrid suffer, and has previously explained that it refers to a cat trying to hide while its tail stays visible, meaning some things in La Liga have become too obvious to conceal.",
  "It added that the joke fitted all the more because Laporta personally presented CAT with an official club membership card during the mascot's second birthday celebrations outside Spotify Camp Nou last month.",
  "The report recalled that Deco dismissed Real Madrid's insinuations a few weeks ago by suggesting they follow a predetermined script in their press conferences, and that Barcelona's strongest answer in the argument comes on the pitch."
 ],
 "title_fr": "Barcelone : Laporta répond aux « chats cachés » de Mourinho avec la mascotte du club, membre officiel",
 "summary_fr": "Barca Universal rapporte que le président du Barça, Joan Laporta, a répondu à la formule répétée de Jose Mourinho sur les « chats cachés » par une blague sur CAT, la mascotte du club, affirmant que ceux qui cherchent un chat en ont un ici et que le club en a fait un membre officiel, en référence à la carte de membre remise à la mascotte lors de son deuxième anniversaire devant le Camp Nou.",
 "body_fr": [
  "Le président du Barça, Joan Laporta, a répondu à l'usage répété par l'entraîneur du Real Madrid Jose Mourinho de l'expression des « chats cachés » à propos de l'arbitrage par une blague sur CAT, la mascotte du club, selon Barca Universal, citant FCB World.",
  "La blague de Laporta : « À ceux qui cherchent des chats, en voilà un. Nous en avons même fait un membre du FC Barcelone. »",
  "Le site explique que Mourinho utilise une expression portugaise sur les « chats cachés » lorsqu'il parle des décisions d'arbitrage et de l'injustice dont il estime que le Real Madrid est victime, et qu'il a déjà précisé qu'elle désigne un chat qui tente de se cacher en laissant sa queue visible, autrement dit des choses en Liga devenues trop évidentes pour être dissimulées.",
  "Il ajoute que la blague tombait d'autant mieux que Laporta a lui-même remis à CAT une carte de membre officiel du club lors des célébrations de son deuxième anniversaire devant le Spotify Camp Nou le mois dernier.",
  "Le site rappelle que Deco avait écarté les sous-entendus du Real Madrid il y a quelques semaines en suggérant que le club suit un scénario préétabli en conférence de presse, et que la réponse la plus forte du Barça dans ce débat vient sur le terrain."
 ],
 "title_arz": "برشلونة: لابورتا يرد على مورينيو بـ«القطط المختبية»... والتميمة عضو رسمي في النادي",
 "summary_arz": "موقع «بارسا يونيفرسال» قال إن رئيس برشلونة خوان لابورتا رد على تكرار جوزيه مورينيو تعبير «القطط المختبية» بهزار عن تميمة النادي «كات»، وقال إن اللي بيدور على قطة فدي واحدة، وإن النادي عملها عضو رسمي فيه، في إشارة لكارت العضوية اللي إدهولها في عيد ميلادها التاني برّه كامب نو.",
 "body_arz": [
  "رئيس برشلونة خوان لابورتا رد على تكرار مدرب ريال مدريد جوزيه مورينيو تعبير «القطط المختبية» وهو بيتكلم عن التحكيم، بهزار عن تميمة النادي «كات»، حسب ما قال موقع «بارسا يونيفرسال» نقلًا عن «إف سي بي وورلد».",
  "ولابورتا قال في الهزار: «اللي بيدوروا على قطط، دي واحدة. إحنا عملناها عضو في برشلونة».",
  "والتقرير وضّح إن مورينيو بيستخدم تعبير برتغالي عن «القطط المختبية» لما بيتكلم عن قرارات التحكيم وعن الظلم اللي شايف إن ريال مدريد بيتعرضله، وإنه شرح قبل كده إن التعبير بيشير لقطة بتحاول تختبي فيفضل ديلها ظاهر، يعني حاجات في الدوري بقت أوضح من إنها تتخبى.",
  "وزاد إن الهزار كان مناسب أكتر لأن لابورتا سلّم التميمة «كات» بنفسه كارت عضوية رسمي في النادي في احتفالها بعيد ميلادها التاني برّه «سبوتيفاي كامب نو» الشهر اللي فات.",
  "والتقرير فكّر إن ديكو رد قبل أسابيع على إيحاءات ريال مدريد بأن الأخير بيمشي على نص جاهز في مؤتمراته الصحافية، وإن أقوى رد لبرشلونة في الجدل ده بيجي في الملعب."
 ],
 "title_ary": "برشلونة: لابورتا كيرد على مورينيو بـ«القطط المختبية»... والتميمة عضو رسمي فالنادي",
 "summary_ary": "موقع «بارسا يونيفرسال» قال بلي رئيس برشلونة خوان لابورتا رد على تكرار جوزيه مورينيو تعبير «القطط المختبية» بهزار على تميمة النادي «كات»، وقال بلي اللي كيقلب على قطة ها هي واحدة، وبلي النادي دارها عضو رسمي فيه، فإشارة لكارت العضوية اللي عطاهولها فعيد ميلادها الثاني برّا كامب نو.",
 "body_ary": [
  "رئيس برشلونة خوان لابورتا رد على تكرار مدرب ريال مدريد جوزيه مورينيو تعبير «القطط المختبية» وهو كيهدر على التحكيم، بهزار على تميمة النادي «كات»، حسب ما قال موقع «بارسا يونيفرسال» نقلًا على «إف سي بي وورلد».",
  "ولابورتا قال فالهزار: «اللي كيقلبو على قطط، ها هي واحدة. حنا درناها عضو في برشلونة».",
  "والتقرير وضّح بلي مورينيو كيستعمل تعبير برتغالي على «القطط المختبية» منين كيهدر على قرارات التحكيم وعلى الظلم اللي كيشوف بلي ريال مدريد كيتعرض ليه، وبلي شرح قبل كده بلي التعبير كيشير لقطة كتحاول تختبي فكيبقى ديلها ظاهر، يعني حوايج فالدوري ولات أوضح من ما تتخبى.",
  "وزاد بلي الهزار كان مناسب أكثر حيت لابورتا سلّم التميمة «كات» بنفسو كارت عضوية رسمي فالنادي فاحتفالها بعيد ميلادها الثاني برّا «سبوتيفاي كامب نو» الشهر اللي فات.",
  "والتقرير ذكّر بلي ديكو رد قبل أسابيع على إيحاءات ريال مدريد بلي الأخير كيمشي على نص واجد فمؤتمراتو الصحافية، وبلي أقوى رد لبرشلونة فهاد الجدل كيجي فالملعب."
 ],
 "title_arq": "برشلونة: لابورتا يرد على مورينيو بـ«القطط المختبية»... والتميمة عضو رسمي في النادي",
 "summary_arq": "موقع «بارسا يونيفرسال» قال بلي رئيس برشلونة خوان لابورتا رد على تكرار جوزيه مورينيو تعبير «القطط المختبية» بهزار على تميمة النادي «كات»، وقال بلي اللي يقلب على قطة ها هي واحدة، وبلي النادي دارها عضو رسمي فيه، في إشارة لكارت العضوية اللي عطاهولها في عيد ميلادها الثاني برّا كامب نو.",
 "body_arq": [
  "رئيس برشلونة خوان لابورتا رد على تكرار مدرب ريال مدريد جوزيه مورينيو تعبير «القطط المختبية» وهو يهدر على التحكيم، بهزار على تميمة النادي «كات»، حسب ما قال موقع «بارسا يونيفرسال» نقلًا على «إف سي بي وورلد».",
  "ولابورتا قال في الهزار: «اللي يقلبو على قطط، ها هي واحدة. حنا درناها عضو في برشلونة».",
  "والتقرير وضّح بلي مورينيو يستعمل تعبير برتغالي على «القطط المختبية» منين يهدر على قرارات التحكيم وعلى الظلم اللي يشوف بلي ريال مدريد يتعرض ليه، وبلي شرح قبل كده بلي التعبير يشير لقطة تحاول تختبي فيبقى ديلها ظاهر، يعني حوايج في الدوري ولات أوضح من ما تتخبى.",
  "وزاد بلي الهزار كان مناسب أكثر حيت لابورتا سلّم التميمة «كات» بنفسو كارت عضوية رسمي في النادي في احتفالها بعيد ميلادها الثاني برّا «سبوتيفاي كامب نو» الشهر اللي فات.",
  "والتقرير ذكّر بلي ديكو رد قبل أسابيع على إيحاءات ريال مدريد بلي الأخير يمشي على نص واجد في مؤتمراتو الصحافية، وبلي أقوى رد لبرشلونة في هاد الجدل يجي في الملعب."
 ],
}

d['news'].insert(0, art)
d['photos']['cn395'] = {
 "src": "photos/cn395.jpg",
 "alt": "تميمة برشلونة «كات» في كامب نو، صورة توضيحية",
 "pos": "50% 50%",
 "who": "تميمة برشلونة «كات» في كامب نو (صورة توضيحية)",
 "who_en": "Barcelona's mascot CAT at Camp Nou (illustrative photo)",
 "who_fr": "CAT, la mascotte du Barça, au Camp Nou (photo d’illustration)",
 "author": "Wilnel José Verdú Guerrero",
 "author_en": "Wilnel José Verdú Guerrero",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:CAT,_mascota_del_F.C._Barcelona.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
