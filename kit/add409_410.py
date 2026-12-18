import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

a409 = {
 "id": "409",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T12:38:54Z",
 "photo": "cn409",
 "source": "«مانجينغ بارسا» نقلًا عن بيان النادي",
 "title": "كأس الملك: برشلونة يواجه سبورتنغ خيخون خارج أرضه في ثمن النهائي",
 "summary": "ذكر موقع «مانجينغ بارسا» نقلًا عن بيان النادي أن قرعة ثمن نهائي كأس الملك أوقعت برشلونة مع سبورتنغ خيخون، وأن المباراة ستُقام على ملعب «إل مولينون» في الفترة بين 5 و7 يناير 2027 من مباراة واحدة، بعد أن تجاوز برشلونة ريال سرقسطة 3-0 في الدور السابق.",
 "body": [
  "ذكر موقع «مانجينغ بارسا»، نقلًا عن بيان النادي، أن قرعة ثمن نهائي كأس الملك التي أُجريت يوم الجمعة أوقعت برشلونة مع سبورتنغ خيخون من الدرجة الثانية، في مباراة ستُقام على ملعب «إل مولينون» في شمال إسبانيا.",
  "وأوضح أن برشلونة تجاوز ريال سرقسطة بفوزه 3-0 في دور الـ32، وأن سبورتنغ خيخون بلغ ثمن النهائي بإخراجه قادش في الدور السابق.",
  "وبحسب قواعد الاتحاد الإسباني، أُبعد المشاركون الأربعة في كأس السوبر الإسباني، وهم برشلونة وريال مدريد وأتلتيكو مدريد وريال سوسيداد، عن مواجهة بعضهم حتى ربع النهائي، ووُوجهوا بأندية من الدرجات الأدنى.",
  "وأشار الموقع إلى أن قائمة المنافسين المحتملين لبرشلونة ضمت أندية من الدرجة الثالثة هي يوروبا وأنتقيرا ورايو ماخاداهوندا، وأندية من الدرجة الثانية هي كاستيون وسبورتنغ خيخون وتينيريفي.",
  "وأضاف أن مباريات ثمن النهائي ستُقام بين 5 و7 يناير 2027 من مباراة واحدة لا ذهاب وإياب، وأن هذا الدور سيشهد إدخال تقنية الفيديو في المسابقة."
 ],
 "title_en": "Copa del Rey: Barcelona face Sporting Gijon away in the round of 16",
 "summary_en": "Managing Barca, citing the club's statement, reported that the Copa del Rey round-of-16 draw paired Barcelona with second-tier Sporting Gijon, with the single-leg tie at El Molinon between 5 and 7 January 2027, after Barcelona beat Real Zaragoza 3-0 in the previous round.",
 "body_en": [
  "Managing Barca, citing the club's statement, reported that Friday's Copa del Rey round-of-16 draw paired Barcelona with second-tier Sporting Gijon, in a match to be played at El Molinon in northern Spain.",
  "It said Barcelona came through the round of 32 by beating Real Zaragoza 3-0, and that Sporting Gijon reached the last 16 by eliminating Cadiz in the previous round.",
  "Under Spanish federation rules, the four Spanish Super Cup participants - Barcelona, Real Madrid, Atletico Madrid and Real Sociedad - were kept apart until the quarter-finals and matched with clubs from the lower divisions.",
  "The site noted that Barcelona's pool of potential opponents included third-tier sides Europa, Antequera and Rayo Majadahonda, and second-tier clubs Castellon, Sporting Gijon and Tenerife.",
  "It added that the round-of-16 ties will be played between 5 and 7 January 2027 as single matches rather than two legs, and that the round marks the introduction of VAR in the competition."
 ],
 "title_fr": "Coupe du Roi : Barcelone affrontera Gijón à l'extérieur en huitièmes de finale",
 "summary_fr": "Le site Managing Barca, citant le communiqué du club, rapporte que le tirage des huitièmes de finale de la Coupe du Roi a opposé Barcelone à Gijón, pensionnaire de deuxième division, avec un match sec à El Molinón entre le 5 et le 7 janvier 2027, après la victoire 3-0 du Barça contre Saragosse au tour précédent.",
 "body_fr": [
  "Le site Managing Barca, citant le communiqué du club, rapporte que le tirage des huitièmes de finale de la Coupe du Roi effectué vendredi a opposé Barcelone à Gijón, club de deuxième division, dans un match qui se jouera à El Molinón, dans le nord de l'Espagne.",
  "Il indique que le Barça a passé les seizièmes en battant Saragosse 3-0, et que Gijón a atteint les huitièmes en éliminant Cadix au tour précédent.",
  "Selon le règlement de la fédération espagnole, les quatre participants à la Supercoupe d'Espagne - Barcelone, le Real Madrid, l'Atlético et la Real Sociedad - ont été séparés jusqu'aux quarts de finale et opposés à des clubs des divisions inférieures.",
  "Le site précise que la liste des adversaires possibles du Barça comprenait les clubs de troisième division Europa, Antequera et Rayo Majadahonda, et ceux de deuxième division Castellon, Gijón et Tenerife.",
  "Il ajoute que les huitièmes se joueront entre le 5 et le 7 janvier 2027 en match unique et non en aller-retour, et que ce tour marque l'introduction de l'assistance vidéo dans la compétition."
 ],
 "title_arz": "كأس الملك: برشلونة قدام سبورتنغ خيخون بره أرضه في ثمن النهائي",
 "summary_arz": "موقع «مانجينغ بارسا» نقلًا عن بيان النادي قال إن قرعة ثمن نهائي كأس الملك حطت برشلونة قدام سبورتنغ خيخون، وإن الماتش هيتلعب على ملعب «إل مولينون» بين 5 و7 يناير 2027 من ماتش واحد، بعد ما برشلونة عدى ريال سرقسطة 3-0 في الدور اللي فات.",
 "body_arz": [
  "موقع «مانجينغ بارسا»، نقلًا عن بيان النادي، قال إن قرعة ثمن نهائي كأس الملك اللي اتعملت يوم الجمعة حطت برشلونة قدام سبورتنغ خيخون من الدرجة التانية، في ماتش هيتلعب على ملعب «إل مولينون» في شمال إسبانيا.",
  "ووضّح إن برشلونة عدى ريال سرقسطة بفوزه 3-0 في دور الـ32، وإن سبورتنغ خيخون وصل لثمن النهائي بإخراجه قادش في الدور اللي فات.",
  "وحسب قواعد الاتحاد الإسباني، المشاركين الأربعة في كأس السوبر الإسباني، وهم برشلونة وريال مدريد وأتلتيكو مدريد وريال سوسيداد، اتبعدوا عن مواجهة بعض لحد ربع النهائي، واتواجهوا بأندية من الدرجات الأدنى.",
  "والموقع أشار إن لستة المنافسين المحتملين لبرشلونة ضمت أندية من الدرجة التالتة هي يوروبا وأنتقيرا ورايو ماخاداهوندا، وأندية من الدرجة التانية هي كاستيون وسبورتنغ خيخون وتينيريفي.",
  "وزاد إن ماتشات ثمن النهائي هتتلعب بين 5 و7 يناير 2027 من ماتش واحد مش ذهاب وإياب، وإن الدور ده هيشهد إدخال تقنية الفيديو في البطولة."
 ],
 "title_ary": "كأس الملك: برشلونة قدام سبورتنغ خيخون برا أرضو في ثمن النهائي",
 "summary_ary": "موقع «مانجينغ بارسا» نقلًا على بيان النادي قال بلي قرعة ثمن نهائي كأس الملك حطات برشلونة قدام سبورتنغ خيخون، وبلي الماتش غادي يتلعب فملعب «إل مولينون» بين 5 و7 يناير 2027 من ماتش واحد، من بعد ما برشلونة داز ريال سرقسطة 3-0 فالدورة اللي فاتت.",
 "body_ary": [
  "موقع «مانجينغ بارسا»، نقلًا على بيان النادي، قال بلي قرعة ثمن نهائي كأس الملك اللي تدارت نهار الجمعة حطات برشلونة قدام سبورتنغ خيخون من الدرجة الثانية، فماتش غادي يتلعب فملعب «إل مولينون» فشمال إسبانيا.",
  "ووضّح بلي برشلونة داز ريال سرقسطة بفوزو 3-0 فدور الـ32، وبلي سبورتنغ خيخون وصل لثمن النهائي بخراجو قادش فالدورة اللي فاتت.",
  "وحسب قواعد الاتحاد الإسباني، المشاركين الأربعة فكأس السوبر الإسباني، وهما برشلونة وريال مدريد وأتلتيكو مدريد وريال سوسيداد، تبعدو على مواجهة بعضهم حتى ربع النهائي، وتواجهو بأندية من الدرجات الدنيا.",
  "والموقع أشار بلي لائحة المنافسين المحتملين لبرشلونة ضمات أندية من الدرجة التالتة هي يوروبا وأنتقيرا ورايو ماخاداهوندا، وأندية من الدرجة الثانية هي كاستيون وسبورتنغ خيخون وتينيريفي.",
  "وزاد بلي ماتشات ثمن النهائي غادي يتلعبو بين 5 و7 يناير 2027 من ماتش واحد ماشي ذهاب وإياب، وبلي هاد الدور غادي يشهد إدخال تقنية الفيديو فالبطولة."
 ],
 "title_arq": "كأس الملك: برشلونة قدام سبورتنغ خيخون برا أرضو في ثمن النهائي",
 "summary_arq": "موقع «مانجينغ بارسا» نقلًا على بيان النادي قال بلي قرعة ثمن نهائي كأس الملك حطات برشلونة قدام سبورتنغ خيخون، وبلي الماتش غادي يتلعب في ملعب «إل مولينون» بين 5 و7 يناير 2027 من ماتش واحد، من بعد ما برشلونة داز ريال سرقسطة 3-0 في الدورة اللي فاتت.",
 "body_arq": [
  "موقع «مانجينغ بارسا»، نقلًا على بيان النادي، قال بلي قرعة ثمن نهائي كأس الملك اللي تدارت نهار الجمعة حطات برشلونة قدام سبورتنغ خيخون من الدرجة الثانية، في ماتش غادي يتلعب في ملعب «إل مولينون» في شمال إسبانيا.",
  "ووضّح بلي برشلونة داز ريال سرقسطة بفوزو 3-0 في دور الـ32، وبلي سبورتنغ خيخون وصل لثمن النهائي بخراجو قادش في الدورة اللي فاتت.",
  "وحسب قواعد الاتحاد الإسباني، المشاركين الأربعة في كأس السوبر الإسباني، وهما برشلونة وريال مدريد وأتلتيكو مدريد وريال سوسيداد، تبعدو على مواجهة بعضهم حتى ربع النهائي، وتواجهو بأندية من الدرجات الدنيا.",
  "والموقع أشار بلي لائحة المنافسين المحتملين لبرشلونة ضمات أندية من الدرجة التالتة هي يوروبا وأنتقيرا ورايو ماخاداهوندا، وأندية من الدرجة الثانية هي كاستيون وسبورتنغ خيخون وتينيريفي.",
  "وزاد بلي ماتشات ثمن النهائي غادي يتلعبو بين 5 و7 يناير 2027 من ماتش واحد ماشي ذهاب وإياب، وبلي هاد الدور غادي يشهد إدخال تقنية الفيديو في البطولة."
 ],
}

