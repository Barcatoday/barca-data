import datetime,json,shutil
from pathlib import Path
p=Path('content.json'); d=json.loads(p.read_text()); now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# ---------------- 446: Patri renewal ----------------
a446={'id':'446','category':'الفريق','date':'السبت 19 ديسمبر 2026','at':now,'photo':'cn446','source':'«موندو ديبورتيفو»'}
v446={
'':('«موندو ديبورتيفو»: تجديد عقد باتري غيخارو مع برشلونة بات قريبًا',
'أفادت «موندو ديبورتيفو» بأن قائدة برشلونة باتري غيخارو (28 عامًا) باتت قريبة جدًا من تجديد عقدها الذي ينتهي في 30 يونيو 2027، بعد اتفاق مبدئي أعلنته «سبورت» وأكّدته الصحيفة.',
'ينتهي عقد باتري غيخارو مع برشلونة في 30 يونيو 2027، لكن اللاعبة البالغة 28 عامًا كانت قد قالت في تصريحات سابقة إن جمهور النادي يمكن أن يطمئن إلى استمرارها، وأفادت «سبورت» صباح السبت بوجود مبدأ اتفاق على توقيع عقد جديد، وهو ما أكّدت «موندو ديبورتيفو» صحته من مصادرها.',
'وتُعدّ غيخارو لاعبة أساسية في تشكيلة المدرب بيري روميو، وإحدى القيادات الكبيرة في غرفة ملابس ما زالت متعطشة للألقاب، وقد حملت هذا الموسم شارة القائد الأولى خلفًا لأليكسيا بوتياس، وكان واضحًا داخل النادي أن تجديد عقدها ضرورة لتبقى ركيزة في مشروع حامل لقب دوري أبطال أوروبا.',
'ويتبقى الآن إنهاء التفاصيل الأخيرة للاتفاق كي يُعلن التجديد رسميًا، وهو إجراء قد يحدث في الأيام القليلة المقبلة، إذ تقوم الفكرة على ضمان استمرارها على المدى الطويل مع تحسين في شروط عقدها يوازي مكانتها في مشروع النادي.',
'ووصلت غيخارو إلى برشلونة في السابعة عشرة من عمرها وتدرّجت حتى صارت واحدة من أفضل لاعبات تاريخ النادي، ولها سجل ألقاب لافت يتقدّمه أربعة ألقاب في دوري أبطال أوروبا وسبعة ألقاب في الدوري، وحضورها مرجع للشابات الصاعدات في النادي، وكان تجديدها منتظرًا بشدة ويبدو الآن مسألة وقت فقط.'),
'_en':('Mundo Deportivo: Patri Guijarro\u2019s renewal at Barcelona is close',
'Mundo Deportivo reports that Barcelona captain Patri Guijarro, 28, is very close to renewing the contract that expires on 30 June 2027, after a principle of agreement reported by SPORT and confirmed by the newspaper.',
'Patri Guijarro\u2019s Barcelona contract runs until 30 June 2027, but the 28-year-old had said in recent comments that the club\u2019s supporters could be calm about her staying, and SPORT reported on Saturday morning that a principle of agreement was in place on a new deal, which Mundo Deportivo has confirmed with its own sources.',
'Guijarro is a fundamental player in Pere Romeu\u2019s side and one of the great leaders of a dressing room still hungry for titles; she took the first captaincy this season in succession to Alexia Putellas, and it was clear inside the club that renewing her was necessary for her to remain a cornerstone of the project of the reigning Champions League winners.',
'The final details of the agreement now need to be closed so the renewal can be announced officially, a step that could come in the next few days, with the aim of securing her long-term continuity and an improved contract in line with her importance to the club\u2019s project.',
'Guijarro arrived at Barcelona at 17 and progressed to become one of the best players in the club\u2019s history, with a remarkable trophy list headed by four Champions Leagues and seven league titles, and her presence is a reference for the young players coming through, making her renewal much awaited and now apparently only a matter of time.'),
'_fr':('Mundo Deportivo : la prolongation de Patri Guijarro au Barça est proche',
'Mundo Deportivo indique que la capitaine du Barça Patri Guijarro, 28 ans, est très proche de prolonger le contrat qui expire le 30 juin 2027, après un accord de principe annoncé par SPORT et confirmé par le quotidien.',
'Le contrat de Patri Guijarro avec le Barça court jusqu\u2019au 30 juin 2027, mais la joueuse de 28 ans avait déclaré récemment que les supporters du club pouvaient être tranquilles quant à sa continuité, et SPORT a rapporté samedi matin qu\u2019un accord de principe existait pour un nouveau contrat, ce que Mundo Deportivo a confirmé auprès de ses propres sources.',
'Guijarro est une joueuse fondamentale dans l\u2019équipe de Pere Romeu et l\u2019un des grands leaders d\u2019un vestiaire encore affamé de titres ; elle a hérité cette saison du premier brassard de capitaine après Alexia Putellas, et il était clair au club que sa prolongation était nécessaire pour qu\u2019elle reste une pierre angulaire du projet du tenant de la Ligue des champions.',
'Il reste désormais à régler les derniers détails de l\u2019accord pour annoncer officiellement la prolongation, une étape qui pourrait intervenir dans les prochains jours, avec l\u2019objectif d\u2019assurer sa continuité à long terme et une amélioration contractuelle à la hauteur de son importance dans le projet.',
'Guijarro est arrivée au Barça à 17 ans et a progressé jusqu\u2019à devenir l\u2019une des meilleures joueuses de l\u2019histoire du club, avec un palmarès remarquable dominé par quatre Ligues des champions et sept titres de championnat, et sa présence est une référence pour les jeunes qui émergent, ce qui rendait sa prolongation très attendue et désormais apparemment une simple question de temps.'),
'_arz':('«موندو ديبورتيفو»: تجديد عقد باتري غيخارو مع برشلونة بقى قريب',
'«موندو ديبورتيفو» قالت إن قائدة برشلونة باتري غيخارو (28 سنة) بقت قريبة جدًا من تجديد عقدها اللي بينتهي في 30 يونيو 2027، بعد اتفاق مبدئي أعلنت عنه «سبورت» وأكدته الصحيفة.',
'عقد باتري غيخارو مع برشلونة بينتهي في 30 يونيو 2027، بس اللاعبة اللي عندها 28 سنة كانت قالت قبل كده إن جمهور النادي يقدر يطمن على استمرارها، و«سبورت» قالت صباح السبت إن فيه مبدأ اتفاق على توقيع عقد جديد، وده اللي «موندو ديبورتيفو» أكدته من مصادرها.',
'وغيخارو لاعبة أساسية في تشكيلة المدرب بيري روميو، وواحدة من القيادات الكبيرة في غرفة ملابس لسه عطشانة للألقاب، وحملت الموسم ده شارة القائد الأولى بعد أليكسيا بوتياس، وكان واضح جوه النادي إن تجديد عقدها ضرورة عشان تفضل ركيزة في مشروع حامل لقب دوري أبطال أوروبا.',
'وفاضل دلوقتي إنهاء التفاصيل الأخيرة للاتفاق عشان التجديد يتعلن رسميًا، وده إجراء ممكن يحصل في الأيام اللي جاية، والفكرة إنهم يضمنوا استمرارها على المدى الطويل مع تحسين في شروط عقدها على قد مكانتها في مشروع النادي.',
'وغيخارو وصلت برشلونة وعندها 17 سنة وكبرت لحد ما بقت واحدة من أحسن لاعبات تاريخ النادي، وعندها سجل ألقاب جامد على راسه أربع دوري أبطال وسبع دوري، وحضورها مرجع للشابات الصاعدات في النادي، وتجديدها كان مستنيينه بشدة وباين دلوقتي إنه مسألة وقت بس.'),
'_ary':('«موندو ديبورتيفو»: تجديد عقد باتري غيخارو مع برشلونة قرب',
'«موندو ديبورتيفو» قالت بلي قائدة برشلونة باتري غيخارو (28 عام) ولات قريبة بزاف من تجديد العقد ديالها اللي كيسالي في 30 يونيو 2027، من بعد اتفاق مبدئي علنات عليه «سبورت» وأكداتو الجريدة.',
'عقد باتري غيخارو مع برشلونة كيسالي في 30 يونيو 2027، ولكن اللاعبة اللي عندها 28 عام كانت قالت من قبل بلي جمهور النادي يقدر يطمن على الاستمرارية ديالها، و«سبورت» قالت صباح السبت بلي كاين مبدأ اتفاق على توقيع عقد جديد، وهو اللي «موندو ديبورتيفو» أكداتو من المصادر ديالها.',
'وغيخارو لاعبة أساسية فالتشكيلة ديال المدرب بيري روميو، وواحدة من القيادات الكبار فغرفة الملابس اللي مازال عندها العطش للألقاب، وحملات هاد الموسم شارة القائد الأولى من بعد أليكسيا بوتياس، وكان واضح داخل النادي بلي تجديد العقد ديالها ضرورة باش تبقى ركيزة فمشروع حامل لقب دوري أبطال أوروبا.',
'ودابا باقي يتحسمو التفاصيل الأخيرة ديال الاتفاق باش يتعلن التجديد بشكل رسمي، وهو إجراء يقدر يوقع فالأيام الجاية، والفكرة هي ضمان الاستمرارية ديالها على المدى الطويل مع تحسين فشروط العقد على قد المكانة ديالها فالمشروع.',
'وغيخارو وصلات لبرشلونة فعمر 17 عام وتقدمات حتى ولات واحدة من أحسن لاعبات تاريخ النادي، وعندها سجل ألقاب كبير على راسو أربع دوري أبطال وسبع دوري، والحضور ديالها مرجع للشابات اللي كيطلعو فالنادي، وتجديدها كان منتظر بزاف ودابا باين بلي هو غير مسألة وقت.'),
'_arq':('«موندو ديبورتيفو»: تجديد عقد باتري غيخارو مع برشلونة قرب',
'«موندو ديبورتيفو» قالت بلي قائدة برشلونة باتري غيخارو (28 سنة) ولات قريبة بزاف من تجديد العقد تاعها اللي يسالي في 30 يونيو 2027، من بعد اتفاق مبدئي علنات عليه «سبورت» وأكداتو الجريدة.',
'عقد باتري غيخارو مع برشلونة يسالي في 30 يونيو 2027، بصح اللاعبة اللي عندها 28 سنة كانت قالت من قبل بلي جمهور النادي يقدر يطمن على الاستمرارية تاعها، و«سبورت» قالت صباح السبت بلي كاين مبدأ اتفاق على توقيع عقد جديد، وهو اللي «موندو ديبورتيفو» أكداتو من المصادر تاعها.',
'وغيخارو لاعبة أساسية في التشكيلة تاع المدرب بيري روميو، وواحدة من القيادات الكبار في غرفة الملابس اللي مازال عندها العطش للألقاب، وحملات هاد الموسم شارة القائد الأولى من بعد أليكسيا بوتياس، وكان واضح داخل النادي بلي تجديد العقد تاعها ضرورة باش تبقى ركيزة في مشروع حامل لقب دوري أبطال أوروبا.',
'ودابا باقي يتحسمو التفاصيل الأخيرة تاع الاتفاق باش يتعلن التجديد بشكل رسمي، وهو إجراء يقدر يوقع في الأيام الجاية، والفكرة هي ضمان الاستمرارية تاعها على المدى الطويل مع تحسين في شروط العقد على قد المكانة تاعها في المشروع.',
'وغيخارو وصلات لبرشلونة في عمر 17 سنة وتقدمات حتى ولات واحدة من أحسن لاعبات تاريخ النادي، وعندها سجل ألقاب كبير على راسو أربع دوري أبطال وسبع دوري، والحضور تاعها مرجع للشابات اللي يطلعو في النادي، وتجديدها كان منتظر بزاف ودابا باين بلي هو غير مسألة وقت.')}
for s,(title,summary,*body) in v446.items(): a446.update({'title'+s:title,'summary'+s:summary,'body'+s:body})

