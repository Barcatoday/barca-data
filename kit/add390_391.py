import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

a390 = {
 "id": "390",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T04:05:00Z",
 "photo": "cn390",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة النسائي: قرعة دوري الأبطال اليوم... وريال مدريد أو مانشستر سيتي في ربع النهائي",
 "summary": "ذكرت «موندو ديبورتيفو» أن قرعة بقية أدوار دوري أبطال أوروبا للسيدات تُجرى اليوم في نيون، وأن برشلونة سيُلاقي على الأرجح ريال مدريد أو مانشستر سيتي في ربع النهائي مع مباراة العودة في كامب نو، وأن الخطر الأكبر هو الوقوع في نصف نهائي أولمبيك ليون الذي أنهى دور المجموعات أولًا دون أن تهتز شباكه.",
 "body": [
  "تُجرى اليوم في نيون قرعة بقية أدوار دوري أبطال أوروبا للسيدات، بعد خسارة برشلونة الأولى في المسابقة منذ نهائي 2025 أمام أرسنال، والتي جاءت يوم الأربعاء أمام بايرن ميونخ 4-2 بعد 13 انتصارًا وثلاثة تعادلات، بحسب ما ذكرته «موندو ديبورتيفو».",
  "وأوضحت الصحيفة أن القرعة ستقلّص عدد المنافسين المحتملين في ربع النهائي من أربعة إلى اثنين، وستحدد شكل الطريق حتى النهائي في وارسو يوم 29 مايو.",
  "وأضافت أن الخطر الأكبر هو الوقوع في نفس نصف الطريق مع أولمبيك ليون، الذي أنهى دور المجموعات في المركز الأول بـ16 نقطة من 18 دون أن تهتز شباكه، وتشيلسي الذي لم تهتز شباكه أيضًا وأنهى الثالث بثمانية أهداف فقط، وأن تشيلسي لا يمكن أن يواجه برشلونة إلا في النهائي.",
  "وأشارت إلى أن برشلونة أنهى دور المجموعات رابعًا بأقوى هجوم (28 هدفًا) مقابل سبعة أهداف دخلت مرماه، وأنه في حال لم يكن ليون في طريقه فإن بايرن سيكون هو أيضًا صاحب مباراة العودة على أرضه في نصف النهائي أمام فريق بيري روميو.",
  "وبحسب الصحيفة، سيكون ريال مدريد (الخامس) أو مانشستر سيتي (السادس) هو منافس برشلونة في ربع النهائي على الأرجح، مع مباراة العودة في «سبوتيفاي كامب نو» يوم الأربعاء 31 مارس أو الخميس 1 أبريل، بعد أن يكون مدريد أو سيتي قد تجاوزا بنفيكا (11) أو روما (12) في ملحق فبراير، وروما خسرت 1-6 أمام مدريد قبل يومين.",
  "وذكرت أن ريال مدريد أحد خمسة فرق لم تُهزم في دور المجموعات مع ليون وبايرن وتشيلسي ومانشستر سيتي، وأن تشيلسي وسيتي يتصدران الدوري الإنجليزي بفارق أربع نقاط بينهما، وهو نفس الفارق بين برشلونة المتصدر ومدريد في الدوري الإسباني للسيدات.",
  "وكان الفريقان قد التقيا في ربع نهائي النسخة الماضية بفوز برشلونة 6-2 و6-0، وفازت برشلونة 7-0 في كامب نو هذا الموسم، بحسب الصحيفة."
 ],
 "title_en": "Barcelona women: Champions League draw today, with Real Madrid or Manchester City in the quarters",
 "summary_en": "Mundo Deportivo reported that the draw for the rest of the Women's Champions League is held today in Nyon, that Barcelona will most likely face Real Madrid or Manchester City in the quarter-finals with the second leg at Camp Nou, and that the biggest danger is landing in the same half as Lyon, who topped the league phase without conceding.",
 "body_en": [
  "The draw for the rest of the Women's Champions League is held today in Nyon, after Barcelona's first defeat in the competition since the 2025 final against Arsenal, a 4-2 loss to Bayern Munich on Wednesday that followed 13 wins and three draws, according to Mundo Deportivo.",
  "The newspaper said the draw will cut the possible quarter-final opponents from four to two and will define the path through to the final in Warsaw on 29 May.",
  "It added that the biggest danger is landing in the same half as Lyon, who topped the league phase with 16 points from 18 without conceding, along with Chelsea, who also kept clean sheets throughout and finished third with only eight goals scored, and that Chelsea could only meet Barcelona in the final.",
  "Barcelona finished the league phase fourth with the best attack (28 goals) but seven conceded, and if Lyon are not in their path Bayern would also hold home advantage in the second leg of a semi-final against Pere Romeu's side, the newspaper said.",
  "According to the newspaper, Real Madrid (fifth) or Manchester City (sixth) are most likely to be Barcelona's quarter-final opponents, with the second leg at Spotify Camp Nou on Wednesday 31 March or Thursday 1 April, after Madrid or City come through a February play-off against Benfica (11th) or Roma (12th), who lost 1-6 to Madrid two days ago.",
  "It noted that Real Madrid are one of five unbeaten teams in the league phase along with Lyon, Bayern, Chelsea and Manchester City, and that Chelsea and City lead the English league four points apart, the same gap between leaders Barcelona and Madrid in Spain's women's league.",
  "The two sides met in last season's quarter-finals, with Barcelona winning 2-6 and 6-0, and Barcelona won 7-0 at Camp Nou earlier this season, according to the newspaper."
 ],
 "title_fr": "Barça féminin : tirage de la Ligue des champions aujourd'hui, avec le Real ou Manchester City en quarts",
 "summary_fr": "Mundo Deportivo indique que le tirage de la suite de la Ligue des champions féminine a lieu aujourd'hui à Nyon, que le Barça affrontera très probablement le Real Madrid ou Manchester City en quarts avec le retour au Camp Nou, et que le principal danger est d'être dans la même moitié de tableau que Lyon, premier de la phase de ligue sans encaisser un but.",
 "body_fr": [
  "Le tirage de la suite de la Ligue des champions féminine a lieu aujourd'hui à Nyon, après la première défaite du Barça dans la compétition depuis la finale 2025 contre Arsenal, concédée mercredi face au Bayern Munich (4-2) après 13 victoires et trois matches nuls, selon Mundo Deportivo.",
  "Le journal précise que le tirage réduira de quatre à deux le nombre d'adversaires possibles en quarts et définira le tableau jusqu'à la finale de Varsovie du 29 mai.",
  "Il ajoute que le principal danger est de tomber dans la même moitié que Lyon, premier de la phase de ligue avec 16 points sur 18 sans encaisser de but, et que Chelsea, également invaincu défensivement, a terminé troisième avec seulement huit buts marqués ; Chelsea ne pourrait croiser le Barça qu'en finale.",
  "Le Barça a terminé quatrième avec la meilleure attaque (28 buts) mais sept buts encaissés, et si Lyon n'est pas sur sa route, le Bayern aurait lui aussi le retour à domicile en demi-finale face à l'équipe de Pere Romeu, selon le journal.",
  "Selon le journal, le Real Madrid (5e) ou Manchester City (6e) devraient être les adversaires du Barça en quarts, avec le retour au Spotify Camp Nou le mercredi 31 mars ou le jeudi 1er avril, après un barrage de février contre Benfica (11e) ou Rome (12e), battue 1-6 par le Real deux jours plus tôt.",
  "Il note que le Real Madrid est l'une des cinq équipes invaincues de la phase de ligue avec Lyon, le Bayern, Chelsea et Manchester City, et que Chelsea et City occupent les deux premières places de la ligue anglaise à quatre points d'écart, comme le Barça et le Real en Liga F.",
  "Les deux équipes se sont retrouvées en quarts la saison passée, avec des victoires du Barça 2-6 et 6-0, et le Barça a gagné 7-0 au Camp Nou cette saison, selon le journal."
 ],
 "title_arz": "برشلونة النسائي: قرعة دوري الأبطال النهاردة... وريال مدريد أو مانشستر سيتي في الربع",
 "summary_arz": "«موندو ديبورتيفو» قالت إن قرعة باقي أدوار دوري أبطال أوروبا للسيدات هتتعمل النهاردة في نيون، وإن برشلونة هيلاقي على الأغلب ريال مدريد أو مانشستر سيتي في ربع النهائي وماتش الرجوع في كامب نو، وإن أخطر حاجة إنه يقع في نفس نص الطريق مع ليون اللي خلّص دور المجموعات أول من غير ما يدخل فيه ولا هدف.",
 "body_arz": [
  "قرعة باقي أدوار دوري أبطال أوروبا للسيدات هتتعمل النهاردة في نيون، بعد أول خسارة لبرشلونة في المسابقة من نهائي 2025 قدام أرسنال، واللي جت يوم الأربعاء قدام بايرن ميونخ 4-2 بعد 13 انتصار وتلات تعادلات، حسب ما قالت «موندو ديبورتيفو».",
  "والصحيفة قالت إن القرعة هتقلل المنافسين المحتملين في الربع من أربعة لاتنين، وهتحدد شكل الطريق لحد النهائي في وارسو يوم 29 مايو.",
  "وزادت إن أخطر حاجة إنه يقع في نفس نص الطريق مع أولمبيك ليون، اللي خلّص دور المجموعات أول بـ16 نقطة من 18 من غير ما يدخل فيه ولا هدف، وتشيلسي اللي مرماه ما دخلوش أهداف برضه وخلّص التالت بتمانية أهداف بس، وإن تشيلسي مش هيلاقي برشلونة غير في النهائي.",
  "وأشارت إن برشلونة خلّص دور المجموعات رابع بأقوى هجوم (28 هدف) مقابل سبعة أهداف دخلت مرماه، وإنه لو ليون مش في طريقه فبايرن برضه هيكون صاحب ماتش الرجوع على أرضه في نص النهائي قدام فريق بيري روميو.",
  "وحسب الصحيفة، ريال مدريد (الخامس) أو مانشستر سيتي (السادس) هيكون منافس برشلونة في الربع على الأغلب، وماتش الرجوع في «سبوتيفاي كامب نو» يوم الأربعاء 31 مارس أو الخميس 1 أبريل، بعد ما مدريد أو سيتي يعدّوا بنفيكا (11) أو روما (12) في ملحق فبراير، وروما خسرت 1-6 من مدريد قبل يومين.",
  "وذكرت إن ريال مدريد واحد من خمسة فرق ما اتهزمتش في دور المجموعات مع ليون وبايرن وتشيلسي ومانشستر سيتي، وإن تشيلسي وسيتي في أول وتاني الدوري الإنجليزي بفارق أربع نقاط بينهم، وهو نفس الفارق بين برشلونة المتصدر ومدريد في الدوري الإسباني للسيدات.",
  "والفريقين كانوا اتقابلوا في ربع نهائي النسخة اللي فاتت بفوز برشلونة 6-2 و6-0، وبرشلونة كسبت 7-0 في كامب نو الموسم ده، حسب الصحيفة."
 ],
 "title_ary": "برشلونة النسوي: قرعة دوري الأبطال اليوم... وريال مدريد ولا مانشستر سيتي فالربع",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي قرعة باقي أدوار دوري أبطال أوروبا للنساء غادي تتدار اليوم فنيون، وبلي برشلونة غادي يلاقي على الأغلب ريال مدريد ولا مانشستر سيتي فالربع وماتش الرجوع فكامب نو، وبلي أخطر حاجة هي يوقع فنفس نص الطريق مع ليون اللي سالا دور المجموعات أول بلا ما يدخل فيه حتى هدف.",
 "body_ary": [
  "قرعة باقي أدوار دوري أبطال أوروبا للنساء غادي تتدار اليوم فنيون، من بعد أول خسارة لبرشلونة فالمسابقة من نهائي 2025 قدام أرسنال، اللي جات نهار الأربعاء قدام بايرن ميونخ 4-2 من بعد 13 انتصار وتلاتة تعادلات، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال قالت بلي القرعة غادي تنقص المنافسين المحتملين فالربع من ربعة لجوج، وغادي تحدد شكل الطريق حتى النهائي فوارسو نهار 29 ماي.",
  "وزادت بلي أخطر حاجة هي يوقع فنفس نص الطريق مع أولمبيك ليون، اللي سالا دور المجموعات أول بـ16 نقطة من 18 بلا ما يدخل فيه حتى هدف، وتشيلسي اللي مرماه حتى هو ما دخلوهش أهداف وسالا التالت بتمانية أهداف غير، وبلي تشيلسي ما يقدرش يلاقي برشلونة غير فالنهائي.",
  "وأشارت بلي برشلونة سالا دور المجموعات رابع بأقوى هجوم (28 هدف) مقابل سبعة أهداف دخلو مرماه، وبلي إلا كان ليون ماشي فالطريق ديالو فبايرن حتى هو غادي تكون عندو ماتش الرجوع فأرضو فنص النهائي قدام فريق بيري روميو.",
  "وحسب الجورنال، ريال مدريد (الخامس) ولا مانشستر سيتي (السادس) غادي يكون منافس برشلونة فالربع على الأغلب، وماتش الرجوع ف«سبوتيفاي كامب نو» نهار الأربعاء 31 مارس ولا الخميس 1 أبريل، من بعد ما مدريد ولا سيتي يفوتو بنفيكا (11) ولا روما (12) فملحق فبراير، وروما خسرات 1-6 من مدريد قبل جوج أيام.",
  "وذكرات بلي ريال مدريد واحد من خمسة فرق ما اتهزماتش فدور المجموعات مع ليون وبايرن وتشيلسي ومانشستر سيتي، وبلي تشيلسي وسيتي فأول وتاني الدوري الإنجليزي بفارق ربعة نقط بيناتهم، وهو نفس الفارق بين برشلونة المتصدر ومدريد فالدوري الإسباني للنساء.",
  "والفريقين كانو تلاقاو فربع نهائي النسخة اللي فاتت بفوز برشلونة 6-2 و6-0، وبرشلونة ربحات 7-0 فكامب نو هاد الموسم، حسب الجورنال."
 ],
 "title_arq": "برشلونة النسوي: قرعة دوري الأبطال اليوم... وريال مدريد ولا مانشستر سيتي في الربع",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي قرعة باقي أدوار دوري أبطال أوروبا للنساء غادي تتدار اليوم في نيون، وبلي برشلونة غادي يلاقي على الأغلب ريال مدريد ولا مانشستر سيتي في الربع وماتش الرجوع في كامب نو، وبلي أخطر حاجة هي يوقع في نفس نص الطريق مع ليون اللي سالا دور المجموعات أول بلا ما يدخل فيه حتى هدف.",
 "body_arq": [
  "قرعة باقي أدوار دوري أبطال أوروبا للنساء غادي تتدار اليوم في نيون، من بعد أول خسارة لبرشلونة في المسابقة من نهائي 2025 قدام أرسنال، اللي جات نهار الأربعاء قدام بايرن ميونخ 4-2 من بعد 13 انتصار وتلاتة تعادلات، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال قالت بلي القرعة غادي تنقص المنافسين المحتملين في الربع من ربعة لزوج، وغادي تحدد شكل الطريق حتى النهائي في وارسو نهار 29 ماي.",
  "وزادت بلي أخطر حاجة هي يوقع في نفس نص الطريق مع أولمبيك ليون، اللي سالا دور المجموعات أول بـ16 نقطة من 18 بلا ما يدخل فيه حتى هدف، وتشيلسي اللي مرماه حتى هو ما دخلوهش أهداف وسالا التالت بتمانية أهداف غير، وبلي تشيلسي ما يقدرش يلاقي برشلونة غير في النهائي.",
  "وأشارت بلي برشلونة سالا دور المجموعات رابع بأقوى هجوم (28 هدف) مقابل سبعة أهداف دخلو مرماه، وبلي إذا كان ليون ماشي في الطريق تاعو فبايرن حتى هو غادي تكون عندو ماتش الرجوع في أرضو في نص النهائي قدام فريق بيري روميو.",
  "وحسب الجورنال، ريال مدريد (الخامس) ولا مانشستر سيتي (السادس) غادي يكون منافس برشلونة في الربع على الأغلب، وماتش الرجوع في «سبوتيفاي كامب نو» نهار الأربعاء 31 مارس ولا الخميس 1 أبريل، من بعد ما مدريد ولا سيتي يفوتو بنفيكا (11) ولا روما (12) في ملحق فبراير، وروما خسرات 1-6 من مدريد قبل زوج أيام.",
  "وذكرات بلي ريال مدريد واحد من خمسة فرق ما اتهزماتش في دور المجموعات مع ليون وبايرن وتشيلسي ومانشستر سيتي، وبلي تشيلسي وسيتي في أول وتاني الدوري الإنجليزي بفارق ربعة نقط بيناتهم، وهو نفس الفارق بين برشلونة المتصدر ومدريد في الدوري الإسباني للنساء.",
  "والفريقين كانو تلاقاو في ربع نهائي النسخة اللي فاتت بفوز برشلونة 6-2 و6-0، وبرشلونة ربحات 7-0 في كامب نو هاد الموسم، حسب الجورنال."
 ],
}

