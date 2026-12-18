import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "407",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T12:23:34Z",
 "photo": "cn407",
 "source": "موندو ديبورتيفو",
 "evidence": "official",
 "title": "فليك يمنح فريقه 9 أو 9.5 عن 2026: «الحلم بدوري الأبطال رائع لكن خطوة بخطوة»",
 "summary": "قال هانزي فليك في مؤتمر صحافي قبل مواجهة ريال سوسيداد إن 2026 كان عامًا رائعًا ويستحق عليه لاعبوه 9 أو 9.5 من 10، وإن هدف 2027 يبقى الفوز بالألقاب وأن الحلم بدوري الأبطال رائع لكن الطريق خطوة بخطوة، وأكد أن بيدري سيحصل على دقائق يوم السبت وأن الفكرة أن يكون لامين يامال جاهزًا لديربي إسبانيول في 2 يناير.",
 "body": [
  "قال هانزي فليك، مدرب برشلونة، في مؤتمر صحافي عشية مباراة ريال سوسيداد التي يختتم بها فريقه 2026، إنه راضٍ جدًا عن عمل لاعبيه هذا العام: «كان عامًا رائعًا، لا يصل إلى 10، لكن ربما أمنحهم 9 أو 9.5».",
  "وفيما يخص 2027، قال المدرب الألماني إن الهدف لا يتغير: «لا شيء يتغير، الهدف هو الفوز بالألقاب. الحلم بدوري الأبطال رائع، لكن علينا أن نسير خطوة بخطوة ونعمل كل يوم بنسبة 100%، هذا ما نحتاجه».",
  "وأكد فليك أن بيدري سيحصل على بعض الدقائق في مباراة السبت أمام ريال سوسيداد في «سبوتيفاي كامب نو»، بعد أن تدرب مع المجموعة ليومين متتاليين.",
  "وأوضح أن الفكرة هي أن يكون لامين يامال جاهزًا لديربي 2 يناير أمام إسبانيول في «آر سي دي إي ستاديوم»."
 ],
 "title_en": "Flick gives his team a 9 or 9.5 for 2026: dreaming of the Champions League is great, but step by step",
 "summary_en": "Hansi Flick said in his pre-match press conference before Real Sociedad that 2026 has been a fantastic year and his players deserve a 9 or 9.5 out of 10, that the aim for 2027 remains winning titles and dreaming of the Champions League is great but the way is step by step, and confirmed Pedri will get minutes on Saturday and that the idea is for Lamine Yamal to be ready for the Espanyol derby on 2 January.",
 "body_en": [
  "Hansi Flick, the Barcelona coach, said in his press conference on the eve of the Real Sociedad match that closes his team's 2026 that he is very satisfied with his players' work this year: 'It has been a fantastic year, not a 10, but maybe I'd give them a 9 or 9.5.'",
  "On 2027, the German coach said the aim does not change: 'Nothing changes, the objective is to win titles. Dreaming of the Champions League is fantastic, but we have to go step by step, working every day at 100%, that is what we need.'",
  "Flick confirmed that Pedri will get some minutes in Saturday's match against Real Sociedad at Spotify Camp Nou, after training with the group for two consecutive days.",
  "He explained that the idea is for Lamine Yamal to be ready for the 2 January derby against Espanyol at RCDE Stadium."
 ],
 "title_fr": "Flick note son équipe 9 ou 9,5 pour 2026 : rêver de la Ligue des champions est bien, mais pas à pas",
 "summary_fr": "Hansi Flick a déclaré en conférence de presse avant la Real Sociedad que 2026 a été une année fantastique et que ses joueurs méritent un 9 ou 9,5 sur 10, que l'objectif pour 2027 reste de gagner des titres et que rêver de la Ligue des champions est bien mais qu'il faut avancer pas à pas, confirmant que Pedri aura des minutes samedi et que l'idée est que Lamine Yamal soit prêt pour le derby contre l'Espanyol le 2 janvier.",
 "body_fr": [
  "Hansi Flick, l'entraîneur du Barça, a déclaré en conférence de presse à la veille du match contre la Real Sociedad qui clôt 2026 pour son équipe qu'il est très satisfait du travail de ses joueurs cette année : « Ça a été une année fantastique, ça n'atteint pas 10, mais je leur mettrais peut-être 9 ou 9,5. »",
  "Sur 2027, l'entraîneur allemand a indiqué que l'objectif ne change pas : « Rien ne change, l'objectif est de gagner des titres. Rêver de la Ligue des champions est fantastique, mais nous devons avancer pas à pas, en travaillant chaque jour à 100 %, c'est ce dont nous avons besoin. »",
  "Flick a confirmé que Pedri aura quelques minutes samedi contre la Real Sociedad au Spotify Camp Nou, après deux jours consécutifs d'entraînement avec le groupe.",
  "Il a expliqué que l'idée est que Lamine Yamal soit prêt pour le derby du 2 janvier contre l'Espanyol au RCDE Stadium."
 ],
 "title_arz": "فليك بيدي فريقه 9 أو 9.5 عن 2026: «الحلم بدوري الأبطال حلو بس خطوة بخطوة»",
 "summary_arz": "هانزي فليك قال في مؤتمر صحافي قبل ماتش ريال سوسيداد إن 2026 كان سنة حلوة ولاعيبه يستاهلوا 9 أو 9.5 من 10، وإن هدف 2027 فضل الفوز بالألقاب وإن الحلم بدوري الأبطال حلو بس الطريق خطوة بخطوة، وأكد إن بيدري هياخد دقايق يوم السبت وإن الفكرة إن لامين يامال يبقى جاهز لديربي إسبانيول في 2 يناير.",
 "body_arz": [
  "هانزي فليك، مدرب برشلونة، قال في مؤتمر صحافي عشية ماتش ريال سوسيداد اللي فريقه بيقفل بيه 2026، إنه راضي جدًا عن شغل لاعيبه السنة دي: «كانت سنة حلوة، مش واصلة 10، بس ممكن أديهم 9 أو 9.5».",
  "وعن 2027، المدرب الألماني قال إن الهدف ما بيتغيرش: «مافيش حاجة بتتغير، الهدف هو الفوز بالألقاب. الحلم بدوري الأبطال حلو، بس لازم نمشي خطوة بخطوة ونشتغل كل يوم بـ100%، ده اللي محتاجينه».",
  "وفليك أكد إن بيدري هياخد شوية دقايق في ماتش السبت قدام ريال سوسيداد في «سبوتيفاي كامب نو»، بعد ما تمرن مع المجموعة يومين على التوالي.",
  "ووضّح إن الفكرة إن لامين يامال يبقى جاهز لديربي 2 يناير قدام إسبانيول في «آر سي دي إي ستاديوم»."
 ],
 "title_ary": "فليك كيعطي فريقو 9 ولا 9.5 على 2026: «الحلم بدوري الأبطال زوين ولكن خطوة بخطوة»",
 "summary_ary": "هانزي فليك قال فمؤتمر صحافي قبل ماتش ريال سوسيداد بلي 2026 كانت عام زوين ولاعبينو كيستاحقو 9 ولا 9.5 من 10، وبلي هدف 2027 باقي هو الفوز بالألقاب وبلي الحلم بدوري الأبطال زوين ولكن الطريق خطوة بخطوة، وأكد بلي بيدري غادي ياخد شي دقايق نهار السبت وبلي الفكرة هي بلي لامين يامال يبقى واجد لديربي إسبانيول ف2 يناير.",
 "body_ary": [
  "هانزي فليك، مدرب برشلونة، قال فمؤتمر صحافي فالعشية ديال ماتش ريال سوسيداد اللي فريقو كيسد بيه 2026، بلي راضي بزاف على خدمة لاعبينو هاد العام: «كانت عام زوين، ما كيوصلش ل10، ولكن يمكن نعطيهم 9 ولا 9.5».",
  "وعلى 2027، المدرب الألماني قال بلي الهدف ما كيتبدلش: «ما كاين حتى شي حاجة كتتبدل، الهدف هو الفوز بالألقاب. الحلم بدوري الأبطال زوين، ولكن خاصنا نمشيو خطوة بخطوة ونخدمو كل نهار بـ100%، هادشي اللي محتاجين».",
  "وفليك أكد بلي بيدري غادي ياخد شي دقايق فماتش السبت قدام ريال سوسيداد ف«سبوتيفاي كامب نو»، من بعد ما تمرن مع المجموعة جوج أيام على التوالي.",
  "ووضّح بلي الفكرة هي بلي لامين يامال يبقى واجد لديربي 2 يناير قدام إسبانيول ف«آر سي دي إي ستاديوم»."
 ],
 "title_arq": "فليك يعطي فريقو 9 ولا 9.5 على 2026: «الحلم بدوري الأبطال زوين ولكن خطوة بخطوة»",
 "summary_arq": "هانزي فليك قال في مؤتمر صحافي قبل ماتش ريال سوسيداد بلي 2026 كانت عام زوين ولاعبينو يستاحقو 9 ولا 9.5 من 10، وبلي هدف 2027 باقي هو الفوز بالألقاب وبلي الحلم بدوري الأبطال زوين ولكن الطريق خطوة بخطوة، وأكد بلي بيدري غادي ياخد شي دقايق نهار السبت وبلي الفكرة هي بلي لامين يامال يبقى واجد لديربي إسبانيول في 2 يناير.",
 "body_arq": [
  "هانزي فليك، مدرب برشلونة، قال في مؤتمر صحافي في العشية تاع ماتش ريال سوسيداد اللي فريقو يسد بيه 2026، بلي راضي بزاف على خدمة لاعبينو هاد العام: «كانت عام زوين، ما يوصلش ل10، ولكن يمكن نعطيهم 9 ولا 9.5».",
  "وعلى 2027، المدرب الألماني قال بلي الهدف ما يتبدلش: «ما كاين حتى شي حاجة تتبدل، الهدف هو الفوز بالألقاب. الحلم بدوري الأبطال زوين، ولكن خاصنا نمشيو خطوة بخطوة ونخدمو كل نهار بـ100%، هادشي اللي محتاجين».",
  "وفليك أكد بلي بيدري غادي ياخد شي دقايق في ماتش السبت قدام ريال سوسيداد في «سبوتيفاي كامب نو»، من بعد ما تمرن مع المجموعة زوج أيام على التوالي.",
  "ووضّح بلي الفكرة هي بلي لامين يامال يبقى واجد لديربي 2 يناير قدام إسبانيول في «آر سي دي إي ستاديوم»."
 ],
}

d['news'].insert(0, art)
d['photos']['cn407'] = {
 "src": "photos/cn407.jpg",
 "alt": "كؤوس أوروبا في متحف النادي، صورة توضيحية",
 "pos": "50% 50%",
 "who": "كؤوس أوروبا في متحف النادي (صورة توضيحية)",
 "who_en": "The European Cups in the club museum (illustrative photo)",
 "who_fr": "Les Coupes d’Europe au musée du club (photo d’illustration)",
 "author": "Ank Kumar",
 "author_en": "Ank Kumar",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Camp_Nou_Experience_(_Ank_Kumar,_INFOSYS_Limited_)_20.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