a410 = {
 "id": "410",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T12:34:00Z",
 "photo": "cn410",
 "source": "«ون فوتبول»",
 "title": "دوري أبطال أوروبا للسيدات: برشلونة ينتظر بنفيكا أو مانشستر سيتي في ربع النهائي",
 "summary": "ذكر موقع «ون فوتبول» أن قرعة الأدوار الإقصائية لدوري أبطال أوروبا للسيدات في طريقه إلى وارسو 2027 وضعت برشلونة في ربع النهائي مباشرة بوصفه المصنف الرابع، حيث ينتظر الفائز من مواجهة بنفيكا ومانشستر سيتي، وأن ريال مدريد سيلعب الملحق أمام روما ومن ثم تشيلسي، ما يعني غياب الكلاسيكو عن ربع النهائي.",
 "body": [
  "ذكر موقع «ون فوتبول» أن قرعة الأدوار الإقصائية لدوري أبطال أوروبا للسيدات في طريقه إلى وارسو 2027 وضعت الناديين الإسبانيين في طرفين مختلفين من جدول البطولة.",
  "وأوضح أن برشلونة، المصنف الرابع، تجاوز دور الملحق وسيلعب ربع النهائي مباشرة، حيث ينتظر الفائز من مواجهة بنفيكا (الحادي عشر) ومانشستر سيتي (السادس)، وأنه في حال بلوغ نصف النهائي قد يواجه أولمبيك ليون (الأول) أو الفائز من باريس إف سي ويوفنتوس.",
  "وأشار إلى أن ريال مدريد، المصنف الخامس، سيبدأ الملحق بميزة لعب مباراة الإياب على أرضه أمام روما التي أنهت دور المجموعات في المركز الثاني عشر.",
  "وأضاف أنه في حال تأهل ريال مدريد فلن يكون هناك كلاسيكو في ربع النهائي، لأنه سيواجه تشيلسي التي أنهت في المركز الثالث وضمنت مكانها في الدور التالي، وأن باريس سان جيرمان وأرسنال وبايرن ميونخ في الطرف نفسه من الجدول."
 ],
 "title_en": "Women's Champions League: Barcelona await Benfica or Manchester City in the quarter-finals",
 "summary_en": "OneFootball reported that the Women's Champions League knockout draw on the road to Warsaw 2027 put Barcelona straight into the quarter-finals as fourth seeds, where they await the winners of Benfica against Manchester City, and that Real Madrid will play the play-off against Roma and then Chelsea, meaning no Clasico in the quarter-finals.",
 "body_en": [
  "OneFootball reported that the Women's Champions League knockout draw on the road to Warsaw 2027 placed the two Spanish clubs on opposite sides of the bracket.",
  "It said Barcelona, fourth seeds, skip the play-off round and go straight into the quarter-finals, where they await the winners of Benfica (11th) against Manchester City (6th), and that if they reach the semi-finals they could face top-ranked Lyon or the winners of Paris FC against Juventus.",
  "It noted that Real Madrid, fifth seeds, begin the play-off with the advantage of playing the second leg at home against a Roma side that finished 12th in the group stage.",
  "It added that if Real Madrid get through there will be no Clasico in the quarter-finals, because they would face Chelsea, who finished third and have already secured their place in the next round, with Paris Saint-Germain, Arsenal and Bayern Munich also on that side of the bracket."
 ],
 "title_fr": "Ligue des champions féminine : Barcelone attend Benfica ou Manchester City en quarts",
 "summary_fr": "Le site OneFootball rapporte que le tirage des phases finales de la Ligue des champions féminine vers Varsovie 2027 a placé Barcelone directement en quarts de finale en tant que quatrième tête de série, où il attend le vainqueur de Benfica-Manchester City, et que le Real Madrid jouera le barrage contre la Roma puis Chelsea, ce qui exclut un Clasico en quarts.",
 "body_fr": [
  "Le site OneFootball rapporte que le tirage des phases finales de la Ligue des champions féminine vers Varsovie 2027 a placé les deux clubs espagnols dans deux parties opposées du tableau.",
  "Il indique que Barcelone, quatrième tête de série, évite le tour de barrage et accède directement aux quarts de finale, où il attend le vainqueur de Benfica (11e) contre Manchester City (6e), et qu'en cas de qualification pour les demi-finales il pourrait affronter Lyon (1er) ou le vainqueur de Paris FC-Juventus.",
  "Il précise que le Real Madrid, cinquième tête de série, abordera le barrage avec l'avantage de jouer le match retour à domicile contre une Roma qui a terminé 12e de la phase de groupes.",
  "Il ajoute que si le Real Madrid passe, il n'y aura pas de Clasico en quarts, car il affronterait Chelsea, troisième et déjà qualifié pour le tour suivant, le PSG, Arsenal et le Bayern Munich se trouvant également de ce côté du tableau."
 ],
 "title_arz": "دوري أبطال أوروبا للسيدات: برشلونة مستني بنفيكا أو مانشستر سيتي في ربع النهائي",
 "summary_arz": "موقع «ون فوتبول» قال إن قرعة الأدوار الإقصائية لدوري أبطال أوروبا للسيدات في طريقه لوارسو 2027 حطت برشلونة في ربع النهائي على طول بوصفه المصنف الرابع، وهناك مستني الفايز من بنفيكا ومانشستر سيتي، وإن ريال مدريد هيلعب الملحق قدام روما وبعدها تشيلسي، وده معناه غياب الكلاسيكو عن ربع النهائي.",
 "body_arz": [
  "موقع «ون فوتبول» قال إن قرعة الأدوار الإقصائية لدوري أبطال أوروبا للسيدات في طريقه لوارسو 2027 حطت الناديين الإسبانيين في طرفين مختلفين من جدول البطولة.",
  "ووضّح إن برشلونة، المصنف الرابع، عدى دور الملحق وهيلعب ربع النهائي على طول، وهناك مستني الفايز من مواجهة بنفيكا (الـ11) ومانشستر سيتي (الـ6)، وإنه في حالة وصوله لنص النهائي ممكن يواجه أولمبيك ليون (الأول) أو الفايز من باريس إف سي ويوفنتوس.",
  "وأشار إن ريال مدريد، المصنف الخامس، هيبدأ الملحق بميزة لعب ماتش الإياب على أرضه قدام روما اللي خلصت دور المجموعات في المركز الـ12.",
  "وزاد إنه في حالة تأهل ريال مدريد مش هيكون فيه كلاسيكو في ربع النهائي، لأنه هيواجه تشيلسي اللي خلصت في المركز التالت وضمنت مكانها في الدور الجاي، وإن باريس سان جيرمان وأرسنال وبايرن ميونخ في نفس الطرف من الجدول."
 ],
 "title_ary": "دوري أبطال أوروبا للسيدات: برشلونة كيتسنى بنفيكا ولا مانشستر سيتي فروبع النهائي",
 "summary_ary": "موقع «ون فوتبول» قال بلي قرعة الأدوار الإقصائية لدوري أبطال أوروبا للسيدات فالطريق لوارسو 2027 حطات برشلونة فروبع النهائي نيشان بوصفو المصنف الرابع، وتما كيتسنى الفايز من بنفيكا ومانشستر سيتي، وبلي ريال مدريد غادي يلعب الملحق قدام روما ومن بعد تشيلسي، وهادشي كيعني غياب الكلاسيكو من ربع النهائي.",
 "body_ary": [
  "موقع «ون فوتبول» قال بلي قرعة الأدوار الإقصائية لدوري أبطال أوروبا للسيدات فالطريق لوارسو 2027 حطات الناديين الإسبانيين فجوج أطراف مختلفين من جدول البطولة.",
  "ووضّح بلي برشلونة، المصنف الرابع، داز دور الملحق وغادي يلعب ربع النهائي نيشان، وتما كيتسنى الفايز من مواجهة بنفيكا (الـ11) ومانشستر سيتي (الـ6)، وبلي إلا وصل لنص النهائي ممكن يواجه أولمبيك ليون (الأول) ولا الفايز من باريس إف سي ويوفنتوس.",
  "وأشار بلي ريال مدريد، المصنف الخامس، غادي يبدا الملحق بميزة لعب ماتش الإياب فأرضو قدام روما اللي سدات دور المجموعات فالمركز الـ12.",
  "وزاد بلي إلا تأهل ريال مدريد ماشي غادي يكون كلاسيكو فروبع النهائي، حيت غادي يواجه تشيلسي اللي سدات فالثالث وضمنات بلاصتها فالدورة الجاية، وبلي باريس سان جيرمان وأرسنال وبايرن ميونخ فنفس الطرف من الجدول."
 ],
 "title_arq": "دوري أبطال أوروبا للسيدات: برشلونة يتسنى بنفيكا ولا مانشستر سيتي في ربع النهائي",
 "summary_arq": "موقع «ون فوتبول» قال بلي قرعة الأدوار الإقصائية لدوري أبطال أوروبا للسيدات في الطريق لوارسو 2027 حطات برشلونة في ربع النهائي نيشان بوصفو المصنف الرابع، وتما يتسنى الفايز من بنفيكا ومانشستر سيتي، وبلي ريال مدريد غادي يلعب الملحق قدام روما ومن بعد تشيلسي، وهادشي يعطي غياب الكلاسيكو من ربع النهائي.",
 "body_arq": [
  "موقع «ون فوتبول» قال بلي قرعة الأدوار الإقصائية لدوري أبطال أوروبا للسيدات في الطريق لوارسو 2027 حطات الناديين الإسبانيين في زوج أطراف مختلفين من جدول البطولة.",
  "ووضّح بلي برشلونة، المصنف الرابع، داز دور الملحق وغادي يلعب ربع النهائي نيشان، وتما يتسنى الفايز من مواجهة بنفيكا (الـ11) ومانشستر سيتي (الـ6)، وبلي إذا وصل لنص النهائي ممكن يواجه أولمبيك ليون (الأول) ولا الفايز من باريس إف سي ويوفنتوس.",
  "وأشار بلي ريال مدريد، المصنف الخامس، غادي يبدا الملحق بميزة لعب ماتش الإياب في أرضو قدام روما اللي سدات دور المجموعات في المركز الـ12.",
  "وزاد بلي إذا تأهل ريال مدريد ماشي غادي يكون كلاسيكو في ربع النهائي، حيت غادي يواجه تشيلسي اللي سدات في الثالث وضمنات بلاصتها في الدورة الجاية، وبلي باريس سان جيرمان وأرسنال وبايرن ميونخ في نفس الطرف من الجدول."
 ],
}