# ---------------- 447: Livakovic agent denial ----------------
a447={'id':'447','category':'انتقالات (إشاعة)','date':'السبت 19 ديسمبر 2026','at':now,'photo':'cn447','source':'«موندو ديبورتيفو»'}
v447={
'':('«موندو ديبورتيفو»: وكيل ليفاكوفيتش ينفي أن يكون حارسه يفكر في الرحيل عن برشلونة',
'نفى أندي بارا، وكيل دومينيك ليفاكوفيتش، لـ«موندو ديبورتيفو» أن يكون الحارس الكرواتي يفكر في مغادرة برشلونة في يناير، وقال إنه «سعيد جدًا» في النادي وإن ما نُشر في كرواتيا غير صحيح.',
'سارع أندي بارا، وكيل دومينيك ليفاكوفيتش (31 عامًا)، إلى الرد على ما تردد في كرواتيا عن وضع حارسه في برشلونة، بعدما نشرت عدة وسائل إعلام كرواتية السبت أن ليفاكوفيتش يفكر في مغادرة النادي الكتالوني في يناير المقبل بسبب قلة الفرص، وأن غيابه عن مباراة الكأس الأولى في سرقسطة كان القطرة التي أفاضت صبره.',
'غير أن وكيل الحارس نفى لـ«موندو ديبورتيفو» أن يكون لاعبه يفكر في تغيير الأجواء، وقال: «هذا غير صحيح تمامًا. دومينيك سعيد جدًا بوجوده في أفضل نادٍ في العالم وليس لديه أي خطة للرحيل عن برشلونة».',
'وأضاف بارا: «ليفاكوفيتش منزعج جدًا من هذه المعلومات لأنها غير صحيحة. هو وعائلته سعيدان جدًا في برشلونة وفي المدينة، وفكرة الرحيل لا تخطر لهما على بال»، مشيرًا إلى أن حارسه «يعمل من أجل اللحظة التي تأتي فيها الفرصة، وينتظر دوره، ويعرف أنه ينافس واحدًا من أفضل حراس المرمى في العالم».',
'وكان ليفاكوفيتش قد وصل في الصيف من فنربخشة ووقّع لأربعة مواسم حتى يونيو 2030، لكنه لم يخض حتى الآن سوى الدقائق التسعين التي لعبها أمام إشبيلية في ملعب سانشيز بيزخوان، وهو ما جعل تقارير بلاده تربط اسمه بسوق الشتاء قبل أن ينفيها وكيله.'),
'_en':('Mundo Deportivo: Livakovic\u2019s agent denies the goalkeeper is thinking of leaving Barcelona',
'Dominik Livakovic\u2019s agent Andy Bara has denied to Mundo Deportivo that the Croatian goalkeeper is thinking of leaving Barcelona in January, saying he is "very happy" at the club and that what was published in Croatia is untrue.',
'Andy Bara, agent of Dominik Livakovic, 31, moved quickly to respond to reports in Croatia about his client\u2019s situation at Barcelona, after several Croatian outlets published on Saturday that Livakovic was considering leaving the Catalan club in January because of a lack of opportunities, and that his absence from the first Copa del Rey match in Zaragoza had been the last straw.',
'But the goalkeeper\u2019s representative denied to Mundo Deportivo that his player is thinking of a change of scenery, saying: "It is completely untrue. Dominik is very happy to be at the best club in the world and has no plan to leave Barcelona."',
'Bara added: "Livakovic is very upset by this information because it is not true. He and his family are very happy at Barcelona and in the city, and the idea of leaving does not cross their minds," noting that his goalkeeper "works for the moment the opportunity comes, is waiting for his turn, and knows he is competing with one of the best goalkeepers in the world."',
'Livakovic arrived in the summer from Fenerbahce and signed for four seasons until June 2030, but so far he has played only the 90 minutes he featured against Sevilla at the Sanchez Pizjuan, which led reports in his country to link him with the winter market before his agent denied them.'),
'_fr':('Mundo Deportivo : l\u2019agent de Livakovic dément que le gardien pense à partir du Barça',
'Andy Bara, l\u2019agent de Dominik Livakovic, a démenti auprès de Mundo Deportivo que le gardien croate pense à quitter le Barça en janvier, assurant qu\u2019il est « très heureux » au club et que ce qui a été publié en Croatie est faux.',
'Andy Bara, agent de Dominik Livakovic, 31 ans, s\u2019est empressé de réagir aux informations parues en Croatie sur la situation de son gardien au Barça, après que plusieurs médias croates ont publié samedi que Livakovic envisageait de quitter le club catalan en janvier faute de temps de jeu, et que son absence lors du premier match de Coupe à Saragosse avait été la goutte d\u2019eau.',
'Le représentant du gardien a toutefois démenti auprès de Mundo Deportivo que son joueur envisage un changement d\u2019air : « C\u2019est totalement faux. Dominik est très heureux d\u2019être au meilleur club du monde et n\u2019a aucun projet de quitter le Barça. »',
'Bara a ajouté : « Livakovic est très contrarié par ces informations parce qu\u2019elles sont fausses. Lui et sa famille sont très heureux au Barça et à Barcelone, et l\u2019idée de partir ne leur traverse pas l\u2019esprit », soulignant que son gardien « travaille pour le moment où l\u2019opportunité arrivera, attend son tour et sait qu\u2019il est en concurrence avec l\u2019un des meilleurs gardiens du monde ».',
'Livakovic est arrivé cet été en provenance de Fenerbahçe et a signé pour quatre saisons jusqu\u2019en juin 2030, mais il n\u2019a disputé jusqu\u2019ici que les 90 minutes jouées contre Séville au Sanchez Pizjuan, ce qui a conduit les médias de son pays à le lier au marché hivernal avant que son agent ne démente.'),
'_arz':('«موندو ديبورتيفو»: وكيل ليفاكوفيتش بينفي إن حارسه بيفكر يمشي من برشلونة',
'أندي بارا، وكيل دومينيك ليفاكوفيتش، نفى لـ«موندو ديبورتيفو» إن الحارس الكرواتي بيفكر يمشي من برشلونة في يناير، وقال إنه «سعيد جدًا» في النادي وإن اللي اتنشر في كرواتيا مش صحيح.',
'أندي بارا، وكيل دومينيك ليفاكوفيتش (31 سنة)، طلع بسرعة يرد على اللي اتقال في كرواتيا عن وضع حارسه في برشلونة، بعد ما كذا وسيلة إعلام كرواتية نشرت السبت إن ليفاكوفيتش بيفكر يمشي من النادي الكتالوني في يناير بسبب قلة الفرص، وإن غيابه عن ماتش الكأس الأول في سرقسطة كان القطرة اللي فاضت صبره.',
'بس وكيل الحارس نفى لـ«موندو ديبورتيفو» إن لاعبه بيفكر يغير الأجواء، وقال: «ده مش صحيح خالص. دومينيك سعيد جدًا إنه في أحسن نادي في العالم ومعندوش أي خطة يمشي من برشلونة».',
'وبارا ضاف: «ليفاكوفيتش متضايق جدًا من المعلومات دي عشان مش صحيحة. هو وعيلته سعداء جدًا في برشلونة وفي المدينة، وفكرة الرحيل مش بتيجي على بالهم»، ولفت إن حارسه «بيشتغل عشان اللحظة اللي تيجي فيها الفرصة، ومستني دوره، وعارف إنه بينافس واحد من أحسن حراس المرمى في العالم».',
'وليفاكوفيتش كان وصل في الصيف من فنربخشة ووقّع لأربع مواسم لحد يونيو 2030، بس لحد دلوقتي ملعبش غير التسعين دقيقة اللي لعبهم قدام إشبيلية في سانشيز بيزخوان، وده اللي خلّى تقارير بلده تربط اسمه بسوق الشتا قبل ما وكيله ينفيها.'),
'_ary':('«موندو ديبورتيفو»: وكيل ليفاكوفيتش كينفي بلي الحارس ديالو كيفكر يخرج من برشلونة',
'أندي بارا، وكيل دومينيك ليفاكوفيتش، نفى لـ«موندو ديبورتيفو» بلي الحارس الكرواتي كيفكر يخرج من برشلونة فيناير، وقال بلي «سعيد بزاف» فالنادي وبلي اللي تنشر فكرواتيا ماشي صحيح.',
'أندي بارا، وكيل دومينيك ليفاكوفيتش (31 عام)، تْحرّك بسرعة باش يرد على اللي تنشر فكرواتيا على وضع الحارس ديالو فبرشلونة، من بعد ما بزاف من وسائل الإعلام الكرواتية نشرات السبت بلي ليفاكوفيتش كيفكر يخرج من النادي الكتالوني فيناير بسبب قلة الفرص، وبلي الغياب ديالو فماتش الكأس الأول فسرقسطة كان القطرة اللي فاضت الصبر ديالو.',
'ولكن وكيل الحارس نفى لـ«موندو ديبورتيفو» بلي اللاعب ديالو كيفكر يبدل الجو، وقال: «هاد الشي ماشي صحيح بالمرة. دومينيك سعيد بزاف بلي كاين فأحسن نادي فالدنيا ومعندوش حتى خطة باش يخرج من برشلونة».',
'وبارا زاد: «ليفاكوفيتش متضايق بزاف من هاد المعلومات حيتاش ماشي صحيحة. هو وعايلتو سعداء بزاف فبرشلونة وفالمدينة، وفكرة الخروج ما كتخطرش ليهم على البال»، وأشار بلي الحارس ديالو «كيخدم باش يجي النهار اللي تجي فيه الفرصة، وكيتسنى الدور ديالو، وكيعرف بلي كيتنافس مع واحد من أحسن حراس المرمى فالدنيا».',
'وليفاكوفيتش كان وصل فالصيف من فنربخشة ووقّع لأربع مواسم حتى يونيو 2030، ولكن حتى دابا ما لعبش غير التسعين دقيقة اللي لعبهم قدام إشبيلية فسانشيز بيزخوان، وهو اللي خلا التقارير ديال بلادو تربط السمية ديالو بسوق الشتا قبل ما ينفيها الوكيل ديالو.'),
'_arq':('«موندو ديبورتيفو»: وكيل ليفاكوفيتش ينفي بلي الحارس تاعو كيفكر يخرج من برشلونة',
'أندي بارا، وكيل دومينيك ليفاكوفيتش، نفى لـ«موندو ديبورتيفو» بلي الحارس الكرواتي كيفكر يخرج من برشلونة في يناير، وقال بلي «سعيد بزاف» في النادي وبلي اللي تنشر في كرواتيا ماشي صحيح.',
'أندي بارا، وكيل دومينيك ليفاكوفيتش (31 سنة)، تحرّك بسرعة باش يرد على اللي تنشر في كرواتيا على وضع الحارس تاعو في برشلونة، من بعد ما بزاف من وسائل الإعلام الكرواتية نشرات السبت بلي ليفاكوفيتش كيفكر يخرج من النادي الكتالوني في يناير بسبب قلة الفرص، وبلي الغياب تاعو في ماتش الكأس الأول في سرقسطة كان القطرة اللي فاضت الصبر تاعو.',
'بصح وكيل الحارس نفى لـ«موندو ديبورتيفو» بلي اللاعب تاعو كيفكر يبدل الجو، وقال: «هاد الشي ماشي صحيح بالمرة. دومينيك سعيد بزاف بلي كاين في أحسن نادي في الدنيا ومعندوش حتى خطة باش يخرج من برشلونة».',
'وبارا زاد: «ليفاكوفيتش متضايق بزاف من هاد المعلومات حيتاش ماشي صحيحة. هو وعايلتو سعداء بزاف في برشلونة وفي المدينة، وفكرة الخروج ما تخطرش ليهم على البال»، وأشار بلي الحارس تاعو «يخدم باش يجي النهار اللي تجي فيه الفرصة، ويتسنى الدور تاعو، ويعرف بلي يتنافس مع واحد من أحسن حراس المرمى في الدنيا».',
'وليفاكوفيتش كان وصل في الصيف من فنربخشة ووقّع لأربع مواسم حتى يونيو 2030، بصح حتى دابا ما لعبش غير التسعين دقيقة اللي لعبهم قدام إشبيلية في سانشيز بيزخوان، وهو اللي خلا التقارير تاع بلادو تربط السمية تاعو بسوق الشتا قبل ما ينفيها الوكيل تاعو.')}
for s,(title,summary,*body) in v447.items(): a447.update({'title'+s:title,'summary'+s:summary,'body'+s:body})

