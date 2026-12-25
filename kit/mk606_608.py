# -*- coding: utf-8 -*-
import json

def flat(s):
    out = {}
    for k in ("title", "summary", "body"):
        for lang in ("", "_en", "_fr", "_arz", "_ary", "_arq"):
            out[k + lang] = s[k][lang]
    for k, v in s.items():
        if k not in ("title", "summary", "body", "langs"):
            out[k] = v
    return out

# ---------------- 608 : Raphinha / Fermin ----------------
a608 = {
 "id": "608",
 "category": "الفريق",
 "date": "الجمعة 25 ديسمبر 2026",
 "source": "«بارسا يونيفرسال» نقلًا عن «موندو ديبورتيفو»",
 "photo": "s608",
 "photoMeta": {
  "key": "s608", "src": "photos/s608.jpg",
  "alt": "شاشات تعرض لحظات احتفالية داخل متحف كامب نو — صورة توضيحية",
  "pos": "50% 50%",
  "who": "شاشات تعرض لحظات احتفالية داخل متحف كامب نو — صورة توضيحية",
  "who_en": "Celebration footage on screens inside the Camp Nou museum - illustrative image",
  "who_fr": "Des images de celebration sur des ecrans du musee du Camp Nou - image d'illustration",
  "author": "Ank Kumar", "author_en": "Ank Kumar",
  "license": "CC BY-SA 4.0",
  "page": "https://commons.wikimedia.org/wiki/File:FC_Barcelona,_Camp_Nou_06.jpg"
 },
 "imgSrc": "/downloads/s608_c.jpg",
 "title": {
  "": "رافينيا: فيرمين لوبيز أكثر من فاجأني… واللاماسيا تدهش الجميع",
  "_en": "Raphinha: Fermin Lopez has surprised me most, and La Masia keeps impressing",
  "_fr": "Raphinha : Fermin Lopez m'a le plus surpris, et la Masia continue d'impressionner",
  "_arz": "رافينيا: فيرمين لوبيز أكتر واحد فاجأني… واللاماسيا بتدهش الكل",
  "_ary": "رافينيا: فيرمين لوبيز هو اللي فاجاني كثر… واللاماسيا مازال كتدهش الجميع",
  "_arq": "رافينيا: فيرمين لوبيز أكثر واحد فاجأني… واللاماسيا تدهش الجميع"
 },
 "summary": {
  "": "كشف رافينيا في مقابلة مع «موندو ديبورتيفو» أن فيرمين لوبيز هو زميله الأكثر إثارة لإعجابه هذا الموسم، مشيدًا بأرقامه وبتطور لاعبي اللاماسيا، بحسب ما نقلته «بارسا يونيفرسال».",
  "_en": "In an interview with Mundo Deportivo, Raphinha named Fermin Lopez as the teammate who has surprised him most this season and praised the club's La Masia talents, according to Barca Universal.",
  "_fr": "Dans un entretien a Mundo Deportivo, Raphinha a designe Fermin Lopez comme le coequipier qui l'a le plus surpris cette saison et a salue les jeunes de la Masia, selon Barca Universal.",
  "_arz": "رافينيا قال في مقابلة مع «موندو ديبورتيفو» إن فيرمين لوبيز هو الزميل اللي فاجأه أكتر الموسم ده، وأشاد بأرقامه وبتطور لاعيبة اللاماسيا، حسب ما نقلته «بارسا يونيفرسال».",
  "_ary": "رافينيا قال فمقابلة مع «موندو ديبورتيفو» بلي فيرمين لوبيز هو الزميل اللي فاجاه كثر هاد الموسم، وأشاد بالأرقام ديالو وبتطور لعابة اللاماسيا، حسب ما نقلاتو «بارسا يونيفرسال».",
  "_arq": "رافينيا قال في مقابلة مع «موندو ديبورتيفو» إن فيرمين لوبيز هو الزميل اللي فاجأه أكثر هذا الموسم، وأشاد بأرقامه وبتطور لاعيبة اللاماسيا، حسب ما نقلته «بارسا يونيفرسال»."
 },
 "body": {
  "": "أشاد قائد برشلونة رافينيا بزميله فيرمين لوبيز واصفًا إياه بأنه اللاعب الذي فاجأه أكتر من غيره هذا الموسم، في مقابلة مع «موندو ديبورتيفو» نقلتها «بارسا يونيفرسال».\n\nوقال البرازيلي (30 عامًا): «زميل فاجأني هذا العام؟ سأقول فيرمين. ليست مفاجأة بالمعنى الكامل، فمع وجودي معه كل يوم أعرف ما يقدر عليه داخل الملعب»، مضيفًا أنه يراه بثقة كبيرة انعكست على أدائه.\n\nوسجل فيرمين (23 عامًا) 12 هدفًا في 22 مباراة بكل المسابقات هذا الموسم، مع 8 تمريرات حاسمة، بحسب الأرقام التي أوردها التقرير.\n\nوبذلك بات فيرمين، إلى جانب رافينيا ولامين يامال، من أبرز مصادر الأهداف في تشكيلة هانسي فليك، وهو ما دفع القائد إلى وضعه في مقدمة اللاعبين الذين تطوروا هذا الموسم.\n\nوتناول رافينيا في المقابلة عددًا من زملائه في الفريق، وأشاد بمواهب اللاماسيا الصاعدة وبالمستوى الذي يقدمونه مع الفريق الأول، وفق «بارسا يونيفرسال».",
  "_en": "Barcelona captain Raphinha singled out Fermin Lopez as the teammate who has surprised him most this season, in an interview with Mundo Deportivo carried by Barca Universal.\n\nThe 30-year-old Brazilian said: \"A teammate who has surprised me this year? I would say Fermin. It is not that he has surprised me, because being with him every day I know what he can do on the pitch,\" adding that he sees a confidence in him that has shown in his performances.\n\nFermin, 23, has scored 12 goals in 22 games in all competitions this season, with eight assists, according to the figures in the report.\n\nThat has made him, alongside Raphinha and Lamine Yamal, one of the team's main sources of goals under Hansi Flick, and led the captain to place him at the front of the players who have grown this season.\n\nRaphinha also discussed several other teammates in the interview and praised the emerging La Masia talents and the level they are showing with the first team, according to Barca Universal.",
  "_fr": "Le capitaine du Barca Raphinha a designe Fermin Lopez comme le coequipier qui l'a le plus surpris cette saison, dans un entretien a Mundo Deportivo repris par Barca Universal.\n\nLe Bresilien de 30 ans a declare : \"Un coequipier qui m'a surpris cette annee ? Je dirais Fermin. Ce n'est pas qu'il m'a surpris, car en etant avec lui tous les jours je sais ce qu'il peut faire sur le terrain\", ajoutant qu'il lui voit une confiance qui s'est traduite dans ses performances.\n\nFermin, 23 ans, a marque 12 buts en 22 matches toutes competitions cette saison, avec huit passes decisives, selon les chiffres du rapport.\n\nCela fait de lui, aux cotes de Raphinha et Lamine Yamal, l'une des principales sources de buts de l'equipe sous Hansi Flick, ce qui a pousse le capitaine a le placer en tete des joueurs qui ont progresse cette saison.\n\nRaphinha a aussi evoque plusieurs autres coequipiers et salue les jeunes de la Masia et le niveau qu'ils affichent avec l'equipe premiere, selon Barca Universal.",
  "_arz": "قائد برشلونة رافينيا أشاد بزميله فيرمين لوبيز ووصفه إنه اللاعب اللي فاجأه أكتر من غيره الموسم ده، في مقابلة مع «موندو ديبورتيفو» نقلتها «بارسا يونيفرسال».\n\nوالبرازيلي (30 سنة) قال: «زميل فاجأني السنة دي؟ هقول فيرمين. مش مفاجأة بالمعنى الكامل، لأني معاه كل يوم وعارف هو يقدر يعمل إيه في الملعب»، وضاف إنه شايف فيه ثقة كبيرة بانت في أدائه.\n\nوفيرمين (23 سنة) سجل 12 هدف في 22 ماتش بكل المسابقات الموسم ده، مع 8 تمريرات حاسمة، حسب الأرقام اللي جت في التقرير.\n\nوكده بقى فيرمين، مع رافينيا ولامين يامال، من أهم مصادر الأهداف في تشكيلة هانسي فليك، وده اللي خلّى القائد يحطه في مقدمة اللاعيبة اللي اتطوروا الموسم ده.\n\nورافينيا اتكلم في المقابلة عن كذا زميل في الفريق، وأشاد بمواهب اللاماسيا الصاعدة وبالمستوى اللي بيقدموه مع الفريق الأول، حسب «بارسا يونيفرسال».",
  "_ary": "الكابيتان ديال برشلونة رافينيا أشاد بالزميل ديالو فيرمين لوبيز ووصفو بلي هو اللاعب اللي فاجاه كتر من غيرو هاد الموسم، فمقابلة مع «موندو ديبورتيفو» نقلاتها «بارسا يونيفرسال».\n\nوالبرازيلي (30 عام) قال: «زميل فاجاني هاد العام؟ غنقول فيرمين. ماشي مفاجأة بالمعنى الكامل، حيت وأنا معاه كل نهار عارف شنو كيقدر يدير فالتيران»، وزاد بلي كيشوف فيه ثقة كبيرة بانات فالأداء ديالو.\n\nوفيرمين (23 عام) سجل 12 هدف ف22 ماتش فجميع المسابقات هاد الموسم، مع 8 تمريرات حاسمة، حسب الأرقام اللي جايبها التقرير.\n\nوهادشي خلا فيرمين، مع رافينيا ولامين يامال، من أهم مصادر الأهداف فالتشكيلة ديال هانسي فليك، وهو اللي دفع الكابيتان يحطو فمقدمة اللعابة اللي تطورو هاد الموسم.\n\nورافينيا هضر فالمقابلة على بزاف من الزملاء ديالو، وأشاد بمواهب اللاماسيا الصاعدة وبالمستوى اللي كيقدمو مع الفريق الأول، حسب «بارسا يونيفرسال».",
  "_arq": "قائد برشلونة رافينيا أشاد بزميله فيرمين لوبيز ووصفه إنه اللاعب اللي فاجأه أكتر من غيره هذا الموسم، في مقابلة مع «موندو ديبورتيفو» نقلتها «بارسا يونيفرسال».\n\nوالبرازيلي (30 سنة) قال: «زميل فاجأني هذا العام؟ أقول فيرمين. مش مفاجأة بالمعنى الكامل، لأني معاه كل يوم وأعرف هو يقدر يعمل إيه في الملعب»، وأضاف إنه يشوف فيه ثقة كبيرة بانت في أدائه.\n\nوفيرمين (23 سنة) سجل 12 هدف في 22 مباراة بكل المسابقات هذا الموسم، مع 8 تمريرات حاسمة، حسب الأرقام اللي جاءت في التقرير.\n\nوكذا بقى فيرمين، مع رافينيا ولامين يامال، من أهم مصادر الأهداف في تشكيلة هانسي فليك، وهذا اللي خلّى القائد يحطه في مقدمة اللاعيبة اللي تطوروا هذا الموسم.\n\nورافينيا تكلم في المقابلة عن كذا زميل في الفريق، وأشاد بمواهب اللاماسيا الصاعدة وبالمستوى اللي يقدموه مع الفريق الأول، حسب «بارسا يونيفرسال»."
 }
}

