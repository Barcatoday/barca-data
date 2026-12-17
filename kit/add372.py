import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "372",
 "category": "الفريق",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T13:08:00Z",
 "photo": "cn372",
 "source": "ماركا",
 "title": "برشلونة يقدّم شكوى رسمية إلى الاتحاد الإسباني والشرطة بعد رشق حافلته في سرقسطة",
 "summary": "قدّم برشلونة شكوى رسمية إلى الاتحاد الإسباني لكرة القدم والشرطة بعد رشق حافلة الفريق الأول بالحجارة عند وصولها إلى ملعب سرقسطة قبل مباراة كأس الملك، موجّهة إليهما بصفتهما المسؤولين عن الأمن، بعد إدانة النادي والاتحاد للواقعة.",
 "body": [
  "قدّم برشلونة شكوى رسمية إلى الاتحاد الإسباني لكرة القدم والشرطة بعد رشق حافلة الفريق الأول بالحجارة عند وصولها إلى ملعب سرقسطة قبل مباراة كأس الملك، بحسب ما نشرته ماركا.",
  "ووجّه النادي الشكوى إلى الاتحاد والشرطة بصفتهما المسؤولين عن الأمن، بعد أن تحطّم زجاجان في الحافلة، بحسب تقرير نشره موقع بارسا يونيفرسال نقلًا عن ماركا.",
  "وكان خوان لابورتا قد حاول التخفيف من وقع ما حدث في كلمات بعد نهاية المباراة، لكن النادي أراد مع ذلك المضي في شكوى رسمية، بحسب ماركا.",
  "وأعلن النادي موقفه ليلة المباراة عبر حساباته: «يدين برشلونة بشدة الأعمال التخريبية التي تعرّضت لها حافلة الفريق الأول عند وصولها إلى الملعب، ويشكر ريال سرقسطة والاتحاد الإسباني على دعمهما ورسائل الإدانة. العنف لا مكان له في كرة القدم ولا في المجتمع».",
  "وسبق الاتحاد الإسباني النادي في الإدانة برسالة قال فيها: «أمام الأحداث التي وقعت خلال وصول حافلة برشلونة لخوض مباراته في كأس الملك، يجدّد الاتحاد إدانته الشديدة لأي عمل عنف. الاحترام والتعايش والروح الرياضية يجب أن تسود دائمًا».",
  "وبحسب ماركا، يريد برشلونة أن يتجاوز حدود الكلمات: على أي فريق أن يصل إلى الملعب بأمان، ويجب اتخاذ كل الإجراءات اللازمة حتى لا تتكرر أحداث مثل أحداث سرقسطة."
 ],
 "title_en": "Barcelona file a formal complaint with the Spanish federation and police after its bus was stoned in Zaragoza",
 "summary_en": "Barcelona have filed a formal complaint with the Royal Spanish Football Federation and the police after the first team's bus was stoned on arrival at Zaragoza's stadium before the Copa del Rey match, addressed to them as those responsible for security, after both the club and the federation condemned the incident.",
 "body_en": [
  "Barcelona have filed a formal complaint with the Royal Spanish Football Federation and the police after the first team's bus was stoned on arrival at Zaragoza's stadium before the Copa del Rey match, according to MARCA.",
  "The club addressed the complaint to the federation and the police as those responsible for security, after two windows of the bus were broken, according to a report published by Barca Universal citing MARCA.",
  "Joan Laporta had tried to play down what happened in comments after the match, but the club still wanted to go ahead with a formal complaint, according to MARCA.",
  "The club set out its position on the night of the match through its accounts: \u201cFC Barcelona strongly condemns the acts of vandalism suffered by the first team's bus on its arrival at the stadium and thanks Real Zaragoza and the RFEF for their support and messages of condemnation. Violence has no place in football or in society.\u201d",
  "The federation had spoken before the club, saying in a message: \u201cIn light of the incidents during the arrival of the FC Barcelona bus for its Copa del Rey match, the RFEF reiterates its strongest condemnation of any act of violence. Respect, coexistence and sportsmanship must always prevail.\u201d",
  "According to MARCA, Barcelona want to go beyond words: a team must arrive at the stadium safely, and every necessary measure must be taken so that incidents like those in Zaragoza do not happen again."
 ],
 "title_fr": "Le Barça dépose une plainte officielle auprès de la Fédération espagnole et de la police après les jets de pierres contre son bus à Saragosse",
 "summary_fr": "Le Barça a déposé une plainte officielle auprès de la Fédération espagnole de football et de la police après les jets de pierres contre le bus de l'équipe première à son arrivée au stade de Saragosse avant le match de Coupe du Roi, adressée aux deux instances en tant que responsables de la sécurité, après la condamnation du club et de la fédération.",
 "body_fr": [
  "Le Barça a déposé une plainte officielle auprès de la Fédération espagnole de football et de la police après les jets de pierres contre le bus de l'équipe première à son arrivée au stade de Saragosse avant le match de Coupe du Roi, selon MARCA.",
  "Le club a adressé la plainte à la fédération et à la police en tant que responsables de la sécurité, après la casse de deux vitres du bus, selon un article publié par Barca Universal citant MARCA.",
  "Joan Laporta avait tenté de minimiser les faits dans des propos après le match, mais le club a tout de même voulu aller au bout d'une plainte officielle, selon MARCA.",
  "Le club a exprimé sa position le soir du match via ses comptes : « Le FC Barcelone condamne fermement les actes de vandalisme subis par le bus de l'équipe première à son arrivée au stade et remercie le Real Saragosse et la RFEF pour leur soutien et leurs messages de condamnation. La violence n'a pas sa place, ni dans le football ni dans la société. »",
  "La fédération s'était exprimée avant le club, dans un message : « Face aux incidents survenus lors de l'arrivée du bus du FC Barcelone pour son match de Coupe du Roi, la RFEF réitère sa condamnation la plus ferme de tout acte de violence. Le respect, la coexistence et l'esprit sportif doivent toujours prévaloir. »",
  "Selon MARCA, le Barça veut aller au-delà des mots : une équipe doit arriver au stade en sécurité, et toutes les mesures nécessaires doivent être prises pour que des incidents comme ceux de Saragosse ne se reproduisent pas."
 ],
 "title_arz": "برشلونة قدّم شكوى رسمية للاتحاد الإسباني والشرطة بعد رشق حافلته في سرقسطة",
 "summary_arz": "برشلونة قدّم شكوى رسمية للاتحاد الإسباني لكورة القدم والشرطة بعد ما اترشتقت حافلة الفريق الأول بالطوب وهي داخلة ملعب سرقسطة قبل ماتش كأس الملك، والشكوى اتقدمت للاتنين باعتبارهم مسؤولين عن الأمن، بعد ما النادي والاتحاد دانوا اللي حصل.",
 "body_arz": [
  "برشلونة قدّم شكوى رسمية للاتحاد الإسباني لكورة القدم والشرطة بعد ما اترشتقت حافلة الفريق الأول بالطوب وهي داخلة ملعب سرقسطة قبل ماتش كأس الملك، زي ما نشرت ماركا.",
  "والنادي قدّم الشكوى للاتحاد والشرطة باعتبارهم مسؤولين عن الأمن، بعد ما اتكسر إزازتين في الحافلة، زي ما قال تقرير نشره موقع بارسا يونيفرسال نقلًا عن ماركا.",
  "وخوان لابورتا كان حاول يهوّن من اللي حصل في كلام بعد الماتش، بس النادي عايز مع كده يمشي في شكوى رسمية، حسب ماركا.",
  "والنادي أعلن موقفه ليلة الماتش من خلال حساباته: «برشلونة بيدين بشدة الأعمال التخريبية اللي اتعرضت لها حافلة الفريق الأول لما وصلت الملعب، وبيشكر ريال سرقسطة والاتحاد الإسباني على دعمهم ورسايل الإدانة. العنف مالوش مكان لا في الكورة ولا في المجتمع».",
  "والاتحاد الإسباني كان سبق النادي في الإدانة برسالة قال فيها: «أمام الأحداث اللي حصلت وقت وصول حافلة برشلونة عشان يلعب ماتشه في كأس الملك، الاتحاد بيجدّد إدانته الشديدة لأي عمل عنف. الاحترام والتعايش والروح الرياضية لازم يسودوا دايمًا».",
  "وحسب ماركا، برشلونة عايز يعدّي حدود الكلام: أي فريق لازم يوصل الملعب بأمان، ولازم تتاخد كل الإجراءات اللازمة عشان أحداث زي بتاعة سرقسطة ما تتكررش."
 ],
 "title_ary": "برشلونة قدّم شكاية رسمية للفيدرالية الإسبانية والبوليس من بعد رشق الحافلة ديالو فسرقسطة",
 "summary_ary": "برشلونة قدّم شكاية رسمية للفيدرالية الإسبانية ديال الكورة والبوليس من بعد ما ترمات الحافلة ديال الفريق الأول بالحجر وهي كتوصل لملعب سرقسطة قبل ماتش كأس الملك، والشكاية توجهات ليهم بوصفهم مسؤولين على الأمن، من بعد ما النادي والفيدرالية دانو الواقعة.",
 "body_ary": [
  "برشلونة قدّم شكاية رسمية للفيدرالية الإسبانية ديال الكورة والبوليس من بعد ما ترمات الحافلة ديال الفريق الأول بالحجر وهي كتوصل لملعب سرقسطة قبل ماتش كأس الملك، حسب ما نشرات ماركا.",
  "والنادي وجّه الشكاية للفيدرالية والبوليس بوصفهم المسؤولين على الأمن، من بعد ما تكسّرو جوج زجاجات فالحافلة، حسب تقرير نشرو موقع بارسا يونيفرسال نقلًا على ماركا.",
  "وخوان لابورتا كان حاول يخفّف من اللي وقع فكلام من بعد الماتش، ولكن النادي بغا مع ذلك يمشي فشكاية رسمية، حسب ماركا.",
  "والنادي علن موقفو ليلة الماتش من خلال الحسابات ديالو: «برشلونة كيدين بشدة الأعمال التخريبية اللي تعرّضات ليها الحافلة ديال الفريق الأول ملي وصلات للملعب، وكيشكر ريال سرقسطة والفيدرالية الإسبانية على الدعم ورسائل الإدانة. العنف ماعندو حتى بلاصة لا فالكورة لا فالمجتمع».",
  "والفيدرالية الإسبانية كانت سبقات النادي فالإدانة برسالة فيها: «أمام الأحداث اللي وقعو فوصول الحافلة ديال برشلونة باش يلعب الماتش ديالو فكأس الملك، الفيدرالية كتجدّد الإدانة القوية ديالها لأي عمل عنف. الاحترام والتعايش والروح الرياضية خاصهم يسودو دايمًا».",
  "وحسب ماركا، برشلونة باغي يفوت حدود الكلام: أي فريق خاصو يوصل للملعب بسلامة، وخاص يتّاخدو كل الإجراءات باش ما يتعاودوش أحداث بحال اللي وقعو فسرقسطة."
 ],
 "title_arq": "برشلونة قدّم شكوى رسمية للاتحادية الإسبانية والشرطة بعد رشق حافلتو في سرقسطة",
 "summary_arq": "برشلونة قدّم شكوى رسمية للاتحادية الإسبانية تاع الكورة والشرطة بعد ما ترشقت حافلة الفريق الأول بالحجر كي وصلت لملعب سرقسطة قبل ماتش كأس الملك، والشكوى توجهت ليهم بصفة أنهم مسؤولين على الأمن، بعد ما النادي والاتحادية دانو الواقعة.",
 "body_arq": [
  "برشلونة قدّم شكوى رسمية للاتحادية الإسبانية تاع الكورة والشرطة بعد ما ترشقت حافلة الفريق الأول بالحجر كي وصلت لملعب سرقسطة قبل ماتش كأس الملك، حسب ما نشرت ماركا.",
  "والنادي وجّه الشكوى للاتحادية والشرطة بصفة أنهم المسؤولين على الأمن، بعد ما تحطّمو زوج زجاجات في الحافلة، حسب تقرير نشرو موقع بارسا يونيفرسال نقلًا على ماركا.",
  "وخوان لابورتا كان حاول يخفّف من اللي صرا في كلام من بعد الماتش، بصح النادي حب يكمّل في شكوى رسمية، حسب ماركا.",
  "والنادي أعلن موقفو ليلة الماتش من خلال الحسابات تاعو: «برشلونة يدين بشدة الأعمال التخريبية اللي تعرّضت ليها حافلة الفريق الأول كي وصلت للملعب، ويشكر ريال سرقسطة والاتحادية الإسبانية على الدعم ورسائل الإدانة. العنف ماعندو حتى بلاصة لا في الكورة لا في المجتمع».",
  "والاتحادية الإسبانية كانت سبقات النادي في الإدانة برسالة قالت فيها: «قدام الأحداث اللي صراو في وصول حافلة برشلونة باش يلعب ماتشو في كأس الملك، الاتحادية تجدّد إدانتها الشديدة لأي عمل عنف. الاحترام والتعايش والروح الرياضية لازم يسودو دايمًا».",
  "وحسب ماركا، برشلونة حاب يتعدى حدود الكلام: أي فريق لازم يوصل للملعب بسلامة، ولازم تتخذ كل الإجراءات اللازمة باش ما يتعاودوش أحداث كيف تاع سرقسطة."
 ],
}

d['news'].insert(0, art)
d['photos']['cn372'] = {
 "src": "photos/cn372.jpg",
 "alt": "مدخل بوابة في ملعب لا روماريدا بسرقسطة",
 "pos": "50% 50%",
 "who": "مدخل بوابة في ملعب لا روماريدا بسرقسطة (صورة توضيحية)",
 "who_en": "A gate entrance at La Romareda stadium in Zaragoza (illustrative photo)",
 "who_fr": "Une entrée de porte au stade de La Romareda à Saragosse (photo d'illustration)",
 "author": "Campeones 2008, Wikimedia Commons",
 "author_en": "Campeones 2008, Wikimedia Commons",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Entrada_Palco_Romareda.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