a391 = {
 "id": "391",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T04:30:00Z",
 "photo": "cn391",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: 47 فوزًا في 56 مباراة... و2026 بأقل عدد تعادلات في تاريخ النادي",
 "summary": "ذكرت «موندو ديبورتيفو» أن برشلونة خاض 56 مباراة رسمية في 2026 حتى الآن بـ47 فوزًا وثماني هزائم وتعادل واحد فقط، أي 84% انتصارات، وإن التعادل الوحيد كان في مارس أمام نيوكاسل في ذهاب ثمن نهائي دوري الأبطال، وهو أقل عدد تعادلات في تاريخ النادي في سنة ميلادية.",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن برشلونة على وشك إغلاق عام 2026 بسجل استثنائي، فقبل آخر مباراة في السنة أمام ريال سوسيداد خاض الفريق 56 مباراة رسمية (32 بين يناير ويونيو و24 من أغسطس إلى ديسمبر)، حقق فيها 47 فوزًا وثماني هزائم وتعادلًا واحدًا فقط.",
  "وأوضحت الصحيفة أن هذه الأرقام تعني نسبة انتصارات تبلغ 84%، وهي فعالية لم يشهدها النادي منذ قرابة قرن، مع قدرة هجومية كبيرة، إذ سجل الفريق ثلاثة أهداف أو أكثر في 32 من تلك المباريات الـ56.",
  "وأضافت أن الرقم الأكثر لفتًا هو التعادلات، ففي اثني عشر شهرًا من المنافسة الشديدة لم يتعادل برشلونة إلا مرة واحدة، في مارس أمام نيوكاسل في ذهاب ثمن نهائي دوري الأبطال، وهو أقل عدد تعادلات في تاريخ النادي في سنة ميلادية واحدة (بحد أدنى 20 مباراة).",
  "وقالت إن هذا يعكس بصمة هانزي فليك غير القابلة للتفاوض، فهو في 141 مباراة على مقاعد بدلاء برشلونة تعادل عشر مرات فقط، لأن طرحه يرفض المضاربة، وهو خيار جريء كلّفه بعض الهزائم المؤلمة لكنه يعظّم النقاط.",
  "وأشارت إلى أن هذه الفلسفة ستقود عام 2027، مع دوري إسباني يسير في الطريق الصحيح، ودوري أبطال لم يخسر فيه الفريق إلا أمام باريس سان جيرمان مع أداء جيد، وظهور أول في الكأس أكد الجوع إلى الألقاب."
 ],
 "title_en": "Barcelona: 47 wins in 56 games, and 2026 with the fewest draws in the club's history",
 "summary_en": "Mundo Deportivo reported that Barcelona have played 56 official matches in 2026 so far, with 47 wins, eight defeats and only one draw, an 84% win rate, that the only draw came in March against Newcastle in the Champions League round-of-16 first leg, and that it is the fewest draws in the club's history in a calendar year.",
 "body_en": [
  "Mundo Deportivo reported that Barcelona are about to close 2026 with an extraordinary record: before their last match of the year against Real Sociedad they have played 56 official games (32 between January and June, 24 from August to December), winning 47, losing eight and drawing only one.",
  "The newspaper said those figures amount to an 84% win rate, an effectiveness the club had not seen for almost a century, along with heavy scoring: the team scored three or more goals in 32 of those 56 matches.",
  "It added that the most striking number is the draws: across twelve demanding months Barcelona have drawn only once, in March against Newcastle in the Champions League round-of-16 first leg, the fewest draws in the club's history in a single calendar year (with a minimum of 20 matches).",
  "It said this reflects Hansi Flick's non-negotiable stamp: in 141 matches on the Barcelona bench he has drawn only ten times, because his approach refuses to speculate, a bold choice that has cost him some painful defeats but maximises points.",
  "The newspaper said that philosophy will guide 2027, with LaLiga on track, a Champions League in which the team lost only to Paris Saint-Germain while competing, and a first Copa appearance that confirmed the appetite for trophies."
 ],
 "title_fr": "Barcelone : 47 victoires en 56 matches, et 2026 avec le moins de matches nuls de son histoire",
 "summary_fr": "Mundo Deportivo rapporte que le Barça a disputé 56 matches officiels en 2026 pour l'instant, avec 47 victoires, huit défaites et un seul match nul, soit 84 % de victoires, que le seul nul date de mars contre Newcastle en huitième de finale aller de Ligue des champions, et qu'il s'agit du plus faible total de nuls de l'histoire du club sur une année civile.",
 "body_fr": [
  "Mundo Deportivo rapporte que le Barça s'apprête à clore 2026 sur un bilan extraordinaire : avant son dernier match de l'année contre la Real Sociedad, il a disputé 56 rencontres officielles (32 entre janvier et juin, 24 d'août à décembre), avec 47 victoires, huit défaites et un seul match nul.",
  "Le journal précise que cela représente 84 % de victoires, une efficacité que le club n'avait pas connue depuis près d'un siècle, avec une grande force offensive : l'équipe a marqué trois buts ou plus dans 32 de ces 56 matches.",
  "Il ajoute que le chiffre le plus frappant est celui des nuls : sur douze mois exigeants, le Barça n'a fait match nul qu'une fois, en mars contre Newcastle en huitième de finale aller de Ligue des champions, le total le plus faible de l'histoire du club sur une année civile (avec un minimum de 20 matches).",
  "Selon le journal, cela reflète la marque non négociable de Hansi Flick : en 141 matches sur le banc barcelonais, il n'a fait match nul que dix fois, car son approche refuse la spéculation, un choix audacieux qui lui a coûté quelques défaites douloureuses mais qui maximise les points.",
  "Le journal estime que cette philosophie guidera 2027, avec une Liga en bonne voie, une Ligue des champions où l'équipe n'a perdu que contre le Paris Saint-Germain en rivalisant, et des débuts en Coupe qui ont confirmé son appétit de trophées."
 ],
 "title_arz": "برشلونة: 47 فوز في 56 ماتش... و2026 بأقل تعادلات في تاريخ النادي",
 "summary_arz": "«موندو ديبورتيفو» قالت إن برشلونة لعب 56 ماتش رسمي في 2026 لحد دلوقتي، فيهم 47 فوز وتمانية هزايم وتعادل واحد بس، يعني 84% انتصارات، وإن التعادل الوحيد كان في مارس قدام نيوكاسل في ذهاب تمن النهائي بدوري الأبطال، وإنه أقل عدد تعادلات في تاريخ النادي في سنة ميلادية.",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن برشلونة قرب يقفل 2026 بسجل استثنائي، فقبل آخر ماتش في السنة قدام ريال سوسيداد الفريق لعب 56 ماتش رسمي (32 بين يناير ويونيو و24 من أغسطس لحد ديسمبر)، كسب فيهم 47 وخسر تمانية وتعادل مرة واحدة بس.",
  "والصحيفة قالت إن الأرقام دي معناها نسبة انتصارات 84%، وهي فعالية النادي ما شافهاش من حوالي قرن، مع قوة هجومية كبيرة، لأن الفريق سجل تلات أهداف أو أكتر في 32 من الـ56 ماتش.",
  "وزادت إن الرقم الأغرب هو التعادلات، ففي 12 شهر من المنافسة الشديدة برشلونة ما تعادلش غير مرة، في مارس قدام نيوكاسل في ذهاب تمن النهائي بدوري الأبطال، وده أقل عدد تعادلات في تاريخ النادي في سنة ميلادية (بحد أدنى 20 ماتش).",
  "وقالت إن ده بيعكس بصمة هانزي فليك اللي مش قابلة للتفاوض، فهو في 141 ماتش على دكة برشلونة تعادل عشر مرات بس، لأن طرحه بيرفض المضاربة، وده اختيار جسور كلفه بعض الهزايم الموجعة بس بيظبط النقاط.",
  "وأشارت إن الفلسفة دي هتقود 2027، مع دوري إسباني ماشي في الطريق الصح، ودوري أبطال ما خسرش فيه غير قدام باريس سان جيرمان بأداء كويس، وظهور أول في الكأس أكد الجوع للألقاب."
 ],
 "title_ary": "برشلونة: 47 فوز في 56 ماتش... و2026 بأقل تعادلات في تاريخ النادي",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي برشلونة لعب 56 ماتش رسمي ف2026 حتى دابا، فيهم 47 فوز وتمانية هزايم وتعادل واحد غير، يعني 84% انتصارات، وبلي التعادل الوحيد كان فمارس قدام نيوكاسل فذهاب تمن النهائي بدوري الأبطال، وبلي هو أقل عدد تعادلات فتاريخ النادي فسنة ميلادية.",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي برشلونة قريب يسد 2026 بسجل استثنائي، حيت قبل آخر ماتش فالعام قدام ريال سوسيداد الفريق لعب 56 ماتش رسمي (32 بين يناير ويونيو و24 من غشت حتى دجنبر)، ربح فيهم 47 وخسر تمانية وتعادل مرة واحدة غير.",
  "والجورنال قالت بلي الأرقام هادي كتعني نسبة انتصارات 84%، وهي فعالية النادي ما شافهاش من حوالي قرن، مع قوة هجومية كبيرة، حيت الفريق سجل ثلاثة أهداف ولا أكثر ف32 من 56 ماتش.",
  "وزادت بلي الرقم اللي كيلفت النظر أكثر هو التعادلات، ف12 شهر من المنافسة القوية برشلونة ما تعادلش غير مرة، فمارس قدام نيوكاسل فذهاب تمن النهائي بدوري الأبطال، وهادشي أقل عدد تعادلات فتاريخ النادي فسنة ميلادية (بحد أدنى 20 ماتش).",
  "وقالت بلي هادشي كيعكس بصمة هانزي فليك اللي ما كتتفاوضش، حيت ف141 ماتش على دكة برشلونة تعادل عشر مرات غير، حيت طريقتو كترفض المضاربة، وهادشي اختيار جسور كلفو بعض الهزايم الموجعة ولكن كيعظم النقط.",
  "وأشارت بلي هاد الفلسفة غادي تقود 2027، مع ليغا ماشية فالطريق الصحيح، ودوري أبطال ما خسرش فيه غير قدام باريس سان جيرمان بأداء مزيان، وظهور أول فالكأس أكد الجوع للألقاب."
 ],
 "title_arq": "برشلونة: 47 فوز في 56 ماتش... و2026 بأقل تعادلات في تاريخ النادي",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي برشلونة لعب 56 ماتش رسمي في 2026 حتى دابا، فيهم 47 فوز وتمانية هزايم وتعادل واحد غير، يعني 84% انتصارات، وبلي التعادل الوحيد كان في مارس قدام نيوكاسل في ذهاب تمن النهائي بدوري الأبطال، وبلي هو أقل عدد تعادلات في تاريخ النادي في سنة ميلادية.",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي برشلونة قريب يسد 2026 بسجل استثنائي، حيت قبل آخر ماتش في العام قدام ريال سوسيداد الفريق لعب 56 ماتش رسمي (32 بين جانفي وجوان و24 من أوت حتى ديسمبر)، ربح فيهم 47 وخسر تمانية وتعادل مرة واحدة غير.",
  "والجورنال قالت بلي الأرقام هادي كتعني نسبة انتصارات 84%، وهي فعالية النادي ما شافهاش من حوالي قرن، مع قوة هجومية كبيرة، حيت الفريق سجل ثلاثة أهداف ولا أكثر في 32 من 56 ماتش.",
  "وزادت بلي الرقم اللي كيلفت النظر أكثر هو التعادلات، في 12 شهر من المنافسة القوية برشلونة ما تعادلش غير مرة، في مارس قدام نيوكاسل في ذهاب تمن النهائي بدوري الأبطال، وهادشي أقل عدد تعادلات في تاريخ النادي في سنة ميلادية (بحد أدنى 20 ماتش).",
  "وقالت بلي هادشي كيعكس بصمة هانزي فليك اللي ما كتتفاوضش، حيت في 141 ماتش على دكة برشلونة تعادل عشر مرات غير، حيت طريقتو كترفض المضاربة، وهادشي اختيار جسور كلفو بعض الهزايم الموجعة ولكن كيعظم النقط.",
  "وأشارت بلي هاد الفلسفة غادي تقود 2027، مع ليغا ماشية في الطريق الصحيح، ودوري أبطال ما خسرش فيه غير قدام باريس سان جيرمان بأداء مزيان، وظهور أول في الكأس أكد الجوع للألقاب."
 ],
}

