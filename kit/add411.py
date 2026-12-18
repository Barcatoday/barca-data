import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "411",
 "category": "انتقالات (إشاعة)",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T13:01:00Z",
 "photo": "cn411",
 "source": "«سبورت» نقلًا عن «بارسا يونيفرسال»",
 "title": "برشلونة: أرسنال يفكر في عبد الصمد الزلزولي... والنادي يحتفظ بـ20% من البيع",
 "summary": "ذكر موقع «بارسا يونيفرسال» نقلًا عن صحيفة «سبورت» أن أرسنال يفكر في ضم عبد الصمد الزلزولي من ريال بيتيس كبديل لأنطونيو نوسا، وأن برشلونة سيستفيد ماليًا من أي بيع لأنه يحتفظ بـ20% منه، مع تأكيد أن بيتيس لا ينوي التفاوض بأقل من شرط الجزاء البالغ 60 مليون يورو.",
 "body": [
  "ذكر موقع «بارسا يونيفرسال»، نقلًا عن صحيفة «سبورت»، أن برشلونة قد يحصل على دفعة مالية في سوق يناير بفضل اهتمام عدة أندية أوروبية بجناحه السابق عبد الصمد الزلزولي، ومن بينها أرسنال.",
  "وأوضح أن برشلونة يحتفظ بـ20% من قيمة أي بيع مستقبلي للاعب المغربي بعد انتقاله إلى ريال بيتيس في 2023، وأن أرسنال حدد الزلزولي كهدف بديل بعد الصعوبات التي واجهها في محاولة ضم أنطونيو نوسا من لايبزيغ، الذي يطلب النادي الألماني 130 مليون يورو مقابله.",
  "وأضاف أن شرط الجزاء في عقد الزلزولي مع بيتيس يبلغ 60 مليون يورو، وأن رحيله في يناير ليس مضمونًا لأن بيتيس لا يرغب في فقدان أحد أهم لاعبيه في منتصف الموسم، وأن رئيس النادي أنخل آرو أشار إلى أن النادي لن يقبل التفاوض بأقل من قيمة شرط الجزاء.",
  "وذكّر التقرير بأن الزلزولي انتقل من برشلونة إلى بيتيس في صيف 2023 مقابل 7.5 ملايين يورو، وأن برشلونة احتفظ في البداية بـ50% من قيمة أي بيع، قبل أن يحوّل 30% أخرى إلى بيتيس في فبراير 2025 ضمن الاتفاق الذي سهّل إنهاء إعارة فيتور روكي وانتقاله إلى بالميراس."
 ],
 "title_en": "Barcelona: Arsenal weigh up Abde Ezzalzouli, and the club keep 20% of any sale",
 "summary_en": "Barca Universal, citing SPORT, reported that Arsenal are considering a move for Abde Ezzalzouli of Real Betis as an alternative to Antonio Nusa, that Barcelona would benefit financially from any sale because they retain 20% of it, and that Betis do not intend to negotiate below the 60 million euro release clause.",
 "body_en": [
  "Barca Universal, citing SPORT, reported that Barcelona could receive a financial boost in the January window thanks to interest from several European clubs, Arsenal among them, in their former winger Abde Ezzalzouli.",
  "It said Barcelona retain 20% of any future sale of the Morocco international after his 2023 move to Real Betis, and that Arsenal have identified him as an alternative target after difficulties in their pursuit of Antonio Nusa of RB Leipzig, whom the German club value at 130 million euros.",
  "It added that Abde's release clause at Betis stands at 60 million euros, and that a January departure is far from guaranteed because Betis are reluctant to lose one of their key attacking players mid-season, with club president Angel Haro indicating the club would not negotiate below the release clause.",
  "The report recalled that Abde joined Betis from Barcelona in the summer of 2023 for 7.5 million euros, that Barcelona initially retained 50% of a future sale, and that they transferred another 30% to Betis in February 2025 as part of the agreement that facilitated the early end of Vitor Roque's loan and his move to Palmeiras."
 ],
 "title_fr": "Barcelone : Arsenal pense à Abde Ezzalzouli, et le club garde 20 % d'une vente",
 "summary_fr": "Le site Barca Universal, citant SPORT, rapporte qu'Arsenal envisage de recruter Abde Ezzalzouli du Real Betis comme alternative à Antonio Nusa, que le Barça profiterait financièrement d'une vente puisqu'il en conserve 20 %, et que le Betis n'entend pas négocier sous la clause libératoire de 60 millions d'euros.",
 "body_fr": [
  "Le site Barca Universal, citant SPORT, rapporte que le Barça pourrait recevoir un coup de pouce financier lors du mercato de janvier grâce à l'intérêt de plusieurs clubs européens, dont Arsenal, pour son ancien ailier Abde Ezzalzouli.",
  "Il indique que le Barça conserve 20 % d'une future vente de l'international marocain après son départ pour le Real Betis en 2023, et qu'Arsenal l'a identifié comme cible alternative après des difficultés dans sa poursuite d'Antonio Nusa, que Leipzig valorise à 130 millions d'euros.",
  "Il ajoute que la clause libératoire d'Abde au Betis s'élève à 60 millions d'euros, et qu'un départ en janvier est loin d'être acquis, le Betis étant réticent à perdre un attaquant important en pleine saison, son président Angel Haro ayant indiqué que le club ne négocierait pas sous la clause.",
  "Le site rappelle qu'Abde est arrivé au Betis en provenance du Barça à l'été 2023 pour 7,5 millions d'euros, que le Barça a d'abord conservé 50 % d'une future vente, avant de transférer 30 % supplémentaires au Betis en février 2025 dans le cadre de l'accord ayant facilité la fin du prêt de Vitor Roque et son départ à Palmeiras."
 ],
 "title_arz": "برشلونة: أرسنال بيفكر في عبد الصمد الزلزولي... والنادي محتفظ بـ20% من البيع",
 "summary_arz": "موقع «بارسا يونيفرسال» نقلًا عن صحيفة «سبورت» قال إن أرسنال بيفكر يضم عبد الصمد الزلزولي من ريال بيتيس كبديل لأنطونيو نوسا، وإن برشلونة هيستفيد ماليًا من أي بيع لأنه محتفظ بـ20% منه، مع تأكيد إن بيتيس مش ناوي يتفاوض بأقل من شرط الجزاء اللي قيمته 60 مليون يورو.",
 "body_arz": [
  "موقع «بارسا يونيفرسال»، نقلًا عن صحيفة «سبورت»، قال إن برشلونة ممكن ياخد دفعة مالية في سوق يناير بفضل اهتمام كذا نادي أوروبي بجناحه السابق عبد الصمد الزلزولي، ومنهم أرسنال.",
  "ووضّح إن برشلونة محتفظ بـ20% من قيمة أي بيع مستقبلي للاعب المغربي بعد انتقاله لريال بيتيس في 2023، وإن أرسنال حدد الزلزولي كهدف بديل بعد الصعوبات اللي واجهها في محاولة ضم أنطونيو نوسا من لايبزيغ، والنادي الألماني طالب 130 مليون يورو مقابله.",
  "وزاد إن شرط الجزاء في عقد الزلزولي مع بيتيس 60 مليون يورو، وإن رحيله في يناير مش مضمون لأن بيتيس مش عايز يخسر واحد من أهم لاعبيه في نص الموسم، وإن رئيس النادي أنخل آرو أشار إن النادي مش هيقبل يتفاوض بأقل من قيمة شرط الجزاء.",
  "والتقرير فكّر إن الزلزولي انتقل من برشلونة لبيتيس في صيف 2023 مقابل 7.5 مليون يورو، وإن برشلونة احتفظ في الأول بـ50% من قيمة أي بيع، قبل ما يحوّل 30% كمان لبيتيس في فبراير 2025 ضمن الاتفاق اللي سهّل إنهاء إعارة فيتور روكي وانتقاله لبالميراس."
 ],
 "title_ary": "برشلونة: أرسنال كيفكر في عبد الصمد الزلزولي... والنادي محتفظ بـ20% من البيع",
 "summary_ary": "موقع «بارسا يونيفرسال» نقلًا على صحيفة «سبورت» قال بلي أرسنال كيفكر يضم عبد الصمد الزلزولي من ريال بيتيس كبديل لأنطونيو نوسا، وبلي برشلونة غادي يستافد ماليًا من أي بيع حيت محتفظ بـ20% منو، مع تأكيد بلي بيتيس ماشي ناوي يتفاوض بأقل من شرط الجزاء اللي قيمتو 60 مليون يورو.",
 "body_ary": [
  "موقع «بارسا يونيفرسال»، نقلًا على صحيفة «سبورت»، قال بلي برشلونة ممكن ياخد دفعة مالية فسوق يناير بفضل اهتمام كذا نادي أوروبي بجناحو السابق عبد الصمد الزلزولي، ومنهم أرسنال.",
  "ووضّح بلي برشلونة محتفظ بـ20% من قيمة أي بيع مستقبلي للاعب المغربي من بعد انتقالو لريال بيتيس ف2023، وبلي أرسنال حدد الزلزولي كهدف بديل من بعد الصعوبات اللي واجهها فمحاولة ضم أنطونيو نوسا من لايبزيغ، والنادي الألماني طالب 130 مليون يورو مقابلو.",
  "وزاد بلي شرط الجزاء فعقد الزلزولي مع بيتيس 60 مليون يورو، وبلي رحيلو فيناير ماشي مضمون حيت بيتيس ماشي باغي يخسر واحد من أهم لاعبينو فنص الموسم، وبلي رئيس النادي أنخل آرو أشار بلي النادي ما غادي يقبلش يتفاوض بأقل من قيمة شرط الجزاء.",
  "والتقرير ذكّر بلي الزلزولي انتقل من برشلونة لبيتيس فصيف 2023 مقابل 7.5 مليون يورو، وبلي برشلونة احتفظ فالأول بـ50% من قيمة أي بيع، قبل ما يحول 30% أخرى لبيتيس ففبراير 2025 ضمن الاتفاق اللي سهّل إنهاء إعارة فيتور روكي وانتقالو لبالميراس."
 ],
 "title_arq": "برشلونة: أرسنال يفكر في عبد الصمد الزلزولي... والنادي محتفظ بـ20% من البيع",
 "summary_arq": "موقع «بارسا يونيفرسال» نقلًا على صحيفة «سبورت» قال بلي أرسنال يفكر يضم عبد الصمد الزلزولي من ريال بيتيس كبديل لأنطونيو نوسا، وبلي برشلونة غادي يستافد ماليًا من أي بيع حيت محتفظ بـ20% منو، مع تأكيد بلي بيتيس ماشي ناوي يتفاوض بأقل من شرط الجزاء اللي قيمتو 60 مليون يورو.",
 "body_arq": [
  "موقع «بارسا يونيفرسال»، نقلًا على صحيفة «سبورت»، قال بلي برشلونة ممكن ياخد دفعة مالية في سوق جانفي بفضل اهتمام كذا نادي أوروبي بجناحو السابق عبد الصمد الزلزولي، ومنهم أرسنال.",
  "ووضّح بلي برشلونة محتفظ بـ20% من قيمة أي بيع مستقبلي للاعب المغربي من بعد انتقالو لريال بيتيس في 2023، وبلي أرسنال حدد الزلزولي كهدف بديل من بعد الصعوبات اللي واجهها في محاولة ضم أنطونيو نوسا من لايبزيغ، والنادي الألماني طالب 130 مليون يورو مقابلو.",
  "وزاد بلي شرط الجزاء في عقد الزلزولي مع بيتيس 60 مليون يورو، وبلي رحيلو في جانفي ماشي مضمون حيت بيتيس ماشي باغي يخسر واحد من أهم لاعبينو في نص الموسم، وبلي رئيس النادي أنخل آرو أشار بلي النادي ما غادي يقبلش يتفاوض بأقل من قيمة شرط الجزاء.",
  "والتقرير ذكّر بلي الزلزولي انتقل من برشلونة لبيتيس في صيف 2023 مقابل 7.5 مليون يورو، وبلي برشلونة احتفظ في الأول بـ50% من قيمة أي بيع، قبل ما يحول 30% أخرى لبيتيس في فبراير 2025 ضمن الاتفاق اللي سهّل إنهاء إعارة فيتور روكي وانتقالو لبالميراس."
 ],
}

d['news'].insert(0, art)
d['photos']['cn411'] = {
 "src": "photos/cn411.jpg",
 "alt": "عبد الصمد الزلزولي بقميص المنتخب المغربي",
 "pos": "50% 30%",
 "who": "عبد الصمد الزلزولي (رقم 15) بقميص المنتخب المغربي",
 "who_en": "Abde Ezzalzouli (15) in Morocco colours",
 "who_fr": "Abde Ezzalzouli (15) sous le maillot du Maroc",
 "author": "A.Nawfel",
 "author_en": "A.Nawfel",
 "license": "CC BY 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:Abde_Ezzalzouli.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
