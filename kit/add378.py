import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "378",
 "category": "انتقالات (إشاعة)",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T16:36:06Z",
 "photo": "cn378",
 "source": "فيتشاخيس",
 "title": "تقارير: سبورتنغ لشبونة منفتح على بيع إيناسيو في يناير... وبرشلونة يتابع المدافع",
 "summary": "ذكر تقرير أن سبورتنغ لشبونة منفتح على التفاوض لبيع مدافعه غونسالو إيناسيو في يناير مقابل 45 إلى 50 مليون يورو شاملة الإضافات، مع بقاء شرط جزائي بقيمة 60 مليون يورو في عقده الممتد إلى 2030، وأن برشلونة يتابع اللاعب وسط منافسة من إنتر وميلان وأندية أخرى.",
 "body": [
  "ذكر تقرير أن سبورتنغ لشبونة منفتح على التفاوض لبيع مدافعه غونسالو إيناسيو في يناير مقابل مبلغ يتراوح بين 45 و50 مليون يورو شاملًا الإضافات، بحسب ما نشره موقع فيتشاخيس ونقله مانينغ بارسا.",
  "وكان إيناسيو، 25 عامًا، قد وقّع تمديدًا لعقده في ديسمبر 2025 يبقيه في لشبونة حتى يونيو 2030 مع شرط جزائي بقيمة 60 مليون يورو، لكن النادي البرتغالي يبدو مستعدًا للنظر في عروض أقل من هذا الرقم إذا لبّت تقييمه.",
  "ويتماشى ملف اللاعب مع اهتمام قديم لبرشلونة بضم مدافع أيسر يجيد البناء من الخلف ولديه خبرة أوروبية، بحسب التقرير.",
  "لكن المنافسة قوية: تشير تقارير إلى أن إنتر وميلان في موقع متقدم لمتابعة الدولي البرتغالي، مع ربط مانشستر يونايتد والاتحاد والنصر باهتمام مماثل.",
  "وإيناسيو قائد في لشبونة، خاض 19 مباراة رسمية وسجّل هدفًا هذا الموسم، بحسب التقارير، وهو ما يمنح سبورتنغ قدرة على انتظار الشروط التي تناسبه.",
  "ويبقى السؤال عن مدى استعداد برشلونة للتحرك في يناير، في ظل قيود مالية وأولويات أخرى في التشكيلة، مع أندية من إيطاليا وإنجلترا والسعودية تتابع الملف."
 ],
 "title_en": "Reports: Sporting open to selling Inacio in January, with Barcelona monitoring the defender",
 "summary_en": "A report said Sporting CP are open to negotiating a January sale of defender Goncalo Inacio for between 45 and 50 million euros including add-ons, with a 60 million euro release clause in his contract to 2030, and that Barcelona are monitoring the player amid competition from Inter, Milan and other clubs.",
 "body_en": [
  "A report said Sporting CP are open to negotiating a January sale of defender Goncalo Inacio for between 45 and 50 million euros including add-ons, according to Fichajes, as relayed by Managing Barca.",
  "Inacio, 25, signed a contract extension in December 2025 keeping him in Lisbon until June 2030 with a 60 million euro release clause, but the Portuguese club appear willing to consider offers below that figure if they meet their valuation.",
  "The player's profile fits Barcelona's long-standing interest in a left-footed defender who can build cleanly from the back and has European experience, according to the report.",
  "Competition is strong: reports indicate Inter and Milan are well placed in tracking the Portugal international, with Manchester United, Al-Ittihad and Al-Nassr also linked with interest.",
  "Inacio is a captain in Lisbon and has made 19 official appearances with one goal this season, according to reports, which gives Sporting room to wait for terms that suit them.",
  "Whether Barcelona step up their pursuit in January remains open, given financial constraints and other priorities in the squad, with clubs from Italy, England and Saudi Arabia all following the case."
 ],
 "title_fr": "Des rapports font état d'un Sporting ouvert à vendre Inacio en janvier, le Barça suivant le défenseur",
 "summary_fr": "Un rapport indique que le Sporting Portugal est ouvert à négocier une vente en janvier du défenseur Goncalo Inacio pour 45 à 50 millions d'euros bonus compris, avec une clause libératoire de 60 millions dans son contrat jusqu'en 2030, et que le Barça suit le joueur face à la concurrence de l'Inter, de Milan et d'autres clubs.",
 "body_fr": [
  "Un rapport indique que le Sporting Portugal est ouvert à négocier une vente en janvier du défenseur Goncalo Inacio pour un montant de 45 à 50 millions d'euros bonus compris, selon Fichajes, relayé par Managing Barca.",
  "Inacio, 25 ans, a prolongé en décembre 2025 jusqu'en juin 2030 avec une clause libératoire de 60 millions d'euros, mais le club portugais semble prêt à examiner des offres inférieures à ce chiffre si elles correspondent à son évaluation.",
  "Le profil du joueur correspond à l'intérêt ancien du Barça pour un défenseur gaucher capable de relancer proprement et doté d'une expérience européenne, selon le rapport.",
  "La concurrence est forte : des rapports indiquent que l'Inter et Milan sont bien placés pour suivre l'international portugais, Manchester United, Al-Ittihad et Al-Nassr étant également cités.",
  "Inacio est capitaine à Lisbonne et a disputé 19 matches officiels avec un but cette saison, selon les rapports, ce qui donne au Sporting de la marge pour attendre les conditions qui lui conviennent.",
  "La question de savoir si le Barça passera à l'action en janvier reste ouverte, entre contraintes financières et autres priorités dans l'effectif, avec des clubs d'Italie, d'Angleterre et d'Arabie saoudite sur le dossier."
 ],
 "title_arz": "تقارير: سبورتنغ لشبونة مستعد يبيع إيناسيو في يناير... وبرشلونة بيتابع المدافع",
 "summary_arz": "تقرير قال إن سبورتنغ لشبونة مستعد يتفاوض على بيع مدافعه غونسالو إيناسيو في يناير مقابل 45 لـ50 مليون يورو شاملة الإضافات، مع بقاء شرط جزائي 60 مليون يورو في عقده اللي ماشي لـ2030، وإن برشلونة بيتابع اللاعب وسط منافسة من إنتر وميلان وأندية تانية.",
 "body_arz": [
  "تقرير قال إن سبورتنغ لشبونة مستعد يتفاوض على بيع مدافعه غونسالو إيناسيو في يناير مقابل مبلغ بين 45 و50 مليون يورو شامل الإضافات، زي ما نشر موقع فيتشاخيس ونقله مانينغ بارسا.",
  "وإيناسيو، 25 سنة، كان وقّع تمديد لعقده في ديسمبر 2025 يخليه في لشبونة لحد يونيو 2030 مع شرط جزائي 60 مليون يورو، بس النادي البرتغالي شكله مستعد يبص في عروض أقل من الرقم ده لو لبّت تقييمه.",
  "وملف اللاعب ماشي مع اهتمام قديم لبرشلونة بضم مدافع شمال بيبني كويس من ورا وعنده خبرة أوروبية، حسب التقرير.",
  "بس المنافسة قوية: تقارير بتقول إن إنتر وميلان في موقع متقدم لمتابعة الدولي البرتغالي، مع ربط مانشستر يونايتد والاتحاد والنصر باهتمام زي كده.",
  "وإيناسيو كابتن في لشبونة، لعب 19 ماتش رسمي وسجّل هدف الموسم ده، حسب التقارير، وده بيدي سبورتنغ قدرة إنه يستنى الشروط اللي تناسبه.",
  "والسؤال فاضل: برشلونة هيتحرك في يناير ولا لأ، في ظل قيود مالية وأولويات تانية في التشكيلة، وأندية من إيطاليا وإنجلترا والسعودية بتتابع الملف."
 ],
 "title_ary": "تقارير: سپورتينغ لشبونة منفتح على بيع إيناسيو فيناير... وبرشلونة كيتابع المدافع",
 "summary_ary": "تقرير قال بلي سپورتينغ لشبونة منفتح يتفاوض على بيع المدافع ديالو غونسالو إيناسيو فيناير مقابل 45 حتى 50 مليون يورو شاملة الإضافات، مع بقاء شرط جزائي ب60 مليون يورو فالعقد ديالو اللي ماشي حتى 2030، وبلي برشلونة كيتابع اللاعب وسط منافسة من إنتر وميلان وأندية خرى.",
 "body_ary": [
  "تقرير قال بلي سپورتينغ لشبونة منفتح يتفاوض على بيع المدافع ديالو غونسالو إيناسيو فيناير مقابل مبلغ بين 45 و50 مليون يورو شامل الإضافات، حسب ما نشر موقع فيتشاخيس ونقلو مانينغ بارسا.",
  "وإيناسيو، 25 عام، كان وقّع تمديد العقد ديالو فدجنبر 2025 اللي كيخليه فلشبونة حتى يونيو 2030 مع شرط جزائي ب60 مليون يورو، ولكن النادي البرتغالي كيبان مستعد يشوف عروض أقل من هاد الرقم إلا كانت كتلبي التقييم ديالو.",
  "وملف اللاعب كيمشي مع اهتمام قديم ديال برشلونة بمدافع يسار كيبني مزيان من اللور وعندو تجربة أوروبية، حسب التقرير.",
  "ولكن المنافسة قوية: تقارير كتقول بلي إنتر وميلان فموقع متقدم فتتبع الدولي البرتغالي، مع ربط مانشستر يونايتد والاتحاد والنصر باهتمام بحال هادا.",
  "وإيناسيو قايد فلشبونة، لعب 19 ماتش رسمي وسجّل هدف هاد الموسم، حسب التقارير، وهادشي كيعطي لسپورتينغ القدرة باش يستنى الشروط اللي كتناسبو.",
  "والسؤال باقي: برشلونة غادي يتحرك فيناير ولا لا، فظل قيود مالية وأولويات خرى فالتشكيلة، وأندية من إيطاليا وإنجلترا والسعودية كتتبع الملف."
 ],
 "title_arq": "تقارير: سپورتينغ لشبونة منفتح على بيع إيناسيو في يناير... وبرشلونة يتابع المدافع",
 "summary_arq": "تقرير قال بلي سپورتينغ لشبونة منفتح يتفاوض على بيع المدافع تاعو غونسالو إيناسيو في يناير مقابل 45 حتى 50 مليون يورو شاملة الإضافات، مع بقاء شرط جزائي ب60 مليون يورو في العقد تاعو اللي ماشي حتى 2030، وبلي برشلونة يتابع اللاعب وسط منافسة من إنتر وميلان وأندية خرى.",
 "body_arq": [
  "تقرير قال بلي سپورتينغ لشبونة منفتح يتفاوض على بيع المدافع تاعو غونسالو إيناسيو في يناير مقابل مبلغ بين 45 و50 مليون يورو شامل الإضافات، حسب ما نشر موقع فيتشاخيس ونقلو مانينغ بارسا.",
  "وإيناسيو، 25 سنة، كان وقّع تمديد العقد تاعو في ديسمبر 2025 اللي يخليه في لشبونة حتى يونيو 2030 مع شرط جزائي ب60 مليون يورو، بصح النادي البرتغالي يبان مستعد يشوف عروض أقل من هاد الرقم إذا كانت تلبي التقييم تاعو.",
  "وملف اللاعب يمشي مع اهتمام قديم تاع برشلونة بمدافع يسار يبني مزيان من اللور وعندو تجربة أوروبية، حسب التقرير.",
  "بصح المنافسة قوية: تقارير تقول بلي إنتر وميلان في موقع متقدم في تتبع الدولي البرتغالي، مع ربط مانشستر يونايتد والاتحاد والنصر باهتمام كيف هادا.",
  "وإيناسيو قايد في لشبونة، لعب 19 ماتش رسمي وسجّل هدف هاد الموسم، حسب التقارير، وهادشي يعطي لسپورتينغ القدرة باش يستنى الشروط اللي تناسبو.",
  "والسؤال باقي: برشلونة غادي يتحرك في يناير ولا لا، في ظل قيود مالية وأولويات خرى في التشكيلة، وأندية من إيطاليا وإنجلترا والسعودية تتبع الملف."
 ],
}

d['news'].insert(0, art)
d['photos']['cn378'] = {
 "src": "photos/cn378.jpg",
 "alt": "ملعب خوسيه ألفالادي في لشبونة معقل سبورتنغ",
 "pos": "50% 50%",
 "who": "ملعب خوسيه ألفالادي في لشبونة، معقل سبورتنغ (صورة توضيحية)",
 "who_en": "Estadio Jose Alvalade in Lisbon, Sporting's ground (illustrative photo)",
 "who_fr": "L'Estadio Jose Alvalade à Lisbonne, l'enceinte du Sporting (photo d'illustration)",
 "author": "Footballnerd2007, Wikimedia Commons",
 "author_en": "Footballnerd2007, Wikimedia Commons",
 "license": "CC BY 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Estadio_Jose_Alvalade_Pano_2025.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
