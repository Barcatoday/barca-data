import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "393",
 "category": "الفريق",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T05:10:00Z",
 "photo": "cn393",
 "source": "موندو ديبورتيفو",
 "evidence": "training",
 "title": "برشلونة أتلتيك: كايسيدو في نهاية التعافي... وغيابات في الفخذ تنتظر يناير",
 "summary": "ذكرت «موندو ديبورتيفو» أن برشلونة أتلتيك يخوض الأحد آخر مباراة له هذا العام أمام كالاموتشا متذيل الترتيب، وأن بيلّيتي قد يستعيد بعض المصابين دون مخاطرة، وأن خوسوي كايسيدو في المرحلة الأخيرة من تعافيه، بينما يُنتظر عودة حفيظ غاريبا وداني أبيلا وإبراهيم ديارا وجوينسلي أونستاين في يناير.",
 "body": [
  "يخوض برشلونة أتلتيك يوم الأحد آخر مباراة له هذا العام على ملعب كالاموتشا متذيل الترتيب، بعد تعادل صعب أمام ريوس لعب فيه الفريق الشوط الثاني كاملًا بنقص عددي، ويريد الفريق الفوز حتى لا يبتعد عنه إسبانيول ب، المتصدر بفارق نقطتين، بحسب ما ذكرته «موندو ديبورتيفو».",
  "وأوضحت الصحيفة أن المدرب بيلّيتي قد يستعيد بعض العناصر لمباراة 2026 الأخيرة، لكن الجهاز الفني حاسم في عدم المخاطرة بأي لاعب.",
  "وقالت إن الظهير خوسوي كايسيدو، المعار هذا الموسم من إل دي يو كيتو، عاد مصابًا في العضلة الخلفية من توقف المنتخبات في نوفمبر وهو في المرحلة الأخيرة من التعافي، وإن الجهاز الفني سيقدر ما إذا كان يمكن ضمه إلى القائمة، وإنه ما زال داخل المدة المتوقعة وهي أربعة أسابيع.",
  "وأشارت إلى أن حفيظ غاريبا وداني أبيلا وإبراهيم ديارا وجوينسلي أونستاين، وهم أيضًا مصابون في العضلة الخلفية، كان يُتوقع أن يحتاجوا بين خمس وسبع أسابيع، لذلك لا يُنتظر أن يعودوا قبل يناير، وأن الظهير غيّم فيكتور، الذي يقدّم موسمًا كبيرًا ووصل إلى قائمة الفريق الأول، سيغيب عن مباراة كالاموتشا بسبب إصابة صغيرة في العضلة المقربة مع تفضيل النادي الحذر.",
  "وأضافت الصحيفة أن بيلّيتي سيواصل الاعتماد على لاعب الشبان بول بيرنابيو في انتظار ما إذا كان جوردي بيسكير سيُضم إلى الفريق الأول، وأن شين كلايفرت وساما نوموكو في المرحلة النهائية من جاهزيتهما وقد يعودان للمنافسة في يناير إذا سار كل شيء كما هو متوقع، على أن يعود خوان هيرنانديز وباتريسيو باسيفيكو بعد ذلك بأسابيع بعد إصابتين خطيرتين في الركبة."
 ],
 "title_en": "Barcelona Atlètic: Caicedo nearing fitness, with hamstring absentees waiting for January",
 "summary_en": "Mundo Deportivo reported that Barcelona Atlètic play their last game of the year on Sunday at bottom club Calamocha, that Belletti may recover some injured players without taking risks, that left-back Josué Caicedo is in the final stage of his recovery, and that Hafiz Gariba, Dani Ávila, Ibrahim Diarra and Juwensley Onstein are expected back in January.",
 "body_en": [
  "Barcelona Atlètic play their last game of the year on Sunday at bottom club Calamocha, after a hard-fought draw with Reus in which the side played the whole second half a man down, and they want to win to avoid losing ground on leaders Espanyol B, who are two points clear, according to Mundo Deportivo.",
  "The newspaper said coach Belletti may recover some players for the last match of 2026, though the staff are firm that nobody will be risked.",
  "It said left-back Josué Caicedo, on loan this season from LDU Quito, returned from the November international break with a hamstring injury and is in the final stage of his recovery, with the staff to decide whether he makes the squad, and that he remains within the four-week estimate.",
  "Hafiz Gariba, Dani Ávila, Ibrahim Diarra and Juwensley Onstein, also with hamstring problems, were expected to need five to seven weeks and are therefore not expected back before January, while left-back Guillem Víctor, who is having a strong season and has been called up by the first team, will miss the Calamocha game with a small adductor injury as the club prefers caution, the newspaper added.",
  "It added that Belletti will continue to rely on youth player Pol Bernabéu while waiting to see whether Jordi Pesquer is called up by the first team, and that Shane Kluivert and Sama Nomoko are in the final phase of their build-up and could compete again in January if all goes to plan, with Juan Hernández and Patricio Pacífico returning a few weeks later after serious knee injuries."
 ],
 "title_fr": "Barça Atlètic : Caicedo proche du retour, les blessés aux ischio-jambiers attendus en janvier",
 "summary_fr": "Mundo Deportivo indique que le Barça Atlètic joue dimanche son dernier match de l'année chez la lanterne rouge Calamocha, que Belletti pourrait récupérer quelques blessés sans prendre de risques, que le latéral Josué Caicedo est dans la dernière phase de sa récupération et que Hafiz Gariba, Dani Ávila, Ibrahim Diarra et Juwensley Onstein sont attendus en janvier.",
 "body_fr": [
  "Le Barça Atlètic joue dimanche son dernier match de l'année chez la lanterne rouge, Calamocha, après un nul arraché contre Reus où l'équipe a joué toute la seconde période en infériorité numérique, et veut gagner pour ne pas laisser filer l'Espanyol B, leader avec deux points d'avance, selon Mundo Deportivo.",
  "Le journal précise que l'entraîneur Belletti pourrait récupérer quelques éléments pour ce dernier match de 2026, mais que le staff est décidé à ne prendre aucun risque.",
  "Il indique que le latéral Josué Caicedo, prêté cette saison par le LDU Quito, est revenu blessé aux ischio-jambiers après la trêve internationale de novembre et se trouve dans la dernière phase de sa récupération, le staff devant décider s'il peut figurer dans le groupe, et qu'il reste dans le délai prévu de quatre semaines.",
  "Hafiz Gariba, Dani Ávila, Ibrahim Diarra et Juwensley Onstein, également touchés aux ischio-jambiers, devaient avoir besoin de cinq à sept semaines et ne sont donc pas attendus avant janvier, tandis que le latéral Guillem Víctor, auteur d'une grande saison et appelé avec l'équipe première, manquera le match de Calamocha à cause d'une petite blessure à l'adducteur, le club préférant la prudence, ajoute le journal.",
  "Il ajoute que Belletti continuera de compter sur le jeune Pol Bernabéu en attendant de savoir si Jordi Pesquer est appelé avec l'équipe première, et que Shane Kluivert et Sama Nomoko sont dans la dernière phase de leur préparation et pourraient rejouer en janvier si tout se passe comme prévu, Juan Hernández et Patricio Pacífico revenant quelques semaines plus tard après de graves blessures au genou."
 ],
 "title_arz": "برشلونة أتلتيك: كايسيدو في آخر مراحل التعافي... وإصابات الفخذ مستنية يناير",
 "summary_arz": "«موندو ديبورتيفو» قالت إن برشلونة أتلتيك بيلعب الأحد آخر ماتش ليه السنة دي قدام كالاموتشا اللي في آخر الترتيب، وإن بيلّيتي ممكن يسترجع بعض المصابين من غير مخاطرة، وإن خوسوي كايسيدو في آخر مراحل التعافي، بينما حفيظ غاريبا وداني أبيلا وإبراهيم ديارا وجوينسلي أونستاين متوقع رجوعهم في يناير.",
 "body_arz": [
  "برشلونة أتلتيك بيلعب يوم الأحد آخر ماتش ليه السنة دي على ملعب كالاموتشا اللي في آخر الترتيب، بعد تعادل صعب قدام ريوس لعب فيه الفريق الشوط التاني كله بنقص عددي، وعايز يفوز علشان إسبانيول ب المتصدر ما يبعدش عنه بفارق نقطتين، حسب ما قالت «موندو ديبورتيفو».",
  "والصحيفة قالت إن المدرب بيلّيتي ممكن يسترجع بعض العناصر لماتش 2026 الأخير، بس الجهاز الفني مصمم إنه ما يخاطرش بأي لاعب.",
  "وقالت إن الظهير خوسوي كايسيدو، المعار الموسم ده من إل دي يو كيتو، رجع مصاب في العضلة الخلفية من وقفة المنتخبات في نوفمبر وهو في آخر مراحل التعافي، وإن الجهاز الفني هيقرر إذا كان ينفع يضمه للقائمة، وإنه لسه جوه المدة المتوقعة اللي هي أربع أسابيع.",
  "وأشارت إن حفيظ غاريبا وداني أبيلا وإبراهيم ديارا وجوينسلي أونستاين، وهما كمان مصابين في العضلة الخلفية، كان متوقع إنهم يحتاجوا بين خمس وسبع أسابيع، فمش متوقع يرجعوا قبل يناير، وإن الظهير غيّم فيكتور، اللي بيعمل موسم كبير ووصل لقائمة الفريق الأول، هيغيب عن ماتش كالاموتشا بسبب إصابة صغيرة في العضلة المقربة والنادي بيفضل الحذر.",
  "وزادت إن بيلّيتي هيكمل يعتمد على لاعب الشبان بول بيرنابيو في انتظار إذا كان جوردي بيسكير هيتضم للفريق الأول، وإن شين كلايفرت وساما نوموكو في آخر مراحل جاهزيتهم وممكن يرجعوا يلعبوا في يناير لو كل حاجة مشيت زي المتوقع، على إن خوان هيرنانديز وباتريسيو باسيفيكو يرجعوا بعد كده بأسابيع بعد إصابتين خطيرتين في الركبة."
 ],
 "title_ary": "برشلونة أتلتيك: كايسيدو فآخر مراحل التعافي... وإصابات الفخذ كتسنى يناير",
 "summary_ary": "«موندو ديبورتيفو» قالت بلي برشلونة أتلتيك كيلعب الأحد آخر ماتش ليه هاد العام قدام كالاموتشا اللي فآخر الترتيب، وبلي بيلّيتي ممكن يسترجع بعض المصابين بلا ما يخاطر، وبلي خوسوي كايسيدو فآخر مراحل التعافي، بينما حفيظ غاريبا وداني أبيلا وإبراهيم ديارا وجوينسلي أونستاين متوقع يرجعو فيناير.",
 "body_ary": [
  "برشلونة أتلتيك كيلعب نهار الأحد آخر ماتش ليه هاد العام فملعب كالاموتشا اللي فآخر الترتيب، من بعد تعادل صعيب قدام ريوس لعب فيه الفريق الشوط الثاني كامل بنقص عددي، وباغي يربح باش إسبانيول ب المتصدر ما يبعدش عليه بفارق جوج نقط، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال قالت بلي المدرب بيلّيتي ممكن يسترجع بعض العناصر لماتش 2026 الأخير، ولكن الجهاز التقني مصمم بلي ما يخاطرش بأي لاعب.",
  "وقالت بلي الظهير خوسوي كايسيدو، المعار هاد الموسم من إل دي يو كيتو، رجع مصاب فالعضلة الخلفية من وقفة المنتخبات فنونبر وهو فآخر مراحل التعافي، وبلي الجهاز التقني غادي يقرر واش ينفع يضمو للائحة، وبلي مازال داخل المدة المتوقعة اللي هي ربعة أسابيع.",
  "وأشارت بلي حفيظ غاريبا وداني أبيلا وإبراهيم ديارا وجوينسلي أونستاين، وهوما حتى هوما مصابين فالعضلة الخلفية، كان متوقع يحتاجو بين خمس وسبعة أسابيع، فماشي متوقع يرجعو قبل يناير، وبلي الظهير غيّم فيكتور، اللي كيدير موسم كبير ووصل للائحة الفريق الأول، غادي يغيب على ماتش كالاموتشا بسبب إصابة صغيرة فالعضلة المقربة والنادي كيفضل الحذر.",
  "وزادت بلي بيلّيتي غادي يبقى كيعوّل على لاعب الشبان بول بيرنابيو فانتظار واش جوردي بيسكير غادي يتضم للفريق الأول، وبلي شين كلايفرت وساما نوموكو فآخر مراحل الجاهزية ديالهم وممكن يرجعو يلعبو فيناير إلا مشى كلشي حسب المتوقع، على أن خوان هيرنانديز وباتريسيو باسيفيكو يرجعو من بعد بأسابيع من بعد إصابات خطيرة فالركبة."
 ],
 "title_arq": "برشلونة أتلتيك: كايسيدو في آخر مراحل التعافي... وإصابات الفخذ كتسنى جانفي",
 "summary_arq": "«موندو ديبورتيفو» قالت بلي برشلونة أتلتيك يلعب الأحد آخر ماتش ليه هاد العام قدام كالاموتشا اللي في آخر الترتيب، وبلي بيلّيتي ممكن يسترجع بعض المصابين بلا ما يخاطر، وبلي خوسوي كايسيدو في آخر مراحل التعافي، بينما حفيظ غاريبا وداني أبيلا وإبراهيم ديارا وجوينسلي أونستاين متوقع يرجعو في جانفي.",
 "body_arq": [
  "برشلونة أتلتيك يلعب نهار الأحد آخر ماتش ليه هاد العام في ملعب كالاموتشا اللي في آخر الترتيب، من بعد تعادل صعيب قدام ريوس لعب فيه الفريق الشوط الثاني كامل بنقص عددي، وباغي يربح باش إسبانيول ب المتصدر ما يبعدش عليه بفارق زوج نقط، حسب ما قالت «موندو ديبورتيفو».",
  "والجورنال قالت بلي المدرب بيلّيتي ممكن يسترجع بعض العناصر لماتش 2026 الأخير، ولكن الجهاز الفني مصمم بلي ما يخاطرش بأي لاعب.",
  "وقالت بلي الظهير خوسوي كايسيدو، المعار هاد الموسم من إل دي يو كيتو، رجع مصاب في العضلة الخلفية من وقفة المنتخبات في نوفمبر وهو في آخر مراحل التعافي، وبلي الجهاز الفني غادي يقرر واش ينفع يضمو للائحة، وبلي مازال داخل المدة المتوقعة اللي هي ربعة أسابيع.",
  "وأشارت بلي حفيظ غاريبا وداني أبيلا وإبراهيم ديارا وجوينسلي أونستاين، وهوما حتى هوما مصابين في العضلة الخلفية، كان متوقع يحتاجو بين خمس وسبعة أسابيع، فماشي متوقع يرجعو قبل جانفي، وبلي الظهير غيّم فيكتور، اللي يدير موسم كبير ووصل للائحة الفريق الأول، غادي يغيب على ماتش كالاموتشا بسبب إصابة صغيرة في العضلة المقربة والنادي كيفضل الحذر.",
  "وزادت بلي بيلّيتي غادي يبقى يعوّل على لاعب الشبان بول بيرنابيو في انتظار واش جوردي بيسكير غادي يتضم للفريق الأول، وبلي شين كلايفرت وساما نوموكو في آخر مراحل الجاهزية تاعهم وممكن يرجعو يلعبو في جانفي إلا مشى كلشي حسب المتوقع، على أن خوان هيرنانديز وباتريسيو باسيفيكو يرجعو من بعد بأسابيع من بعد إصابات خطيرة في الركبة."
 ],
}

d['news'].insert(0, art)
d['photos']['cn393'] = {
 "src": "photos/cn393.jpg",
 "alt": "المدينة الرياضية خوان غامبر وملعب يوهان كرويف، صورة توضيحية",
 "pos": "50% 50%",
 "who": "المدينة الرياضية خوان غامبر وملعب يوهان كرويف (صورة توضيحية)",
 "who_en": "The Joan Gamper training base and the Johan Cruyff stadium (illustrative photo)",
 "who_fr": "Le centre d’entraînement Joan Gamper et le stade Johan Cruyff (photo d’illustration)",
 "author": "Enric",
 "author_en": "Enric",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:008_Ciutat_Esportiva_Joan_Gamper_(Sant_Joan_Desp%C3%AD),_camp_de_gespa_i_estadi_Johan_Cruyff.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
