import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "386",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-17T22:01:48Z",
 "photo": "cn386",
 "source": "موندو ديبورتيفو",
 "title": "برشلونة: لابورتا في عشاء عيد الميلاد: «فخورون بكم ونريد المزيد»",
 "summary": "ذكرت «موندو ديبورتيفو» أن رئيس برشلونة خوان لابورتا وجّه في عشاء عيد الميلاد في بالاو بلوغرانا رسالة طموحة إلى هانزي فليك وديكو واللاعبين، قال فيها «نحب أن نفوز ونحن نلعب جيدًا... لكننا نريد المزيد»، وأشاد بعمل جميع أقسام النادي وبأن البارسلونية استعادت فخر الانتماء.",
 "body": [
  "وجّه رئيس برشلونة خوان لابورتا رسالة طموحة إلى الجهاز الفني واللاعبين في العشاء التقليدي لعيد الميلاد في بالاو بلوغرانا، بحسب ما ذكرته «موندو ديبورتيفو».",
  "وقال لابورتا في كلمته، التي كان يستمع إليها هانزي فليك وديكو واللاعبون: «نحب أن نفوز ونحن نلعب جيدًا. لكن هانزي، ديكو، الجهاز الفني... نريد المزيد. وأقولها لكم باسم هذه العائلة البارسلونية. إنها رغبة، لأننا نرى أن لديكم الإرادة لمواصلة صناعة التاريخ».",
  "وأضاف: «البارسا شعور يُشارَك لأنه يوجد فريق أول يأسر القلوب. المدربون واللاعبون يمثلون قيم البارسلونية في طريقة المنافسة والفوز».",
  "وأشار إلى أنه شكر جميع الفرق المحترفة وإلى برشلونة أتلتيك وإلى لا ماسيا «التي تُنشئ أشخاصًا يفهمون ما هو برشلونة وما يمثله»، وطلب تصفيقًا للاعبين رجالًا ونساءً على التزامهم في التدريبات والمباريات.",
  "وقال إن «البارسلونية سعيدة، وقد أعدنا الفخر بأن تكون من برشلونة»، وإن النادي يسير «في الطريق الصحيح» رياضيًا واقتصاديًا ومؤسسيًا، مع إقراره بأن الطريق ما زال طويلًا.",
  "وفي إشارة ضمنية إلى الانتقادات القادمة من ريال مدريد، قال لابورتا إن برشلونة يحاول أن يسير «في طريق الأخلاق» وأن يفعل الأشياء بشكل صحيح وبإحساس بالمسؤولية وبتربية، وإن «آخرين لا يستطيعون قول ذلك بنفس القناعة»، بحسب ما قرأته الصحيفة.",
  "ومازح الرئيس بأن بعض اللاعبين الجدد، ومنهم غوردون وأدييمي ورودري، قالوا إنهم يريدون الصعود لإلقاء كلمة."
 ],
 "title_en": "Barcelona: Laporta at the Christmas dinner - 'we are proud of you and we want more'",
 "summary_en": "Mundo Deportivo reported that Barcelona president Joan Laporta gave an ambitious message to Hansi Flick, Deco and the players at the club's Christmas dinner at the Palau Blaugrana, telling them 'we like to win playing well... but we want more', and praised every part of the club, saying Barcelona fans have their pride back.",
 "body_en": [
  "Barcelona president Joan Laporta gave an ambitious message to the coaching staff and players at the club's traditional Christmas dinner at the Palau Blaugrana, according to Mundo Deportivo.",
  "With Hansi Flick, Deco and the players listening, Laporta said: 'We like to win playing well. But Hansi, Deco, the staff... we want more. And I say it on behalf of this Barcelona family. It is a wish, because we see you have the will to keep making history.'",
  "He added: 'Barça is a feeling that is shared because there is a first team that wins hearts. The coaches and the players represent the values of barcelonismo in the way they compete and win.'",
  "He thanked every professional team, Barça Atlètic and La Masia, 'which shapes people who understand what Barça is and what it represents', and asked for a round of applause for the players, men and women, for their commitment in training and matches.",
  "He said Barcelona fans are happy and that 'we have given back the pride of being from Barça', that the club is on the right path sporting, economic and institutional terms, while accepting there is still a long way to go.",
  "In an implicit reference to criticism coming from Real Madrid, the newspaper read Laporta as saying Barcelona try to stay 'on the path of ethics' and to act properly, responsibly and with good manners, and that 'others cannot say that with the same conviction'.",
  "The president joked that some of the new players, among them Gordon, Adeyemi and Rodri, had said they wanted to come up and speak."
 ],
 "title_fr": "Barcelone : Laporta au dîner de Noël — « nous sommes fiers de vous et nous voulons plus »",
 "summary_fr": "Mundo Deportivo rapporte que le président du Barça, Joan Laporta, a adressé un message ambitieux à Hansi Flick, Deco et aux joueurs lors du dîner de Noël au Palau Blaugrana, leur disant « nous aimons gagner en jouant bien... mais nous voulons plus », et a salué le travail de toutes les sections du club, estimant que les Catalans ont retrouvé leur fierté.",
 "body_fr": [
  "Le président du Barça, Joan Laporta, a adressé un message ambitieux à l'encadrement et aux joueurs lors du dîner de Noël traditionnel du club au Palau Blaugrana, selon Mundo Deportivo.",
  "Devant Hansi Flick, Deco et les joueurs, Laporta a déclaré : « Nous aimons gagner en jouant bien. Mais Hansi, Deco, le staff... nous voulons plus. Et je le dis au nom de cette famille barcelonaise. C'est un souhait, parce que nous voyons que vous avez la volonté de continuer à écrire l'histoire. »",
  "Il a ajouté : « Le Barça est un sentiment qui se partage parce qu'il y a une équipe première qui séduit. Les entraîneurs et les joueurs représentent les valeurs du barcelonisme dans la manière de rivaliser et de gagner. »",
  "Il a remercié toutes les équipes professionnelles, le Barça Atlètic et La Masia, « qui forme des personnes qui comprennent ce qu'est le Barça et ce qu'il représente », et a demandé un applaudissement pour les joueurs, hommes et femmes, pour leur engagement à l'entraînement et en match.",
  "Il a affirmé que les supporteurs sont heureux et que « nous avons rendu la fierté d'être du Barça », que le club est sur la bonne voie sur les plans sportif, économique et institutionnel, tout en reconnaissant qu'il reste un long chemin à parcourir.",
  "Dans une allusion implicite aux critiques venues du Real Madrid, le journal a lu chez Laporta l'idée que le Barça tente de rester « sur le chemin de l'éthique » et d'agir correctement, avec sens des responsabilités et éducation, et que « d'autres ne peuvent pas le dire avec autant de conviction ».",
  "Le président a plaisanté sur le fait que certains des nouveaux joueurs, dont Gordon, Adeyemi et Rodri, avaient dit vouloir monter sur scène pour parler."
 ],
 "title_arz": "برشلونة: لابورتا في عشاء الكريسماس: «إحنا فخورين بيكم وعايزين أكتر»",
 "summary_arz": "«موندو ديبورتيفو» قالت إن رئيس برشلونة خوان لابورتا قال في عشاء الكريسماس في بالاو بلوغرانا رسالة طموحة لهانزي فليك وديكو واللاعيبة، وقال ليهم «إحنا بنحب نفوز وإحنا بنلعب حلو... بس عايزين أكتر»، وشكر كل أقسام النادي وقال إن جمهور برشلونة رجعله الفخر بفريقه.",
 "body_arz": [
  "رئيس برشلونة خوان لابورتا قال رسالة طموحة للجهاز الفني واللاعيبة في العشاء التقليدي للكريسماس في بالاو بلوغرانا، حسب ما قالت «موندو ديبورتيفو».",
  "وأمام هانزي فليك وديكو واللاعيبة، لابورتا قال: «إحنا بنحب نفوز وإحنا بنلعب حلو. بس هانزي، ديكو، الجهاز الفني... عايزين أكتر. وبقولها باسم عيلة البارسلونية دي. دي أمنية، لأننا شايفين إن عندكم الإرادة إنكم تفضلوا تعملوا تاريخ».",
  "وزاد: «البارسا إحساس بيتشارك لأن فيه فريق أول بياخد القلوب. المدربين واللاعيبة بيمثلوا قيم البارسلونية في طريقة المنافسة والفوز».",
  "وشكر كل الفرق المحترفة وبرشلونة أتلتيك ولا ماسيا «اللي بتبني ناس فاهمة يعني إيه برشلونة وبيعمل إيه»، وطلب تصفيقة للاعيبة رجالة ونساء على التزامهم في التمرين والماتشات.",
  "وقال إن جمهور برشلونة مبسوط وإن «إحنا رجّعنا الفخر إنك تكون من برشلونة»، وإن النادي ماشي «في الطريق الصح» رياضيًا واقتصاديًا ومؤسسيًا، مع إنه اعترف إن الطريق لسه طويل.",
  "وفي إشارة ضمنية للانتقادات اللي جاية من ريال مدريد، الصحيفة فهمت إن لابورتا بيقول إن برشلونة بيحاول يمشي «في طريق الأخلاق» ويعمل الحاجات صح وبإحساس بالمسؤولية وبتربية، وإن «ناس تانية مش قادرة تقول كده بنفس القناعة».",
  "والرئيس هزار إن بعض اللاعيبة الجداد، ومنهم غوردون وأدييمي ورودري، قالوا إنهم عايزين يطلعوا يتكلموا."
 ],
 "title_ary": "برشلونة: لابورتا فعشاء عيد الميلاد: «حنا فخورين بيكم وباغيين أكثر»",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي رئيس برشلونة خوان لابورتا قال فعشاء عيد الميلاد فبالاو بلوغرانا رسالة طموحة لهانزي فليك وديكو واللاعبين، وقال ليهم «حنا كنحبو نفوزو وكنلعبو مزيان... ولكن باغيين أكثر»، وشكر كل الأقسام ديال النادي وقال بلي الجمهور رجع ليه الفخر بفريقو.",
 "body_ary": [
  "رئيس برشلونة خوان لابورتا قال رسالة طموحة للجهاز التقني واللاعبين فعشاء عيد الميلاد التقليدي فبالاو بلوغرانا، حسب ما قالت «موندو ديبورتيفو».",
  "وأمام هانزي فليك وديكو واللاعبين، لابورتا قال: «حنا كنحبو نفوزو وكنلعبو مزيان. ولكن هانزي، ديكو، الجهاز التقني... باغيين أكثر. وكنقولها باسم هاد العائلة البارسلونية. هادي أمنية، حيت كنشوفو بلي عندكم الإرادة باش تبقاو تصنعو التاريخ».",
  "وزاد: «البارسا إحساس كيتشارك حيت كاين فريق أول كياخد القلوب. المدربين واللاعبين كيمثلو قيم البارسلونية فطريقة المنافسة والفوز».",
  "وشكر كل الفرق المحترفة وبرشلونة أتلتيك ولا ماسيا «اللي كتبني ناس فاهمين شنو هو برشلونة وشنو كيمثل»، وطلب تصفيقة للاعبين رجال ونساء على التزامهم فالتمرين والماتشات.",
  "وقال بلي جمهور برشلونة فرحان وبلي «حنا رجعنا الفخر باش تكون من برشلونة»، وبلي النادي ماشي «فالطريق الصحيح» رياضيا واقتصاديا ومؤسسيا، مع اعترافو بلي الطريق مازال طويل.",
  "وفإشارة ضمنية للانتقادات اللي جاية من ريال مدريد، الجورنال فهم من لابورتا بلي برشلونة كيحاول يمشي «فطريق الأخلاق» ويكون صح وبإحساس بالمسؤولية وبتربية، وبلي «ناس آخرين ما يقدروش يقولو هادشي بنفس القناعة».",
  "والرئيس هزار بلي بعض اللاعبين الجدد، منهم غوردون وأدييمي ورودري، قالو بلي باغيين يطلعو يهدرو."
 ],
 "title_arq": "برشلونة: لابورتا في عشاء عيد الميلاد: «حنا فخورين بيكم وحابين أكثر»",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي رئيس برشلونة خوان لابورتا قال في عشاء عيد الميلاد في بالاو بلوغرانا رسالة طموحة لهانزي فليك وديكو واللاعبين، وقاللهم «حنا نحبو نفوزو وحنا نلعبو مليح... بصح حابين أكثر»، وشكر كل أقسام النادي وقال بلي الجمهور رجعلو الفخر بفريقو.",
 "body_arq": [
  "رئيس برشلونة خوان لابورتا قال رسالة طموحة للجهاز الفني واللاعبين في العشاء التقليدي تاع عيد الميلاد في بالاو بلوغرانا، حسب ما قالت «موندو ديبورتيفو».",
  "وقدام هانزي فليك وديكو واللاعبين، لابورتا قال: «حنا نحبو نفوزو وحنا نلعبو مليح. بصح هانزي، ديكو، الجهاز الفني... حابين أكثر. ونقولها باسم هاد العائلة البارسلونية. هادي أمنية، حيت رانا نشوفو بلي عندكم الإرادة باش تبقاو تصنعو التاريخ».",
  "وزاد: «البارسا إحساس يتشارك حيت كاين فريق أول ياخد القلوب. المدربين واللاعبين يمثلو قيم البارسلونية في طريقة المنافسة والفوز».",
  "وشكر كل الفرق المحترفة وبرشلونة أتلتيك ولا ماسيا «اللي تبني ناس فاهمين واش هو برشلونة وواش يمثل»، وطلب تصفيقة للاعبين رجال ونساء على التزامهم في التمرين والماتشات.",
  "وقال بلي جمهور برشلونة فرحان وبلي «حنا رجعنا الفخر باش تكون من برشلونة»، وبلي النادي ماشي «في الطريق الصحيح» رياضيا واقتصاديا ومؤسسيا، مع اعترافو بلي الطريق مازال طويل.",
  "وفي إشارة ضمنية للانتقادات اللي جاية من ريال مدريد، الجورنال فهم من لابورتا بلي برشلونة يحاول يمشي «في طريق الأخلاق» ويكون صح وبإحساس بالمسؤولية وبتربية، وبلي «ناس آخرين ما يقدروش يقولوا هادشي بنفس القناعة».",
  "والرئيس هزار بلي بعض اللاعبين الجدد، منهم غوردون وأدييمي ورودري، قالو بلي حابين يطلعو يهدرو."
 ],
}