# ---------------- 607 : Eric Garcia ----------------
a607 = {
 "id": "607",
 "category": "الفريق",
 "date": "الجمعة 25 ديسمبر 2026",
 "source": "«بارسا يونيفرسال» نقلًا عن «ماركا»",
 "photo": "s607",
 "photoMeta": {
  "key": "s607", "src": "photos/s607.jpg",
  "alt": "جماهير برشلونة تدخل بوابات كامب نو — صورة توضيحية",
  "pos": "50% 50%",
  "who": "جماهير برشلونة تدخل بوابات كامب نو — صورة توضيحية",
  "who_en": "Barcelona fans entering the Camp Nou gates - illustrative image",
  "who_fr": "Des supporters du Barca entrant par les portes du Camp Nou - image d'illustration",
  "author": "Ank Kumar", "author_en": "Ank Kumar",
  "license": "CC BY-SA 4.0",
  "page": "https://commons.wikimedia.org/wiki/File:FC_Barcelona-_Camp_Nou_on_a_matchday_(Ank_Kumar)_01.jpg"
 },
 "imgSrc": "/downloads/s607_c.jpg",
 "title": {
  "": "إريك غارسيا: عام استثنائي… وما زالت أمامنا أهداف كثيرة",
  "_en": "Eric Garcia: a spectacular year, and there are still many goals to achieve",
  "_fr": "Eric Garcia : une annee spectaculaire, et il reste encore beaucoup d'objectifs",
  "_arz": "إريك غارسيا: سنة استثنائية… ولسه قدامنا أهداف كتير",
  "_ary": "إريك غارسيا: عام استثنائي… ومازال قدامنا أهداف بزاف",
  "_arq": "إريك غارسيا: سنة استثنائية… ولسه قدامنا أهداف كثيرة"
 },
 "summary": {
  "": "وصف إريك غارسيا عام 2026 بأنه من أكثر أعوام مسيرته خصوصية بعد لقب الليغا وكأس السوبر مع برشلونة وكأس العالم مع إسبانيا، وأكد في تصريحات لـ«ماركا» نقلتها «بارسا يونيفرسال» أن الفريق ما زال أمامه أهداف كثيرة.",
  "_en": "Eric Garcia called 2026 one of the most special years of his career after La Liga and the Spanish Super Cup with Barcelona and the World Cup with Spain, telling MARCA, via Barca Universal, that the team still has many goals ahead.",
  "_fr": "Eric Garcia a qualifie 2026 d'une des annees les plus particulieres de sa carriere apres la Liga et la Supercoupe avec le Barca et le Mondial avec l'Espagne, assurant a MARCA, via Barca Universal, que l'equipe a encore beaucoup d'objectifs.",
  "_arz": "إريك غارسيا وصف سنة 2026 إنها من أكتر سنين مسيرته خصوصية بعد لقب الليغا وكأس السوبر مع برشلونة وكأس العالم مع إسبانيا، وأكد في تصريحات لـ«ماركا» نقلتها «بارسا يونيفرسال» إن الفريق لسه قدامه أهداف كتير.",
  "_ary": "إريك غارسيا وصف عام 2026 بلي هو من كتر الأعوام خصوصية فالمسيرة ديالو بعد لقب الليغا وكأس السوبر مع برشلونة وكأس العالم مع إسبانيا، وأكد فتصريحات لـ«ماركا» نقلاتها «بارسا يونيفرسال» بلي الفريق مازال قدامو أهداف بزاف.",
  "_arq": "إريك غارسيا وصف سنة 2026 إنها من أكثر سنين مسيرته خصوصية بعد لقب الليغا وكأس السوبر مع برشلونة وكأس العالم مع إسبانيا، وأكد في تصريحات لـ«ماركا» نقلتها «بارسا يونيفرسال» إن الفريق لسه قدامه أهداف كثيرة."
 },
 "body": {
  "": "قال إريك غارسيا إن عام 2026 كان «استثنائيًا» و«من أكتر الأعوام خصوصية» في مسيرته، بعد أن تُوّج مع برشلونة بلقب الليغا وكأس السوبر الإسباني، ثم فاز مع منتخب إسبانيا بكأس العالم، في تصريحات لـ«ماركا» نقلتها «بارسا يونيفرسال».\n\nوأضاف المدافع (25 عامًا): «مع برشلونة حققنا أشياء كبيرة، وما زلنا نكبر كفريق»، في إشارة إلى تطور المجموعة تحت قيادة هانسي فليك.\n\nوبعد عودته من المونديال، صوّت اللاعبون لاختيار إريك ضمن مجموعة قادة الفريق هذا الموسم، إلى جانب رافينيا وبيدري وفرينكي دي يونغ ولامين يامال.\n\nوثبّت إريك نفسه في التشكيلة الأساسية مع فليك، سواء في مركز الظهير الأيمن أو قلب الدفاع، ولعب في بعض المباريات كلاعب وسط مدافع، وهو ما جعله موضع إشادة الجهاز الفني باحترافيته وانضباطه واستعداده للعب في أي مركز.\n\nوختم اللاعب بأن الطموح لم يتوقف عند ما تحقق: «ما زالت أمامنا أهداف كثيرة»، بحسب ما أوردته «بارسا يونيفرسال».",
  "_en": "Eric Garcia said 2026 was a \"spectacular\" year and one of the most special of his career, after winning La Liga and the Spanish Super Cup with Barcelona and then the World Cup with Spain, in remarks to MARCA carried by Barca Universal.\n\nThe 25-year-old defender added: \"With Barca we have achieved great things; we continue to grow as a team,\" pointing to the squad's progress under Hansi Flick.\n\nAfter returning from the World Cup, he was voted into the club's captain group for this season, alongside Raphinha, Pedri, Frenkie de Jong and Lamine Yamal.\n\nEric has nailed down a starting place under Flick, at right-back or centre-back, and has even filled in as a defensive midfielder, earning praise from the staff for his professionalism, discipline and willingness to play anywhere.\n\nThe player closed by saying the ambition has not stopped at what has been won: \"There are still many goals to achieve,\" according to Barca Universal.",
  "_fr": "Eric Garcia a declare que 2026 avait ete une annee \"spectaculaire\" et l'une des plus particulieres de sa carriere, apres la Liga et la Supercoupe avec le Barca puis le Mondial avec l'Espagne, dans des propos a MARCA repris par Barca Universal.\n\nLe defenseur de 25 ans a ajoute : \"Avec le Barca, nous avons accompli de grandes choses ; nous continuons de grandir en equipe\", soulignant la progression du groupe sous Hansi Flick.\n\nApres son retour du Mondial, il a ete elu dans le groupe des capitaines pour cette saison, aux cotes de Raphinha, Pedri, Frenkie de Jong et Lamine Yamal.\n\nEric s'est impose comme titulaire sous Flick, au poste de lateral droit ou de defenseur central, et a meme depanne comme milieu defensif, ce qui lui a valu les eloges du staff pour son professionnalisme, sa discipline et sa disponibilite.\n\nLe joueur a conclu en disant que l'ambition ne s'arretait pas aux titres conquis : \"Il reste encore beaucoup d'objectifs a atteindre\", selon Barca Universal.",
  "_arz": "إريك غارسيا قال إن سنة 2026 كانت «استثنائية» و«من أكتر السنين خصوصية» في مسيرته، بعد ما خد لقب الليغا وكأس السوبر الإسباني مع برشلونة، وبعدها كأس العالم مع منتخب إسبانيا، في تصريحات لـ«ماركا» نقلتها «بارسا يونيفرسال».\n\nوالمدافع (25 سنة) ضاف: «مع برشلونة عملنا حاجات كبيرة، ولسه بنكبر كفريق»، في إشارة لتطور المجموعة تحت قيادة هانسي فليك.\n\nوبعد رجوعه من المونديال، اللاعيبة صوّتوا لإريك عشان يبقى في مجموعة قادة الفريق الموسم ده، مع رافينيا وبيدري وفرينكي دي يونغ ولامين يامال.\n\nوإريك ثبّت نفسه في التشكيلة الأساسية مع فليك، سواء ظهير أيمن أو قلب دفاع، ولعب في كذا ماتش كلاعب وسط مدافع، وده خلّى الجهاز الفني يشيد باحترافيته وانضباطه واستعداده يلعب في أي مركز.\n\nواللاعب ختم إن الطموح ما وقفش عند اللي اتحقق: «لسه قدامنا أهداف كتير»، حسب ما جابته «بارسا يونيفرسال».",
  "_ary": "إريك غارسيا قال بلي عام 2026 كان «استثنائي» و«من كتر الأعوام خصوصية» فالمسيرة ديالو، بعد ما خدا لقب الليغا وكأس السوبر الإسباني مع برشلونة، ومن بعد كأس العالم مع منتخب إسبانيا، فتصريحات لـ«ماركا» نقلاتها «بارسا يونيفرسال».\n\nوالمدافع (25 عام) زاد: «مع برشلونة دّرنا حوايج كبار، ومازال كنكبرو كفريق»، فإشارة لتطور المجموعة تحت قيادة هانسي فليك.\n\nومن بعد ما رجع من المونديال، اللعابة صوتو باش إريك يكون فمجموعة الكباتن هاد الموسم، مع رافينيا وبيدري وفرينكي دي يونغ ولامين يامال.\n\nوإريك ثبّت راسو فالتشكيلة الأساسية مع فليك، إما ظهير أيمن ولا قلب دفاع، ولعب فشي ماتشات كلاعب وسط مدافع، وهادشي خلا الطاقم التقني يشيد باحترافيتو وانضباطو واستعدادو يلعب فأي مركز.\n\nواللاعب ختم بلي الطموح ما وقفش عند اللي تحقق: «مازال قدامنا أهداف بزاف»، حسب ما جابت «بارسا يونيفرسال».",
  "_arq": "إريك غارسيا قال إن سنة 2026 كانت «استثنائية» و«من أكثر السنين خصوصية» في مسيرته، بعد ما خد لقب الليغا وكأس السوبر الإسباني مع برشلونة، وبعدها كأس العالم مع منتخب إسبانيا، في تصريحات لـ«ماركا» نقلتها «بارسا يونيفرسال».\n\nوالمدافع (25 سنة) أضاف: «مع برشلونة عملنا حاجات كبيرة، ولسه بنكبر كفريق»، في إشارة لتطور المجموعة تحت قيادة هانسي فليك.\n\nوبعد رجوعه من المونديال، اللاعيبة صوّتوا لإريك عشان يبقى في مجموعة قادة الفريق هذا الموسم، مع رافينيا وبيدري وفرينكي دي يونغ ولامين يامال.\n\nوإريك ثبّت نفسه في التشكيلة الأساسية مع فليك، سواء ظهير أيمن أو قلب دفاع، ولعب في كذا مباراة كلاعب وسط مدافع، وهذا خلّى الجهاز الفني يشيد باحترافيته وانضباطه واستعداده يلعب في أي مركز.\n\nواللاعب ختم إن الطموح ما وقفش عند اللي اتحقق: «لسه قدامنا أهداف كثيرة»، حسب ما جابته «بارسا يونيفرسال»."
 }
}

