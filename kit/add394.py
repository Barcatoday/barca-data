import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "394",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T06:00:00Z",
 "photo": "cn394",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة – سوسيداد: فوز واحد للضيف في 30 عامًا و105 مواجهات في كامب نو",
 "summary": "ذكرت «موندو ديبورتيفو» أن ريال سوسيداد لم يفز على برشلونة خارج أرضه إلا مرة واحدة في آخر 30 عامًا، وأن سجل المواجهات في كامب نو يضم 105 مباريات بـ89 فوزًا لبرشلونة و12 تعادلًا وأربع هزائم، وأن الفوز غدًا سيجعل الفارق مع ريال مدريد ثماني نقاط على الأقل مع بداية 2027.",
 "body": [
  "يُنهي برشلونة عام 2026 بمواجهة ريال سوسيداد في «سبوتيفاي كامب نو»، وفي حال فوزه سيبدأ 2027 بفارق ثماني نقاط على الأقل عن ريال مدريد، سواء فاز الأخير على ديبورتيفو يوم الأحد أو لم يفز، بحسب ما ذكرته «موندو ديبورتيفو».",
  "وأوضحت الصحيفة أن برشلونة سيواجه خصمًا يحسن اللعب أمامه، إذ لم يفز ريال سوسيداد خارج أرضه إلا في مباراة واحدة خلال آخر 30 عامًا، وكانت في موسم 2022-2023 حين كان برشلونة قد حسم اللقب قبل جولة وتوّج في ملعب «آر سي دي إي»، ولم يكن يلعب على شيء.",
  "وأضافت أن سجل برشلونة في كامب نو أمام سوسيداد إيجابي جدًا: 105 مباريات بـ89 فوزًا و12 تعادلًا وأربع هزائم، وأنه في الثلاثين عامًا الأخيرة فاز برشلونة بكل المواجهات باستثناء تلك المباراة، قبلها كان تعادل 1-1 لبرشلونة يوهان كرويف أمام سوسيداد إيريارتي في موسم 1994-1995.",
  "وأشارت الصحيفة إلى أن السجل لا يعني الأمان، فالموسم الماضي احتاج برشلونة إلى العودة من هدف مبكر لأودريوسولا ليفوز بفارق هدف واحد، سجله كوندي وليفاندوفسكي.",
  "وذكّرت بأن آخر مواجهة بين الفريقين انتهت بفوز ريال سوسيداد 2-1 في «ريالي أرينا»."
 ],
 "title_en": "Barcelona-Real Sociedad: one away win in 30 years, and 105 meetings at Camp Nou",
 "summary_en": "Mundo Deportivo reported that Real Sociedad have won away to Barcelona only once in the last 30 years, that the record at Camp Nou shows 105 matches with 89 Barcelona wins, 12 draws and four defeats, and that a win on Saturday would leave Barcelona at least eight points clear of Real Madrid going into 2027.",
 "body_en": [
  "Barcelona close 2026 against Real Sociedad at Spotify Camp Nou, and a win would leave them at least eight points clear of Real Madrid at the start of 2027, whether or not Madrid beat Deportivo on Sunday, according to Mundo Deportivo.",
  "The newspaper said Barcelona face an opponent they have historically handled well: Real Sociedad have won away to them only once in the last 30 years, in 2022-23, when Barcelona had already sealed the title a round earlier at the RCDE Stadium and had nothing to play for.",
  "It added that Barcelona's record at Camp Nou against Sociedad is strongly positive: 105 matches with 89 wins, 12 draws and four defeats, and that over the last 30 years Barcelona won every meeting except that one, before which came a 1-1 between Johan Cruyff's Barcelona and Iriarte's Sociedad in 1994-95.",
  "The newspaper noted the record is no guarantee: last season Barcelona had to come from behind after an early Odriozola goal to win by a single goal, scored by Koundé and Lewandowski.",
  "It recalled that the most recent meeting between the two ended in a 2-1 Real Sociedad win at the Reale Arena."
 ],
 "title_fr": "Barcelone-Real Sociedad : une seule victoire à l'extérieur en 30 ans, et 105 matches au Camp Nou",
 "summary_fr": "Mundo Deportivo indique que la Real Sociedad n'a gagné qu'une fois à l'extérieur contre le Barça en 30 ans, que le bilan au Camp Nou est de 105 matches avec 89 victoires barcelonaises, 12 nuls et quatre défaites, et qu'une victoire samedi laisserait le Barça au moins huit points devant le Real Madrid au début de 2027.",
 "body_fr": [
  "Le Barça clôt 2026 face à la Real Sociedad au Spotify Camp Nou, et une victoire le laisserait au moins huit points devant le Real Madrid au début de 2027, que le Real batte ou non le Deportivo dimanche, selon Mundo Deportivo.",
  "Le journal précise que le Barça affronte un adversaire qui lui réussit : la Real Sociedad ne s'est imposée qu'une seule fois à l'extérieur chez lui lors des 30 dernières années, en 2022-2023, quand le Barça avait déjà assuré le titre une journée plus tôt au stade du RCDE et n'avait plus rien à jouer.",
  "Il ajoute que le bilan du Barça au Camp Nou face à la Real est très positif : 105 matches, 89 victoires, 12 nuls et quatre défaites, et qu'au cours des 30 dernières années le Barça a gagné toutes les rencontres sauf celle-là, avant laquelle il y avait eu un 1-1 entre le Barça de Johan Cruyff et la Real d'Iriarte en 1994-1995.",
  "Le journal souligne que ce bilan ne garantit rien : la saison passée, le Barça a dû revenir après un but précoce d'Odriozola pour s'imposer d'un but, signé Koundé et Lewandowski.",
  "Il rappelle que la dernière confrontation entre les deux équipes s'est soldée par une victoire 2-1 de la Real Sociedad au Reale Arena."
 ],
 "title_arz": "برشلونة – سوسيداد: فوز واحد للضيف في 30 سنة و105 ماتشات في كامب نو",
 "summary_arz": "«موندو ديبورتيفو» قالت إن ريال سوسيداد ما كسبش برشلونة برّه غير مرة واحدة في آخر 30 سنة، وإن سجل المواجهات في كامب نو فيه 105 ماتش بـ89 فوز لبرشلونة و12 تعادل وأربع هزايم، وإن الفوز بكرة هيخلي الفارق مع ريال مدريد تمانية نقاط على الأقل مع بداية 2027.",
 "body_arz": [
  "برشلونة بيقفل 2026 بماتش ريال سوسيداد في «سبوتيفاي كامب نو»، ولو كسب هيبدأ 2027 بفارق تمانية نقاط على الأقل عن ريال مدريد، كسب الأخير ديبورتيفو يوم الأحد أو ما كسبش، حسب ما قالت «موندو ديبورتيفو».",
  "والصحيفة قالت إن برشلونة هيلاقي خصم بيلعب معاه كويس، لأن ريال سوسيداد ما كسبش برّه غير في ماتش واحد في آخر 30 سنة، وكان في موسم 2022-2023 لما برشلونة كان حسم اللقب قبل جولة واتوّج في ملعب «آر سي دي إي»، وما كانش بيلعب على حاجة.",
  "وزادت إن سجل برشلونة في كامب نو قدام سوسيداد إيجابي جدًا: 105 ماتش بـ89 فوز و12 تعادل وأربع هزايم، وإنه في التلاتين سنة اللي فاتوا برشلونة كسب كل المواجهات ما عدا الماتش ده، وقبلها كان تعادل 1-1 لبرشلونة يوهان كرويف قدام سوسيداد إيريارتي في موسم 1994-1995.",
  "وأشارت الصحيفة إن السجل مش معناه الأمان، فالموسم اللي فات برشلونة احتاج يرجع من هدف بدري لأودريوسولا علشان يكسب بفارق هدف واحد، سجله كوندي وليفاندوفسكي.",
  "وفكّرت إن آخر مواجهة بين الفريقين خلصت بفوز ريال سوسيداد 2-1 في «ريالي أرينا»."
 ],
 "title_ary": "برشلونة – سوسيداد: فوز واحد للضيف في 30 عام و105 ماتشات فكامب نو",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي ريال سوسيداد ما ربحش برشلونة برّا غير مرة واحدة فآخر 30 عام، وبلي سجل المواجهات فكامب نو فيه 105 ماتش بـ89 فوز لبرشلونة و12 تعادل وربعة هزايم، وبلي الفوز غدا غادي يخلي الفارق مع ريال مدريد تمانية نقط على الأقل مع بداية 2027.",
 "body_ary": [
  "برشلونة كيسد 2026 بماتش ريال سوسيداد ف«سبوتيفاي كامب نو»، وإلا ربح غادي يبدا 2027 بفارق تمانية نقط على الأقل على ريال مدريد، ربح الأخير ديبورتيفو نهار الأحد ولا ما ربحش، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال قالت بلي برشلونة غادي يلاقي خصم كيلعب معاه مزيان، حيت ريال سوسيداد ما ربحش برّا غير فماتش واحد فآخر 30 عام، وكان فموسم 2022-2023 منين برشلونة كان حسم اللقب قبل دورة وتوّج فملعب «آر سي دي إي»، وما كانش كيلعب على شي حاجة.",
  "وزادت بلي سجل برشلونة فكامب نو قدام سوسيداد إيجابي بزاف: 105 ماتش بـ89 فوز و12 تعادل وربعة هزايم، وبلي فالتلاتين عام اللي فاتو برشلونة ربح كل المواجهات ماعدا هاد الماتش، وقبلها كان تعادل 1-1 لبرشلونة يوهان كرويف قدام سوسيداد إيريارتي فموسم 1994-1995.",
  "وأشارت الجورنال بلي السجل ماشي معناه الأمان، حيت الموسم اللي فات برشلونة احتاج يرجع من هدف بدري لأودريوسولا باش يربح بفارق هدف واحد، سجلو كوندي وليفاندوفسكي.",
  "وذكّرات بلي آخر مواجهة بين الفريقين سالات بفوز ريال سوسيداد 2-1 ف«ريالي أرينا»."
 ],
 "title_arq": "برشلونة – سوسيداد: فوز واحد للضيف في 30 عام و105 ماتشات في كامب نو",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي ريال سوسيداد ما ربحش برشلونة برّا غير مرة واحدة في آخر 30 عام، وبلي سجل المواجهات في كامب نو فيه 105 ماتش بـ89 فوز لبرشلونة و12 تعادل وربعة هزايم، وبلي الفوز غدا غادي يخلي الفارق مع ريال مدريد تمانية نقط على الأقل مع بداية 2027.",
 "body_arq": [
  "برشلونة يسد 2026 بماتش ريال سوسيداد في «سبوتيفاي كامب نو»، وإذا ربح غادي يبدا 2027 بفارق تمانية نقط على الأقل على ريال مدريد، ربح الأخير ديبورتيفو نهار الأحد ولا ما ربحش، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال قالت بلي برشلونة غادي يلاقي خصم يلعب معاه مليح، حيت ريال سوسيداد ما ربحش برّا غير في ماتش واحد في آخر 30 عام، وكان في موسم 2022-2023 منين برشلونة كان حسم اللقب قبل دورة وتوّج في ملعب «آر سي دي إي»، وما كانش يلعب على شي حاجة.",
  "وزادت بلي سجل برشلونة في كامب نو قدام سوسيداد إيجابي بزاف: 105 ماتش بـ89 فوز و12 تعادل وربعة هزايم، وبلي في التلاتين عام اللي فاتو برشلونة ربح كل المواجهات ماعدا هاد الماتش، وقبلها كان تعادل 1-1 لبرشلونة يوهان كرويف قدام سوسيداد إيريارتي في موسم 1994-1995.",
  "وأشارت الجورنال بلي السجل ماشي معناه الأمان، حيت الموسم اللي فات برشلونة احتاج يرجع من هدف بدري لأودريوسولا باش يربح بفارق هدف واحد، سجلو كوندي وليفاندوفسكي.",
  "وذكّرات بلي آخر مواجهة بين الفريقين سالات بفوز ريال سوسيداد 2-1 في «ريالي أرينا»."
 ],
}

d['news'].insert(0, art)
d['photos']['cn394'] = {
 "src": "photos/cn394.jpg",
 "alt": "جمهور كامب نو في مباراة بالدوري الإسباني، صورة توضيحية",
 "pos": "50% 50%",
 "who": "جمهور كامب نو في مباراة بالدوري الإسباني (صورة توضيحية)",
 "who_en": "The Camp Nou crowd at a LaLiga match (illustrative photo)",
 "who_fr": "Le public du Camp Nou lors d’un match de Liga (photo d’illustration)",
 "author": "Ank Kumar",
 "author_en": "Ank Kumar",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou,_La_Liga_match_(Ank_Kumar)_10.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