d['news'][0:0] = [a390, a391]
d['photos']['cn390'] = {
 "src": "photos/cn390.jpg",
 "alt": "ملعب كامب نو ممتلئ في مباراة نسائية لدوري أبطال أوروبا، صورة أرشيفية",
 "pos": "50% 50%",
 "who": "ملعب كامب نو في مباراة نسائية لدوري أبطال أوروبا (صورة أرشيفية)",
 "who_en": "Camp Nou at a women's Champions League match (archive photo)",
 "who_fr": "Le Camp Nou lors d’un match féminin de Ligue des champions (photo d’archive)",
 "author": "Jove",
 "author_en": "Jove",
 "license": "CC0",
 "page": "https://commons.wikimedia.org/wiki/File:FCB-WLF_2022_Women_UCL_football_match_(WR_assistance_22_April)_-_view.jpg",
}
d['photos']['cn391'] = {
 "src": "photos/cn391.jpg",
 "alt": "ملعب كامب نو ومدينة برشلونة من الجو، صورة أرشيفية",
 "pos": "50% 50%",
 "who": "ملعب كامب نو ومدينة برشلونة من الجو (صورة أرشيفية)",
 "who_en": "Camp Nou and the city of Barcelona from the air (archive photo)",
 "who_fr": "Le Camp Nou et la ville de Barcelone vus du ciel (photo d’archive)",
 "author": "Jo",
 "author_en": "Jo",
 "license": "Public domain",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_des_de_l%27helic%C3%B2pter.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first ids', [n['id'] for n in d['news'][:3]])
