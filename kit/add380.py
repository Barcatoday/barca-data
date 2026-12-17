import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "380",
 "category": "الفريق",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T17:03:24Z",
 "photo": "cn380",
 "source": "موندو ديبورتيفو",
 "title": "بايرن يرد على اهتمام برشلونة بكلارا بيل: «بالطبع نريد تجديد عقدها»",
 "summary": "قال هربرت هاينر، رئيس بايرن ميونخ، إن النادي يريد تجديد عقد مهاجمته كلارا بيل المرتبطة ببرشلونة، وإنه «لا يرى أي سبب» لتوقيعها للبارسا بعد الشوط الأول من مباراة الفريقين، مشددًا على أن بايرن مستعد لفعل الكثير للحفاظ على لاعبيه الأساسيين.",
 "body": [
  "قال هربرت هاينر، رئيس بايرن ميونخ، إن ناديه يريد تجديد عقد كلارا بيل، مهاجمة الفريق النسائي التي ارتبط اسمها ببرشلونة، في تصريحات نقلتها صحف ألمانية مثل بيلد ونشرتها موندو ديبورتيفو.",
  "وقادت بيل، 26 عامًا، فريقها بقوة وفاعلية في الفوز على برشلونة في الجولة الأخيرة من مرحلة الدوري في دوري أبطال أوروبا النسائي، وهي على أجندة النادي الكاتالوني منذ مدة، وينتهي عقدها مع بايرن في يونيو المقبل، ما يجعلها من أكثر اللاعبات طلبًا في سوق صيف 2027.",
  "وقال هاينر: «بالطبع، نريد تجديد عقد كلارا بيل»، وأضاف بعد الشوط الأول من المباراة التي أقيمت في ميونخ: «بعد أول 45 دقيقة لا أرى أي سبب لتوقيع كلارا لبرشلونة»، في عبارة بدت ساخرة.",
  "وتابع: «برشلونة هو المرجع في كرة القدم الأوروبية، خصوصًا في ما يتعلق بالتسويق، لكن لدينا نحن أيضًا إمكانات كبيرة»، مشددًا على أن النادي مستعد لفعل الكثير للحفاظ على عموده الفقري، بعد تجديد ليندا دالمان حتى 2029 هذا الأسبوع، ومؤكدًا أن بيل وجولييا غوين وفرانتزي كيت يمكن أن يصبحن أساطير في النادي، وأن المال عامل مهم لكن لا يجب أن يكون العامل الحاسم.",
  "وكانت بيل قد قالت مؤخرًا إن احتمال انتقالها إلى برشلونة ليس «مفاجأة»، وإن الشتاء سيكون فرصة «للتفكير» في خطوتها المقبلة في مسيرتها.",
  "وذكرت الصحيفة أن استبدالها في الدقائق الأخيرة من المباراة بدا دعوة إلى التصفيق الكبير الذي نالته من الجمهور، في ظل سعي بايرن إلى الحفاظ على صلته بنجمته."
 ],
 "title_en": "Bayern answer Barcelona's interest in Klara Buhl: 'Of course we want to renew her contract'",
 "summary_en": "Bayern Munich president Herbert Hainer said the club want to renew the contract of forward Klara Buhl, who has been linked with Barcelona, and that he sees \u201cno reason\u201d for her to sign for Barça after the first half of the two sides' match, stressing Bayern are ready to do a lot to keep their key players.",
 "body_en": [
  "Bayern Munich president Herbert Hainer said the club want to renew the contract of Klara Buhl, the women's team forward who has been linked with Barcelona, in comments reported by German outlets such as Bild and published by Mundo Deportivo.",
  "Buhl, 26, led her side with power and accuracy in the win over Barcelona on the final matchday of the women's Champions League league phase, has long been on the Catalan club's agenda, and her Bayern contract ends in June, making her one of the most sought-after players in the summer 2027 market.",
  "Hainer said: \u201cOf course we want to renew Klara Buhl's contract,\u201d adding after the first half of the match in Munich: \u201cAfter the first 45 minutes, I see no reason why Klara should sign for Barcelona,\u201d in a remark that appeared to be ironic.",
  "He went on: \u201cBarcelona are the reference in European football, especially when it comes to marketing, but we also have a lot of potential,\u201d stressing the club are ready to do a lot to keep their spine, after renewing Linda Dallmann until 2029 this week, and saying Buhl, Giulia Gwinn and Franzi Kett can become legends at the club and that money matters but should not be the decisive factor.",
  "Buhl recently said the possibility of moving to Barcelona was no \u201csurprise\u201d, and that the winter would give her a chance to \u201creflect\u201d on her next career step.",
  "The newspaper noted that her substitution late in the match looked like an invitation to the big ovation she received from the crowd, as Bayern try to keep their connection with their star."
 ],
 "title_fr": "Le Bayern répond à l'intérêt du Barça pour Klara Buhl : « Bien sûr que nous voulons la prolonger »",
 "summary_fr": "Le président du Bayern Munich Herbert Hainer a déclaré que le club veut prolonger le contrat de l'attaquante Klara Buhl, liée au Barça, et qu'il ne voit « aucune raison » à sa signature au Barça après la première période du match entre les deux équipes, soulignant que le Bayern est prêt à beaucoup faire pour garder ses cadres.",
 "body_fr": [
  "Le président du Bayern Munich Herbert Hainer a déclaré que le club veut prolonger le contrat de Klara Buhl, attaquante de l'équipe féminine liée au Barça, selon des propos rapportés par des médias allemands comme Bild et publiés par Mundo Deportivo.",
  "Buhl, 26 ans, a porté son équipe avec puissance et efficacité lors de la victoire sur le Barça à la dernière journée de la phase de ligue de la Ligue des champions féminine, figure depuis longtemps sur l'agenda du club catalan, et son contrat avec le Bayern expire en juin, ce qui en fait l'une des joueuses les plus convoitées du marché de l'été 2027.",
  "Hainer a déclaré : « Bien sûr que nous voulons prolonger le contrat de Klara Buhl », ajoutant après la première période du match à Munich : « Après les 45 premières minutes, je ne vois aucune raison pour que Klara signe au Barça », une remarque qui semblait ironique.",
  "Il a poursuivi : « Le Barça est la référence du football européen, surtout en matière de marketing, mais nous avons aussi beaucoup de potentiel », soulignant que le club est prêt à beaucoup faire pour garder sa colonne vertébrale, après la prolongation de Linda Dallmann jusqu'en 2029 cette semaine, et affirmant que Buhl, Giulia Gwinn et Franzi Kett peuvent devenir des légendes du club et que l'argent compte mais ne doit pas être décisif.",
  "Buhl a récemment déclaré que la possibilité d'un départ au Barça n'était pas une « surprise », et que l'hiver lui servirait à « réfléchir » à la prochaine étape de sa carrière.",
  "Le journal note que son remplacement en fin de match ressemblait à une invitation à la grande ovation qu'elle a reçue du public, alors que le Bayern cherche à entretenir son lien avec sa star."
 ],
 "title_arz": "بايرن بيرد على اهتمام برشلونة بكلارا بيل: «طبعًا عايزين نجدّد عقدها»",
 "summary_arz": "هربرت هاينر، رئيس بايرن ميونخ، قال إن النادي عايز يجدّد عقد مهاجمته كلارا بيل اللي اسمها مرتبط ببرشلونة، وإنه «مش شايف أي سبب» إنها توقّع للبارسا بعد الشوط الأول من ماتش الفريقين، وشدّد على إن بايرن مستعد يعمل كتير عشان يحافظ على لاعبيه الأساسيين.",
 "body_arz": [
  "هربرت هاينر، رئيس بايرن ميونخ، قال إن النادي عايز يجدّد عقد كلارا بيل، مهاجمة الفريق النسائي اللي اسمها مرتبط ببرشلونة، في تصريحات نقلتها صحف ألمانية زي بيلد ونشرتها موندو ديبورتيفو.",
  "وبيل، 26 سنة، قادت فريقها بقوة ودقة في الفوز على برشلونة في الجولة الأخيرة من مرحلة الدوري في دوري أبطال أوروبا النسائي، واسمها على أجندة النادي الكاتالوني من فترة، وعقدها مع بايرن بيخلص في يونيو الجاي، وده بيخليها من أكتر اللاعبات طلبًا في سوق صيف 2027.",
  "وهاينر قال: «طبعًا عايزين نجدّد عقد كلارا بيل»، وزاد بعد الشوط الأول من الماتش اللي اتلعب في ميونخ: «بعد أول 45 دقيقة مش شايف أي سبب إن كلارا توقّع لبرشلونة»، في عبارة شكلها ساخرة.",
  "وكمّل: «برشلونة هو المرجع في كورة أوروبا، خصوصًا في التسويق، بس احنا كمان عندنا إمكانات كبيرة»، وشدّد على إن النادي مستعد يعمل كتير عشان يحافظ على عموده الفقري، بعد تجديد ليندا دالمان لحد 2029 الأسبوع ده، وأكد إن بيل وجولييا غوين وفرانتزي كيت ممكن يبقوا أساطير في النادي، وإن الفلوس عامل مهم بس مش لازم تكون العامل الحاسم.",
  "وبيل كانت قالت قريب إن احتمال انتقالها لبرشلونة مش «مفاجأة»، وإن الشتا هيكون فرصة «للتفكير» في خطوتها الجاية في مشوارها.",
  "والصحيفة ذكرت إن تبديلها في الدقايق الأخيرة من الماتش شكله كان دعوة للتصفيق الكبير اللي خدته من الجمهور، في وقت بايرن بيحاول يحافظ على صلته بنجمته."
 ],
 "title_ary": "بايرن كيرد على اهتمام برشلونة بكلارا بيل: «طبعًا باغيين نجدّدو عقدها»",
 "summary_ary": "هربرت هاينر، رئيس بايرن ميونخ، قال بلي النادي باغي يجدّد عقد المهاجمة ديالو كلارا بيل اللي سميتها مرتبطة ببرشلونة، وبلي «ماشي شايف حتى سبب» باش توقّع للبارسا من بعد الشوط الأول من ماتش الفريقين، وشدّد بلي بايرن مستعد يدير بزاف باش يحافظ على اللاعبين الأساسيين ديالو.",
 "body_ary": [
  "هربرت هاينر، رئيس بايرن ميونخ، قال بلي النادي باغي يجدّد عقد كلارا بيل، مهاجمة الفريق النسائي اللي سميتها مرتبطة ببرشلونة، فتصريحات نقلاتها صحف ألمانية بحال بيلد ونشراتها موندو ديبورتيفو.",
  "وبيل، 26 عام، قادت الفريق ديالها بالقوة والدقة فالفوز على برشلونة فالجولة الأخيرة من مرحلة الدوري فدوري أبطال أوروبا النسائي، وسميتها فالأجندة ديال النادي الكاتالوني من مدة، والعقد ديالها مع بايرن كيسالي فيونيو الجاي، وهادشي كيخليها من أكثر اللاعبات مطلوبين فسوق صيف 2027.",
  "وهاينر قال: «طبعًا باغيين نجدّدو عقد كلارا بيل»، وزاد من بعد الشوط الأول من الماتش اللي دار فميونخ: «من بعد أول 45 دقيقة ماشي شايف حتى سبب باش كلارا توقّع لبرشلونة»، فعبارة كيبان ساخرة.",
  "وكمّل: «برشلونة هو المرجع فكورة أوروبا، خصوصًا فالتسويق، ولكن حنا حتى احنا عندنا إمكانات كبيرة»، وشدّد بلي النادي مستعد يدير بزاف باش يحافظ على العمود الفقري ديالو، من بعد ما جدّد لليندا دالمان حتى 2029 هاد الأسبوع، وأكد بلي بيل وجولييا غوين وفرانتزي كيت يمكن يولو أساطير فالنادي، وبلي الفلوس عامل مهم ولكن ماشي خاصو يكون العامل الحاسم.",
  "وبيل كانت قالت قريب بلي احتمال انتقالها لبرشلونة ماشي «مفاجأة»، وبلي الشتا غادي يكون فرصة «للتفكير» فالخطوة الجاية ديال مسيرتها.",
  "والصحيفة ذكرات بلي التبديل ديالها فالدقايق الأخيرة من الماتش كان كيبان دعوة للتصفيق الكبير اللي خداتو من الجمهور، فوقتاش بايرن كيحاول يحافظ على الصلة ديالو بالنجمة ديالو."
 ],
 "title_arq": "بايرن يرد على اهتمام برشلونة بكلارا بيل: «طبعًا حابين نجدّدو عقدها»",
 "summary_arq": "هربرت هاينر، رئيس بايرن ميونخ، قال بلي النادي حاب يجدّد عقد المهاجمة تاعو كلارا بيل اللي سميتها مرتبطة ببرشلونة، وبلي «ماشي شايف حتى سبب» باش توقّع للبارسا من بعد الشوط الأول من ماتش الفريقين، وشدّد بلي بايرن مستعد يدير بزاف باش يحافظ على اللاعبين الأساسيين تاعو.",
 "body_arq": [
  "هربرت هاينر، رئيس بايرن ميونخ، قال بلي النادي حاب يجدّد عقد كلارا بيل، مهاجمة الفريق النسائي اللي سميتها مرتبطة ببرشلونة، في تصريحات نقلتها صحف ألمانية كيف بيلد ونشرتها موندو ديبورتيفو.",
  "وبيل، 26 سنة، قادت الفريق تاعها بالقوة والدقة في الفوز على برشلونة في الجولة الأخيرة من مرحلة الدوري في دوري أبطال أوروبا النسائي، وسميتها في الأجندة تاع النادي الكاتالوني من مدة، والعقد تاعها مع بايرن يكمل في يونيو الجاي، وهادشي يخليها من أكثر اللاعبات مطلوبين في سوق صيف 2027.",
  "وهاينر قال: «طبعًا حابين نجدّدو عقد كلارا بيل»، وزاد من بعد الشوط الأول من الماتش اللي دار في ميونخ: «من بعد أول 45 دقيقة ماشي شايف حتى سبب باش كلارا توقّع لبرشلونة»، في عبارة تبان ساخرة.",
  "وكمّل: «برشلونة هو المرجع في كورة أوروبا، خاصة في التسويق، بصح حنا حتى احنا عندنا إمكانات كبيرة»، وشدّد بلي النادي مستعد يدير بزاف باش يحافظ على العمود الفقري تاعو، من بعد ما جدّد لليندا دالمان حتى 2029 هاد الأسبوع، وأكد بلي بيل وجولييا غوين وفرانتزي كيت ممكن يولو أساطير في النادي، وبلي الفلوس عامل مهم بصح ماشي لازم يكون العامل الحاسم.",
  "وبيل كانت قالت قريب بلي احتمال انتقالها لبرشلونة ماشي «مفاجأة»، وبلي الشتا غادي يكون فرصة «للتفكير» في الخطوة الجاية تاع مسيرتها.",
  "والصحيفة ذكرت بلي التبديل تاعها في الدقايق الأخيرة من الماتش كان يبان دعوة للتصفيق الكبير اللي خداتو من الجمهور، في وقت بايرن يحاول يحافظ على الصلة تاعو بالنجمة تاعو."
 ],
}

d['news'].insert(0, art)
d['photos']['cn380'] = {
 "src": "photos/cn380.jpg",
 "alt": "لاعبة من بايرن ميونخ النسائي في مباراة بدوري أبطال أوروبا 2024",
 "pos": "50% 30%",
 "who": "لاعبة من بايرن ميونخ النسائي في مباراة بدوري أبطال أوروبا 2024 (صورة توضيحية)",
 "who_en": "A Bayern Munich women's player in a 2024 Champions League match (illustrative photo)",
 "who_fr": "Une joueuse du Bayern Munich féminin lors d'un match de Ligue des champions 2024 (photo d'illustration)",
 "author": "MichaelEmilio, Wikimedia Commons",
 "author_en": "MichaelEmilio, Wikimedia Commons",
 "license": "CC BY 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Valerenga-Bayern_WUCL_21-11-2024_15.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