p446='https://commons.wikimedia.org/wiki/File:FCB_v_Real_Sociedad_-_DSC_1507_(51262753583).jpg'
p447='https://commons.wikimedia.org/wiki/File:Croatia_Starting_XI_Croatia_v_Portugal_2_July_2026-060.jpg'
assert all(str(n['id']) not in ('446','447') for n in d['news'])
assert all(x.get('page') not in (p446,p447) for x in d['photos'].values())

shutil.copyfile('/tmp/cn446.jpg','photos/cn446.jpg')
d['photos']['cn446']={'src':'photos/cn446.jpg','alt':'لاعبات برشلونة النسائي في مباراة أمام ريال سوسييداد','pos':'50% 50%','who':'مشهد من مباراة برشلونة النسائي أمام ريال سوسييداد في الدوري الإسباني عام 2021 (صورة أرشيفية)','who_en':'A Barcelona Femeni league match against Real Sociedad in 2021 (archive photo)','who_fr':'Un match du Barça Femeni contre la Real Sociedad en Liga en 2021 (photo d\u2019archive)','author':'Giovanni Batista Rodriguez','author_en':'Giovanni Batista Rodriguez','license':'CC BY-SA 2.0','page':p446}
shutil.copyfile('/tmp/cn447.jpg','photos/cn447.jpg')
d['photos']['cn447']={'src':'photos/cn447.jpg','alt':'منتخب كرواتيا قبل مباراته أمام البرتغال في 2 يوليو 2026','pos':'50% 50%','who':'منتخب كرواتيا قبل مباراته أمام البرتغال في 2 يوليو 2026 (صورة أرشيفية)','who_en':'Croatia before their match against Portugal on 2 July 2026 (archive photo)','who_fr':'La Croatie avant son match contre le Portugal le 2 juillet 2026 (photo d\u2019archive)','author':'Bryan Berlin','author_en':'Bryan Berlin','license':'CC BY-SA 4.0','page':p447}

d['news'].insert(0,a446)
d['news'].insert(0,a447)
d['updatedAt']=now
p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
print('ok', [n['id'] for n in d['news'][0:3]])