d['news'].insert(0, art)
d['photos']['cn386'] = {
 "src": "photos/cn386.jpg",
 "alt": "قاعة بالاو بلوغرانا من الداخل، صورة توضيحية",
 "pos": "50% 50%",
 "who": "قاعة بالاو بلوغرانا من الداخل، صورة توضيحية",
 "who_en": "Inside the Palau Blaugrana (illustrative photo)",
 "who_fr": "L’intérieur du Palau Blaugrana (photo d’illustration)",
 "author": "Armin Kübelbeck",
 "author_en": "Armin Kübelbeck",
 "license": "CC BY-SA 3.0",
 "page": "https://commons.wikimedia.org/wiki/File:Palau_Blaugrana_01.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# rival draft: Endrick asks to leave
RP = '/downloads/bw/kit/rivals-drafts.json'
r = json.load(open(RP, encoding='utf-8'))
r.append({
 "team": "real",
 "source": "Marca",
 "at": "2026-12-17T22:35:00Z",
 "comp": "النادي",
 "href": "https://www.marca.com/futbol/real-madrid/2026/12/17/endrick-suelta-bomba-quiero-salir.html",
 "title": "إندريك يعلن رغبته في الرحيل: «أريد أن أخرج لألعب»",
 "summary": "قال إندريك مهاجم ريال مدريد في المنطقة المختلطة بعد مباراة فريقه أمام ريال أبيلا في كأس الملك إنه يريد الرحيل للعب دقائق أكثر، وإنه يأمل أن يخرج في يناير أو نهاية ديسمبر، بحسب ما نقلته صحيفة ماركا.",
 "body": [
  "قال إندريك، مهاجم ريال مدريد، بعد مباراة فريقه أمام ريال أبيلا في كأس الملك، إنه يريد الرحيل عن النادي، بحسب ما نقلته صحيفة ماركا.",
  "وردًا على سؤال عن مستقبله في المنطقة المختلطة، قال اللاعب: «أريد أن أخرج»، مضيفًا: «مورينيو مدرب كبير. لكنني أريد أن أخرج، أريد أن أحصل على دقائق، أن ألعب... لكن لنرَ ما سيفعلونه».",
  "وتابع: «عندي إيمان بأنني سأستطيع الخروج وأنني سألعب. عندي إيمان بالله وأعتقد أن كل شيء سيكون على ما يرام. في يناير أو نهاية ديسمبر آمل أن أخرج لأعود إلى اللعب».",
  "وجاءت تصريحات المهاجم البرازيلي بعد أن كان أساسيًا في مباراة الكأس، وبعد رسالة مدربه جوزيه مورينيو إلى وكيله قبل المباراة، بحسب الصحيفة."
 ]
})
json.dump(r, io.open(RP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first', d['news'][0]['id'], 'rivals drafts', len(r))