# ---------------- 606 : Roma deny Hamza ----------------
a606 = {
 "id": "606",
 "category": "انتقالات",
 "date": "الجمعة 25 ديسمبر 2026",
 "source": "«روما بريس» نقلًا عن «العربية» و«كايرو 24»",
 "photo": "s606",
 "photoMeta": {
  "key": "s606", "src": "photos/s606.jpg",
  "alt": "واجهة ملعب كامب نو في يوم مباراة — صورة توضيحية",
  "pos": "50% 50%",
  "who": "واجهة ملعب كامب نو في يوم مباراة — صورة توضيحية",
  "who_en": "The Camp Nou facade on a matchday - illustrative image",
  "who_fr": "La facade du Camp Nou un jour de match - image d'illustration",
  "author": "Ank Kumar", "author_en": "Ank Kumar",
  "license": "CC BY-SA 4.0",
  "page": "https://commons.wikimedia.org/wiki/File:FC_Barcelona-_Camp_Nou_on_a_matchday_(Ank_Kumar)_06.jpg"
 },
 "imgSrc": "/downloads/s606_c.jpg",
 "title": {
  "": "روما تنفي اهتمامها بحمزة عبد الكريم: التقارير غير صحيحة",
  "_en": "Roma deny interest in Hamza Abdelkarim: the reports are not true",
  "_fr": "Rome dement tout interet pour Hamza Abdelkarim : ces informations sont fausses",
  "_arz": "روما بتنفي اهتمامها بحمزة عبد الكريم: التقارير مش صحيحة",
  "_ary": "روما كتنفي الاهتمام ديالها بحمزة عبد الكريم: التقارير ماشي صحيحة",
  "_arq": "روما تنفي اهتمامها بحمزة عبد الكريم: التقارير مش صحيحة"
 },
 "summary": {
  "": "نفى المدير الرياضي لروما طوني داميكو تقارير ربطت النادي الإيطالي بحمزة عبد الكريم، مؤكدًا في تصريحات لـ«العربية» و«كايرو 24» أن هذه التقارير غير صحيحة، بحسب ما نقلته «روما بريس».",
  "_en": "Roma sporting director Tony D'Amico denied reports linking the Italian club with Hamza Abdelkarim, telling Al Arabiya and Cairo24 that the reports are not true, according to RomaPress.",
  "_fr": "Le directeur sportif de la Roma Tony D'Amico a dementi les informations liant le club italien a Hamza Abdelkarim, assurant a Al Arabiya et Cairo24 qu'elles sont fausses, selon RomaPress.",
  "_arz": "المدير الرياضي بتاع روما طوني داميكو نفى تقارير ربطت النادي الإيطالي بحمزة عبد الكريم، وأكد في تصريحات لـ«العربية» و«كايرو 24» إن التقارير دي مش صحيحة، حسب ما نقلته «روما بريس».",
  "_ary": "المدير الرياضي ديال روما طوني داميكو نفي التقارير اللي ربطات النادي الإيطالي بحمزة عبد الكريم، وأكد فتصريحات لـ«العربية» و«كايرو 24» بلي هاد التقارير ماشي صحيحة، حسب ما نقلاتو «روما بريس».",
  "_arq": "المدير الرياضي بتاع روما طوني داميكو نفى تقارير ربطت النادي الإيطالي بحمزة عبد الكريم، وأكد في تصريحات لـ«العربية» و«كايرو 24» إن التقارير دي مش صحيحة، حسب ما نقلته «روما بريس»."
 },
 "body": {
  "": "نفى المدير الرياضي لنادي روما طوني داميكو اهتمام النادي الإيطالي بحمزة عبد الكريم، مهاجم برشلونة الشاب، في تصريحات نقلتها «روما بريس» عن «العربية» وموقع «كايرو 24».\n\nوقال داميكو ردًا على سؤال عن الأنباء المتداولة: «هذه التقارير غير صحيحة»، وجاء رده لـ«كايرو 24» أكثر وضوحًا: «غير صحيح أننا مهتمون بالتعاقد مع حمزة عبد الكريم».\n\nوكان اسم اللاعب قد ظهر في الأيام الأخيرة ضمن الأسماء التي رُبطت بالنادي الإيطالي، مع حديث عن دراسة التعاقد معه على سبيل الإعارة مع خيار الشراء في سوق الانتقالات الشتوية.\n\nوتأتي هذه الأنباء في وقت ينتظر فيه حمزة عبد الكريم حسم مستقبله، بعد تقارير تحدثت عن رغبته في الانتقال إلى أياكس، بحسب ما نشرته «سبورت».\n\nولم يصدر عن برشلونة أي موقف رسمي بشأن اللاعب، ويبقى ملفه مفتوحًا مع اقتراب فتح سوق الانتقالات في يناير.",
  "_en": "Roma sporting director Tony D'Amico denied the Italian club's interest in Hamza Abdelkarim, Barcelona's young forward, in comments carried by RomaPress from Al Arabiya and Cairo24.\n\nAsked about the speculation, D'Amico said: \"These reports are not true,\" and his answer to Cairo24 was even more explicit: \"It is not true that we are interested in signing Hamza Abdelkarim.\"\n\nThe player's name had surfaced in recent days among those linked with the Italian club, with talk of a possible loan with an option to buy in the winter window.\n\nThe denial comes as Abdelkarim waits on his future, after reports said he wants a move to Ajax, according to SPORT.\n\nBarcelona have made no official statement on the player, and his file stays open with the January window approaching.",
  "_fr": "Le directeur sportif de la Roma Tony D'Amico a dementi l'interet du club italien pour Hamza Abdelkarim, jeune attaquant du Barca, dans des propos rapportes par RomaPress depuis Al Arabiya et Cairo24.\n\nInterroge sur les rumeurs, D'Amico a declare : \"Ces informations sont fausses\", et sa reponse a Cairo24 a ete plus nette encore : \"Il est faux que nous voulions recruter Hamza Abdelkarim.\"\n\nLe nom du joueur etait apparu ces derniers jours parmi ceux associes au club italien, avec des evocations d'un pret avec option d'achat lors du mercato d'hiver.\n\nCe dementi intervient alors qu'Abdelkarim attend de connaitre son avenir, apres des informations faisant etat de son envie de rejoindre l'Ajax, selon SPORT.\n\nLe Barca n'a fait aucune declaration officielle sur le joueur, et son dossier reste ouvert a l'approche de l'ouverture du mercato de janvier.",
  "_arz": "المدير الرياضي بتاع روما طوني داميكو نفى اهتمام النادي الإيطالي بحمزة عبد الكريم، مهاجم برشلونة الشاب، في تصريحات نقلتها «روما بريس» عن «العربية» وموقع «كايرو 24».\n\nوداميكو قال ردًا على سؤال عن الأخبار المتداولة: «التقارير دي مش صحيحة»، وكان رده لـ«كايرو 24» أوضح: «مش صحيح إننا مهتمين بالتعاقد مع حمزة عبد الكريم».\n\nواسم اللاعب كان ظهر في الأيام اللي فاتت ضمن الأسماء اللي اتربطت بالنادي الإيطالي، مع كلام عن دراسة التعاقد معاه على سبيل الإعارة مع خيار الشراء في سوق الانتقالات الشتوية.\n\nوالأخبار دي جاية في وقت حمزة عبد الكريم مستني فيه حسم مستقبله، بعد تقارير اتكلمت عن رغبته في الانتقال لأياكس، حسب ما نشرته «سبورت».\n\nومفيش أي موقف رسمي من برشلونة بخصوص اللاعب، وملفه لسه مفتوح مع قرب فتح سوق الانتقالات في يناير.",
  "_ary": "المدير الرياضي ديال روما طوني داميكو نفي الاهتمام ديال النادي الإيطالي بحمزة عبد الكريم، المهاجم الشاب ديال برشلونة، فتصريحات نقلاتها «روما بريس» من «العربية» وموقع «كايرو 24».\n\nوداميكو قال ملي تسول على الأخبار اللي كاينة: «هاد التقارير ماشي صحيحة»، وجوابو لـ«كايرو 24» كان أوضح: «ماشي صحيح بلي حنا مهتمين نتعاقدو مع حمزة عبد الكريم».\n\nوسمية اللاعب كانت بانت فالأيام اللي فاتو ضمن الأسماء اللي تربطات بالنادي الإيطالي، مع الهضرة على دراسة التعاقد معاه على سبيل الإعارة مع خيار الشراء فالسوق الشتوية.\n\nوهاد النفي جا فحين حمزة عبد الكريم كيتسنى يتحدد المستقبل ديالو، بعد تقارير هضرات على الرغبة ديالو يمشي لأياكس، حسب ما نشراتو «سبورت».\n\nوماكاينش شي موقف رسمي من برشلونة على اللاعب، والملف ديالو مازال مفتوح مع قرب فتح السوق فيناير.",
  "_arq": "المدير الرياضي بتاع روما طوني داميكو نفى اهتمام النادي الإيطالي بحمزة عبد الكريم، مهاجم برشلونة الشاب، في تصريحات نقلتها «روما بريس» عن «العربية» وموقع «كايرو 24».\n\nوداميكو قال ردًا على سؤال عن الأخبار المتداولة: «التقارير دي مش صحيحة»، وكان رده لـ«كايرو 24» أوضح: «مش صحيح إننا مهتمين بالتعاقد معاه».\n\nواسم اللاعب كان ظهر في الأيام اللي فاتت ضمن الأسماء اللي اتربطت بالنادي الإيطالي، مع كلام عن دراسة التعاقد معاه على سبيل الإعارة مع خيار الشراء في سوق الانتقالات الشتوية.\n\nوالأخبار دي جاية في وقت حمزة عبد الكريم مستني فيه حسم مستقبله، بعد تقارير اتكلمت عن رغبته في الانتقال لأياكس، حسب ما نشرته «سبورت».\n\nومفيش أي موقف رسمي من برشلونة بخصوص اللاعب، وملفه لسه مفتوح مع قرب فتح سوق الانتقالات في يناير."
 }
}

for a in (a608, a607, a606):
    a['langs'] = ["", "_en", "_fr", "_arz", "_ary", "_arq"]
    open('kit/art%s.json' % a['id'], 'w', encoding='utf-8').write(json.dumps(a, ensure_ascii=False, indent=1))
print('wrote 608, 607, 606')