d['news'][0:0] = [a409, a410]
d['photos']['cn409'] = {
 "src": "photos/cn409.jpg",
 "alt": "ملعب إل مولينون في خيخون",
 "pos": "50% 50%",
 "who": "ملعب إل مولينون في خيخون",
 "who_en": "El Molinon stadium in Gijon",
 "who_fr": "Le stade El Molinon à Gijon",
 "author": "Zarz",
 "author_en": "Zarz",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:El_Molin%C3%B3n_Sporting-Oviedo_2017-18.jpg",
}
d['photos']['cn410'] = {
 "src": "photos/cn410.jpg",
 "alt": "ملعب يوهان كرويف حيث يلعب فريق برشلونة النسائي، صورة توضيحية",
 "pos": "50% 50%",
 "who": "ملعب يوهان كرويف حيث يلعب فريق برشلونة النسائي (صورة توضيحية)",
 "who_en": "The Johan Cruyff stadium, home of Barcelona Femeni (illustrative photo)",
 "who_fr": "Le stade Johan Cruyff, où joue le Barça féminin (photo d’illustration)",
 "author": "Enric",
 "author_en": "Enric",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:068_Ciutat_Esportiva_Joan_Gamper,_Futbol_Club_Barcelona_(Sant_Joan_Desp%C3%AD),_estadi_Johan_Cruyff.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first ids', [n['id'] for n in d['news'][:3]])
