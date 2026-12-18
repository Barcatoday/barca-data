import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "399",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T08:59:11Z",
 "photo": "cn399",
 "source": "موندو ديبورتيفو (نقلًا عن «راك 1»)",
 "title": "برشلونة يبحث بيع 140 ألف قميص من علامته الخاصة في أسواق أفريقية بأقل من 20 يورو",
 "summary": "ذكرت «موندو ديبورتيفو» أن برشلونة يدرس خطة لبيع 140 ألف قميص من علامته الخاصة خُزّنت منذ 2024 في وقت كانت علاقته مع نايكي متوترة، وأن الخطة تقوم على بيعها في أسواق غير استراتيجية للشركة الأميركية وأبرزها أفريقيا بسعر أقل من 20 يورو، لاستعادة جزء من استثمار كلّف بين ثلاثة وأربعة ملايين يورو.",
 "body": [
  "ذكرت «موندو ديبورتيفو» أن برشلونة يملك خطة لبيع 140 ألف قميص من علامته الخاصة كانت مخزّنة منذ إنتاجها في 2024، حين كانت علاقته مع نايكي في أسوأ حالاتها وأعلن النادي رغبته في فسخ الاتفاق الذي يربطه بالشركة الأميركية.",
  "وأوضحت الصحيفة أن الأندية الرياضية الأخرى لم يكن لديها وقت لإطلاق خط كامل لموسم 2024-2025، فقرر النادي إنتاج أكبر عدد ممكن من القمصان بشكل خاص، وأنه في نوفمبر 2024 وبعد مسار قضائي تصالح برشلونة ونايكي فلم ترَ تلك القمصان النور.",
  "وأضافت أن برنامج «تو ديراس» على إذاعة «راك 1» كشف المشروع، وأن تصميم القمصان وإنتاجها وتخزينها لسنتين كلّف بين ثلاثة وأربعة ملايين يورو، وهي كلفة يُعتبر إنفاقها في محله لأنها شكلت ضغطًا ناجحًا على نايكي لتحسين عرضها، لكن القرار الآن هو عرضها للبيع لمحاولة تحقيق بعض الفائدة.",
  "وبحسب الصحيفة، فإن الخطة، التي ما زالت قيد الدراسة، تقوم على بيعها في أسواق غير استراتيجية لنايكي، وهو ما يعني توجيه الهدف إلى أفريقيا حيث ستُباع بأقل من 20 يورو، ويرى النادي في ذلك وسيلة لتقليص التقليد في بلدان أفريقية يصعب فيها الوصول إلى سعر القميص الرسمي.",
  "وأشارت إلى أن الاستثمار كان سيكون أكبر، لكن الاتفاق مع نايكي جاء في الوقت المناسب لوقف بقية الإنتاج المخطط: القميص الثاني والثالث وقمصان بقية الأقسام وكل المواد التي تحتاجها الفرق المحترفة من معاطف وأطقم تدريب."
 ],
 "title_en": "Barcelona look to sell 140,000 own-brand shirts in African markets at under 20 euros",
 "summary_en": "Mundo Deportivo reported that Barcelona are studying a plan to sell 140,000 own-brand shirts stored since 2024, when relations with Nike were at a low, by selling them in markets that are not strategic for the American company, chiefly Africa at under 20 euros, to recover part of an investment that cost between three and four million euros.",
 "body_en": [
  "Mundo Deportivo reported that Barcelona hold a plan to sell 140,000 own-brand shirts that have been in storage since they were produced in 2024, when relations with Nike were at their worst and the club announced it wanted to break the agreement binding it to the American company.",
  "The newspaper said other sportswear firms had no time to launch a full line for 2024-25, so the club decided to produce as many shirts as possible privately, and that in November 2024, after a legal process, Barcelona and Nike reconciled and the shirts never came out.",
  "It added that RAC1's Tu Diràs programme revealed the project, and that designing, producing and storing the shirts for two years cost between three and four million euros, a sum considered well spent because it created useful pressure on Nike to improve its offer, though the decision now is to put them on sale to recover some of it.",
  "According to the newspaper, the plan, still under study, is to sell them in markets that are not strategic for Nike, which points to Africa, where they would go for under 20 euros, with the club seeing this as a way to cut counterfeiting in African countries where the official shirt price is out of reach.",
  "It noted the investment would have been larger, but the Nike deal came in time to stop the rest of the planned production: the second and third kits, the kits of the other sections and all the material the professional teams need, from coats to training suits."
 ],
 "title_fr": "Barcelone veut vendre 140 000 maillots de sa propre marque en Afrique à moins de 20 euros",
 "summary_fr": "Mundo Deportivo rapporte que le Barça étudie un plan pour vendre 140 000 maillots de sa propre marque stockés depuis 2024, quand ses relations avec Nike étaient au plus bas, en les écoulant sur des marchés non stratégiques pour l'équipementier, surtout l'Afrique, à moins de 20 euros, afin de récupérer une partie d'un investissement de trois à quatre millions d'euros.",
 "body_fr": [
  "Mundo Deportivo rapporte que le Barça dispose d'un plan pour vendre 140 000 maillots de sa propre marque stockés depuis leur production en 2024, lorsque ses relations avec Nike étaient au plus mal et que le club avait annoncé vouloir rompre l'accord qui le liait à la firme américaine.",
  "Le journal précise que les autres équipementiers n'avaient pas le temps de lancer une gamme complète pour 2024-2025, si bien que le club a décidé de produire en privé le plus grand nombre de maillots possible, et qu'en novembre 2024, après une procédure judiciaire, le Barça et Nike se sont réconciliés et les maillots ne sont jamais sortis.",
  "Il ajoute que l'émission Tu Diràs de RAC1 a révélé le projet, et que la conception, la production et deux ans de stockage ont coûté entre trois et quatre millions d'euros, une somme jugée bien employée car elle a fait pression utilement sur Nike pour améliorer son offre, mais la décision est désormais de les mettre en vente pour en tirer un bénéfice.",
  "Selon le journal, le plan, encore à l'étude, consiste à les vendre sur des marchés non stratégiques pour Nike, ce qui désigne l'Afrique, où ils partiraient à moins de 20 euros, le club y voyant un moyen de réduire la contrefaçon dans des pays où le prix du maillot officiel est inabordable.",
  "Il note que l'investissement aurait été plus important, mais que l'accord avec Nike est arrivé à temps pour arrêter le reste de la production prévue : les deuxième et troisième maillots, ceux des autres sections et tout le matériel des équipes professionnelles, des manteaux aux survêtements."
 ],
 "title_arz": "برشلونة بيدرس بيع 140 ألف قميص من ماركته في أسواق أفريقيا بأقل من 20 يورو",
 "summary_arz": "«موندو ديبورتيفو» قالت إن برشلونة بيدرس خطة لبيع 140 ألف قميص من ماركته الخاصة اتخزنوا من 2024 في وقت كانت علاقته مع نايكي متوترة، وإن الخطة قايمة على بيعهم في أسواق مش استراتيجية للشركة الأميركية وأهمها أفريقيا بسعر أقل من 20 يورو، علشان يسترجع جزء من استثمار كلف بين تلاتة وأربعة مليون يورو.",
 "body_arz": [
  "«موندو ديبورتيفو» قالت إن برشلونة عنده خطة لبيع 140 ألف قميص من ماركته الخاصة كانوا متخزنين من إنتاجهم في 2024، وقت ما كانت علاقته مع نايكي في أسوأ حالاتها والنادي أعلن رغبته في فسخ الاتفاق اللي بيربطه بالشركة الأميركية.",
  "والصحيفة قالت إن شركات الملابس الرياضية التانية ما كانش عندها وقت تطلق خط كامل لموسم 2024-2025، فالنادي قرر ينتج أكبر عدد ممكن من القمصان بشكل خاص، وإنه في نوفمبر 2024 وبعد مسار قضائي برشلونة ونايكي اتصالحوا والقمصان دي ما شافتش النور.",
  "وزادت إن برنامج «تو ديراس» على إذاعة «راك 1» كشف المشروع، وإن تصميم القمصان وإنتاجها وتخزينها لسنتين كلف بين تلاتة وأربعة مليون يورو، وهي كلفة بيتقال إنها في محلها لأنها عملت ضغط ناجح على نايكي تحسّن عرضها، بس القرار دلوقتي هو عرضها للبيع علشان يحققوا شوية فايدة.",
  "وحسب الصحيفة، الخطة اللي لسه تحت الدراسة قايمة على بيعهم في أسواق مش استراتيجية لنايكي، وده معناه توجيه الهدف لأفريقيا وهناك هيتنبيعوا بأقل من 20 يورو، والنادي شايف في ده وسيلة تقلل التقليد في بلاد أفريقية صعب فيها الوصول لسعر القميص الرسمي.",
  "وأشارت إن الاستثمار كان هيكون أكبر، بس الاتفاق مع نايكي جه في الوقت المناسب علشان يوقف باقي الإنتاج المخطط: القميص التاني والتالت وقمصان باقي الأقسام وكل المواد اللي محتاجاها الفرق المحترفة من معاطف وأطقم تمرين."
 ],
 "title_ary": "برشلونة كيدرس يبيع 140 ألف قميص من ماركتو في أسواق أفريقيا بأقل من 20 يورو",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي برشلونة كيدرس خطة باش يبيع 140 ألف قميص من ماركتو الخاصة تخزنو من 2024 فوقتاش كانت علاقتو مع نايكي متوترة، وبلي الخطة قايمة على بيعهم فأسواق ماشي استراتيجية للشركة الأميركية وأهمها أفريقيا بثمن أقل من 20 يورو، باش يسترجع جزء من استثمار كلف بين ثلاثة وأربعة مليون يورو.",
 "body_ary": [
  "«موندو ديبورتيفو» قالت بلي برشلونة عندو خطة باش يبيع 140 ألف قميص من ماركتو الخاصة كانو متخزنين من إنتاجهم ف2024، فوقتاش كانت علاقتو مع نايكي فأصعب حالاتها والنادي علن رغبتو يفسخ الاتفاق اللي كيربطو بالشركة الأميركية.",
  "والجورنال قالت بلي شركات اللباس الرياضي الأخرى ما كانش عندها وقت باش تطلق خط كامل لموسم 2024-2025، فالنادي قرر ينتج أكبر عدد ممكن من القمصان بشكل خاص، وبلي فنونبر 2024 ومن بعد مسار قضائي برشلونة ونايكي تصالحو والقمصان ما شافتش النور.",
  "وزادت بلي برنامج «تو ديراس» على إذاعة «راك 1» كشف المشروع، وبلي تصميم القمصان وإنتاجها وتخزينها لجوج سنين كلف بين ثلاثة وأربعة مليون يورو، وهي كلفة كيتقال بلي كانت فمحلها حيت دارت ضغط ناجح على نايكي باش تحسن عرضها، ولكن القرار دابا هو يعرضوهم للبيع باش يحققو شي فايدة.",
  "وحسب الجورنال، الخطة اللي مازال تحت الدراسة قايمة على بيعهم فأسواق ماشي استراتيجية لنايكي، وهادشي كيعني توجيه الهدف لأفريقيا وهناك غادي يتنبيعو بأقل من 20 يورو، والنادي كيشوف فهادشي وسيلة باش ينقص التقليد فبلدان أفريقية صعيب فيها الوصول لثمن القميص الرسمي.",
  "وأشارت بلي الاستثمار كان غادي يكون أكبر، ولكن الاتفاق مع نايكي جا فالوقت المناسب باش يوقف باقي الإنتاج المخطط: القميص الثاني والتالت وقمصان باقي الأقسام وكل المواد اللي كتحتاجها الفرق المحترفة من معاطف وأطقم تمرين."
 ],
 "title_arq": "برشلونة يدرس يبيع 140 ألف قميص من ماركتو في أسواق أفريقيا بأقل من 20 يورو",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي برشلونة يدرس خطة باش يبيع 140 ألف قميص من ماركتو الخاصة تخزنو من 2024 في وقت كانت علاقتو مع نايكي متوترة، وبلي الخطة قايمة على بيعهم في أسواق ماشي استراتيجية للشركة الأميركية وأهمها أفريقيا بثمن أقل من 20 يورو، باش يسترجع جزء من استثمار كلف بين ثلاثة وأربعة مليون يورو.",
 "body_arq": [
  "«موندو ديبورتيفو» قالت بلي برشلونة عندو خطة باش يبيع 140 ألف قميص من ماركتو الخاصة كانو متخزنين من إنتاجهم في 2024، في وقت كانت علاقتو مع نايكي في أصعب حالاتها والنادي علن رغبتو يفسخ الاتفاق اللي يربطو بالشركة الأميركية.",
  "والجورنال قالت بلي شركات اللباس الرياضي الأخرى ما كانش عندها وقت باش تطلق خط كامل لموسم 2024-2025، فالنادي قرر ينتج أكبر عدد ممكن من القمصان بشكل خاص، وبلي في نوفمبر 2024 ومن بعد مسار قضائي برشلونة ونايكي تصالحو والقمصان ما شافتش النور.",
  "وزادت بلي برنامج «تو ديراس» على إذاعة «راك 1» كشف المشروع، وبلي تصميم القمصان وإنتاجها وتخزينها لزوج سنين كلف بين ثلاثة وأربعة مليون يورو، وهي كلفة يتقال بلي كانت في محلها حيت دارت ضغط ناجح على نايكي باش تحسن عرضها، ولكن القرار دابا هو يعرضوهم للبيع باش يحققو شي فايدة.",
  "وحسب الجورنال، الخطة اللي مازال تحت الدراسة قايمة على بيعهم في أسواق ماشي استراتيجية لنايكي، وهادشي يعطي توجيه الهدف لأفريقيا وهناك غادي يتنبيعو بأقل من 20 يورو، والنادي يشوف في هادشي وسيلة باش ينقص التقليد في بلدان أفريقية صعيب فيها الوصول لثمن القميص الرسمي.",
  "وأشارت بلي الاستثمار كان غادي يكون أكبر، ولكن الاتفاق مع نايكي جا في الوقت المناسب باش يوقف باقي الإنتاج المخطط: القميص الثاني والتالت وقمصان باقي الأقسام وكل المواد اللي تحتاجها الفرق المحترفة من معاطف وأطقم تمرين."
 ],
}

d['news'].insert(0, art)
d['photos']['cn399'] = {
 "src": "photos/cn399.jpg",
 "alt": "مدخل كامب نو مع لوحة تشير إلى متجر النادي، صورة توضيحية",
 "pos": "50% 50%",
 "who": "مدخل كامب نو مع لوحة تشير إلى متجر النادي (صورة توضيحية)",
 "who_en": "The Camp Nou entrance with a sign pointing to the club megastore (illustrative photo)",
 "who_fr": "L’entrée du Camp Nou avec un panneau indiquant la megastore du club (photo d’illustration)",
 "author": "Roxymatic",
 "author_en": "Roxymatic",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:NOU_CAMP.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
