import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "375",
 "category": "الإصابات",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T14:52:00Z",
 "photo": "cn375",
 "source": "بارسا يونيفرسال",
 "title": "برشلونة متفائل بمشاركة لامين يامال في ديربي إسبانيول في الثاني من يناير",
 "summary": "ذكر تقرير نقلًا عن صحيفة سبورت أن برشلونة يزداد تفاؤلًا بإمكان مشاركة لامين يامال في ديربي إسبانيول في الثاني من يناير، أول مباراة للفريق في 2027، وأن تعافيه من إصابة العضلة الخلفية للفخذ الأيمن يسير حسب الجدول، مع بدئه العمل الفردي على العشب دون أن يستأنف التدريب الجماعي بعد.",
 "body": [
  "يزداد تفاؤل برشلونة بإمكان مشاركة لامين يامال في ديربي كاتالونيا أمام إسبانيول في الثاني من يناير، أول مباراة للفريق في 2027، بحسب ما نشرته صحيفة سبورت ونقله موقع بارسا يونيفرسال.",
  "وأصيب يامال، 19 عامًا، في العضلة الخلفية للفخذ الأيمن خلال مباراة الدوري أمام أتلتيكو مدريد في الثاني من ديسمبر، إذ طلب التبديل في الدقيقة 62 بعد شعوره بعدم راحة في مؤخرة الفخذ الأيمن، وأرجع هانسي فليك التغيير في البداية إلى الإرهاق، قبل أن تؤكد الفحوصات في اليوم التالي إصابة خفيفة في العضلة ذات الرأسين الفخذية.",
  "وذكرت تقارير أن اللاعب لن يعود إلى التدريب الجماعي قبل عطلة الميلاد، وهو ما يجعل مباراة إسبانيول نقطة العودة المتوقعة له.",
  "ولم يستأنف يامال التدريب مع زملائه ولم يحصل بعد على الإذن الطبي، لكن النادي يعتقد أنه يسير في مسار التعافي المتوقع وأنه سيكون جاهزًا لمواجهة إسبانيول، بحسب التقرير.",
  "وبدأ اللاعب العمل الفردي على العشب، وكانت التمارين الأولى خفيفة عمدًا ليتيح ذلك للجهازين الطبي والبدني قياس إحساسه واستجابة العضلة المصابة، على أن يرتفع الحمل تدريجيًا بحسب تقدّمه.",
  "وينوي يامال مواصلة برنامج تدريب وتعافٍ خاص خلال عطلة الميلاد بدل قطع تحضيره، بهدف الوصول إلى الديربي في أفضل حال، مع بقاء القرار النهائي مرتبطًا بتعافيه لا بأهمية المباراة. وفي غيابه، منح فليك كريم أديمي دورًا أكبر، وقدّم الألماني بعضًا من أقوى مبارياته مع النادي."
 ],
 "title_en": "Barcelona optimistic Lamine Yamal will play the Espanyol derby on 2 January",
 "summary_en": "A report citing SPORT said Barcelona are increasingly optimistic that Lamine Yamal will be available for the Espanyol derby on 2 January, the team's first match of 2027, and that his recovery from a right hamstring injury is on schedule, with individual work on the pitch under way but no return to group training yet.",
 "body_en": [
  "Barcelona are increasingly optimistic that Lamine Yamal will be available for the Catalan derby against Espanyol on 2 January, the team's first match of 2027, according to SPORT, as relayed by Barca Universal.",
  "Yamal, 19, injured his right hamstring during the league match against Atletico Madrid on 2 December, asking to be replaced in the 62nd minute after feeling discomfort at the back of his right thigh, with Hansi Flick initially putting the change down to fatigue before examinations the next day confirmed a minor injury to the biceps femoris.",
  "Reports said the player would not return to group training before the Christmas break, which makes the Espanyol match his expected point of return.",
  "Yamal has not resumed training with his team-mates and has not yet received medical clearance, but the club believe he is following the expected recovery path and will be ready to face Espanyol, according to the report.",
  "The player has begun individual work on the pitch, with the first exercises deliberately light so the medical and fitness staff could assess his sensations and how the injured muscle responded, and his workload will rise gradually with his progress.",
  "Yamal intends to keep following a dedicated training and recovery programme during the Christmas holidays rather than interrupting his preparation, aiming to arrive at the derby in the best condition, with the final decision depending on his recovery rather than the importance of the match. In his absence, Flick has given Karim Adeyemi a bigger role, and the German has produced some of his strongest performances for the club."
 ],
 "title_fr": "Le Barça optimiste sur la présence de Lamine Yamal au derby contre l'Espanyol le 2 janvier",
 "summary_fr": "Un article citant SPORT indique que le Barça est de plus en plus optimiste quant à la disponibilité de Lamine Yamal pour le derby contre l'Espanyol le 2 janvier, premier match de l'équipe en 2027, et que sa récupération d'une blessure aux ischio-jambiers droits suit son cours, avec un travail individuel sur le terrain entamé mais sans retour au travail collectif.",
 "body_fr": [
  "Le Barça est de plus en plus optimiste quant à la disponibilité de Lamine Yamal pour le derby catalan contre l'Espanyol le 2 janvier, premier match de l'équipe en 2027, selon SPORT, relayé par Barca Universal.",
  "Yamal, 19 ans, s'est blessé aux ischio-jambiers droits lors du match de Liga contre l'Atlético de Madrid le 2 décembre, demandant son remplacement à la 62e minute après une gêne à l'arrière de la cuisse droite, Hansi Flick attribuant d'abord le changement à la fatigue avant que les examens du lendemain ne confirment une blessure légère au biceps fémoral.",
  "Des articles ont indiqué que le joueur ne reviendrait pas au travail collectif avant la trêve de Noël, ce qui fait du match contre l'Espanyol son point de retour attendu.",
  "Yamal n'a pas repris l'entraînement avec ses coéquipiers et n'a pas encore reçu le feu vert médical, mais le club estime qu'il suit le processus de récupération prévu et qu'il sera prêt pour affronter l'Espanyol, selon l'article.",
  "Le joueur a commencé un travail individuel sur la pelouse, les premiers exercices étant volontairement légers pour permettre au staff médical et physique d'évaluer ses sensations et la réaction du muscle touché, la charge devant augmenter progressivement selon ses progrès.",
  "Yamal compte poursuivre un programme dédié d'entraînement et de récupération pendant les fêtes plutôt que d'interrompre sa préparation, avec l'objectif d'arriver au derby dans les meilleures conditions, la décision finale dépendant de sa récupération et non de l'importance du match. En son absence, Flick a donné un rôle plus important à Karim Adeyemi, l'Allemand signant certaines de ses meilleures performances avec le club."
 ],
 "title_arz": "برشلونة متفائل بمشاركة لامين يامال في ديربي إسبانيول في 2 يناير",
 "summary_arz": "تقرير نقلًا عن سبورت قال إن برشلونة بقى متفائل أكتر بمشاركة لامين يامال في ديربي إسبانيول في 2 يناير، أول ماتش للفريق في 2027، وإن تعافيه من إصابة العضلة الخلفية للفخذ اليمين ماشي حسب الجدول، بعد ما بدأ شغل فردي على النجيلة من غير ما يرجع للتدريب الجماعي لسه.",
 "body_arz": [
  "برشلونة بقى متفائل أكتر بمشاركة لامين يامال في ديربي كاتالونيا قدام إسبانيول في 2 يناير، أول ماتش للفريق في 2027، زي ما نشرت سبورت ونقله موقع بارسا يونيفرسال.",
  "ويامال، 19 سنة، اتصاب في العضلة الخلفية للفخذ اليمين في ماتش الدوري قدام أتلتيكو مدريد في 2 ديسمبر، وطلب التبديل في الدقيقة 62 بعد ما حس بعدم راحة في ورا الفخذ اليمين، وهانسي فليك رجع التغيير في الأول للإرهاق، قبل ما الفحوصات تاني يوم تأكد إصابة خفيفة في العضلة ذات الرأسين الفخذية.",
  "وتقارير قالت إن اللاعب مش هيرجع للتدريب الجماعي قبل عطلة الكريسماس، وده بيخلي ماتش إسبانيول نقطة الرجوع المتوقعة ليه.",
  "ويامال ما استأنفش التدريب مع زمايله وما خدش إذن طبي لسه، بس النادي شايف إنه ماشي في مسار التعافي المتوقع وإنه هيكون جاهز لمواجهة إسبانيول، حسب التقرير.",
  "واللاعب بدأ شغل فردي على النجيلة، والتمارين الأولى كانت خفيفة بقصد عشان الجهاز الطبي والبدني يقيس إحساسه واستجابة العضلة المصابة، والحمل هيزيد بالتدريج حسب تقدمه.",
  "ويامال ناوي يكمل برنامج تدريب وتعافي خاص في عطلة الكريسماس بدل ما يقطع تحضيره، بهدف يوصل للديربي في أحسن حال، والقرار النهائي فاضل مرتبط بتعافيه مش بأهمية الماتش. وفي غيابه، فليك إدا كريم أديمي دور أكبر، والألماني قدّم بعض من أقوى ماتشاته مع النادي."
 ],
 "title_ary": "برشلونة متفائل بمشاركة لامين يامال فديربي إسبانيول ف2 يناير",
 "summary_ary": "تقرير نقلًا على سبورت قال بلي برشلونة كيزيد فالتفاؤل بخصوص مشاركة لامين يامال فديربي إسبانيول ف2 يناير، أول ماتش ديال الفريق ف2027، وبلي التعافي ديالو من إصابة العضلة الخلفية ديال الفخذ اليمين ماشي حسب الجدول، من بعد ما بدا خدمة فردية فالنجيلة بلا ما يرجع للتدريب الجماعي.",
 "body_ary": [
  "برشلونة كيزيد فالتفاؤل بخصوص مشاركة لامين يامال فديربي كاتالونيا قدام إسبانيول ف2 يناير، أول ماتش ديال الفريق ف2027، حسب ما نشرات سبورت ونقلو موقع بارسا يونيفرسال.",
  "ويامال، 19 عام، تصاب فالعضلة الخلفية ديال الفخذ اليمين فماتش الدوري قدام أتلتيكو مدريد ف2 دجنبر، وطلب التبديل فالدقيقة 62 من بعد ما حس بعدم الراحة فورا الفخذ اليمين، وهانسي فليك رجع التغيير فالأول للإرهاق، قبل ما الفحوصات تاني نهار تأكد إصابة خفيفة فالعضلة ذات الرأسين الفخذية.",
  "وتقارير قالت بلي اللاعب ما غاديش يرجع للتدريب الجماعي قبل عطلة الكريسماس، وهادشي كيخلي ماتش إسبانيول هو نقطة الرجوع المتوقعة ديالو.",
  "ويامال ما استأنفش التدريب مع صحابو وما خداش الإذن الطبي باقي، ولكن النادي كيشوف بلي ماشي فمسار التعافي المتوقع وبلي غادي يكون واجد لمواجهة إسبانيول، حسب التقرير.",
  "واللاعب بدا خدمة فردية فالنجيلة، والتمارين الأولى كانت خفيفة بقصد باش الطاقم الطبي والبدني يقيس الإحساس ديالو واستجابة العضلة المصابة، والحمل غادي يطلع بالتدريج حسب التقدم ديالو.",
  "ويامال ناوي يكمّل برنامج تدريب وتعافي خاص فالعطلة ديال الكريسماس بدل ما يقطع التحضير، بهدف يوصل للديربي فأحسن حال، والقرار النهائي باقي مرتبط بالتعافي ديالو ماش بأهمية الماتش. وفغيابو، فليك عطى لكريم أديمي دور أكبر، والألماني قدّم بعض من أقوى الماتشات ديالو مع النادي."
 ],
 "title_arq": "برشلونة متفائل بمشاركة لامين يامال في ديربي إسبانيول في 2 يناير",
 "summary_arq": "تقرير نقلًا على سبورت قال بلي برشلونة راه يتزايد في التفاؤل بخصوص مشاركة لامين يامال في ديربي إسبانيول في 2 يناير، أول ماتش تاع الفريق في 2027، وبلي التعافي تاعو من إصابة العضلة الخلفية تاع الفخذ اليمين ماشي حسب الجدول، من بعد ما بدا خدمة فردية في النجيلة بلا ما يرجع للتدريب الجماعي.",
 "body_arq": [
  "برشلونة راه يتزايد في التفاؤل بخصوص مشاركة لامين يامال في ديربي كاتالونيا قدام إسبانيول في 2 يناير، أول ماتش تاع الفريق في 2027، حسب ما نشرت سبورت ونقلو موقع بارسا يونيفرسال.",
  "ويامال، 19 سنة، تصاب في العضلة الخلفية تاع الفخذ اليمين في ماتش الدوري قدام أتلتيكو مدريد في 2 ديسمبر، وطلب التبديل في الدقيقة 62 من بعد ما حس بعدم الراحة في ورا الفخذ اليمين، وهانسي فليك رجع التغيير في الأول للإرهاق، قبل ما الفحوصات تاني نهار تأكد إصابة خفيفة في العضلة ذات الرأسين الفخذية.",
  "وتقارير قالت بلي اللاعب ما غاديش يرجع للتدريب الجماعي قبل عطلة الكريسماس، وهادشي يخلي ماتش إسبانيول هو نقطة الرجوع المتوقعة تاعو.",
  "ويامال ما استأنفش التدريب مع صحابو وما خداش الإذن الطبي لسه، بصح النادي يشوف بلي ماشي في مسار التعافي المتوقع وبلي غادي يكون واجد لمواجهة إسبانيول، حسب التقرير.",
  "واللاعب بدا خدمة فردية في النجيلة، والتمارين الأولى كانت خفيفة بقصد باش الطاقم الطبي والبدني يقيس الإحساس تاعو واستجابة العضلة المصابة، والحمل غادي يطلع بالتدريج حسب التقدم تاعو.",
  "ويامال ناوي يكمّل برنامج تدريب وتعافي خاص في عطلة الكريسماس بدل ما يقطع التحضير، بهدف يوصل للديربي في أحسن حال، والقرار النهائي باقي مرتبط بالتعافي تاعو ماش بأهمية الماتش. وفي غيابو، فليك عطى لكريم أديمي دور أكبر، والألماني قدّم بعض من أقوى الماتشات تاعو مع النادي."
 ],
}

d['news'].insert(0, art)
d['photos']['cn375'] = {
 "src": "photos/cn375.jpg",
 "alt": "لامين يامال مع منتخب إسبانيا في 2026",
 "pos": "50% 30%",
 "who": "لامين يامال مع منتخب إسبانيا في 2026",
 "who_en": "Lamine Yamal with Spain in 2026",
 "who_fr": "Lamine Yamal avec l'Espagne en 2026",
 "author": "Bryan Berlin, Wikimedia Commons",
 "author_en": "Bryan Berlin, Wikimedia Commons",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Lamine_Yamal_France_v_Spain_7.24.26-057.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
