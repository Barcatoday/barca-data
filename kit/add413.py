import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "413",
 "category": "مباريات",
 "date": "الجمعة 18 ديسمبر 2026",
 "at": "2026-12-18T13:40:00Z",
 "photo": "cn413",
 "source": "«ماركا» نقلًا عن «بارسا يونيفرسال»",
 "title": "خيخون عن مواجهة برشلونة: «هم الفريق الأفضل حالًا في الكرة الإسبانية»",
 "summary": "ذكر موقع «بارسا يونيفرسال» نقلًا عن «ماركا» أن خوسيه ريسترا، الرئيس التنفيذي لسبورتنغ خيخون، قال إن برشلونة هو الفريق الأفضل حالًا في كرة القدم الإسبانية، وإن بين الناديين روابط قوية بأسماء مثل كيني ولويس إنريكي وأبيلاردو، وإنه لمن دواعي سرورهم استقباله في «إل مولينون».",
 "body": [
  "ذكر موقع «بارسا يونيفرسال»، نقلًا عن «ماركا»، أن قرعة ثمن نهائي كأس الملك التي أوقعت سبورتنغ خيخون مع برشلونة تابعت مباشرة في أكاديمية «ماريو» الخاصة بالنادي، حيث كان الفريق مجتمعًا بعد حصة استرجاع عقب فوزه 4-2 على قادش.",
  "وأضاف أن خوسيه ريسترا، الرئيس التنفيذي للنادي الأستوري، قال لإذاعة «ماركا أستورياس» عن المواجهة: «هم الفريق الأفضل حالًا في كرة القدم الإسبانية. هناك روابط قوية هنا، بلاعبين مثل كيني ولويس إنريكي وأبيلاردو. تجمعنا علاقة رائعة، ومن دواعي سرورنا أن نستقبلهم».",
  "وذكّر التقرير بأن برشلونة سيعود إلى «إل مولينون» بعد أكثر من عقد من آخر زيارة له، وأن الفريقين سيلتقيان في ثمن النهائي بين 5 و7 يناير 2027 من مباراة واحدة، بعد أن تجاوز برشلونة ريال سرقسطة 3-0.",
  "وأشار إلى أن القرعة أُجريت وفق لائحة كأس الملك التي تمنع الفرق الأربعة المشاركة في كأس السوبر الإسباني من مواجهة بعضها قبل ربع النهائي."
 ],
 "title_en": "Gijon on facing Barcelona: they are the team in best form in Spanish football",
 "summary_en": "Barca Universal, citing MARCA, reported that Sporting Gijon's executive chairman Jose Riestra said Barcelona are the team in the best form in Spanish football, that strong ties link the two clubs through names such as Quini, Luis Enrique and Abelardo, and that it is a pleasure to welcome them to El Molinon.",
 "body_en": [
  "Barca Universal, citing MARCA, reported that the Copa del Rey round-of-16 draw pairing Sporting Gijon with Barcelona was followed live at the club's Mareo academy, where the squad had gathered after a recovery session following their 4-2 win over Cadiz.",
  "It said Jose Riestra, the Asturian club's executive chairman, told Radio MARCA Asturias of the tie: 'They're the team in the best form in Spanish football. There are strong ties here, with players like Quini, Luis Enrique and Abelardo. We share a great bond. It's a real pleasure to be able to welcome them.'",
  "The report recalled that Barcelona return to El Molinon more than a decade after their last visit, and that the two sides meet in the round of 16 between 5 and 7 January 2027 as a single match, after Barcelona beat Real Zaragoza 3-0.",
  "It noted that the draw was held under the Copa del Rey rules that prevent the four Spanish Super Cup participants from facing each other before the quarter-finals."
 ],
 "title_fr": "Gijón sur le tirage face au Barça : « C'est l'équipe en meilleure forme du football espagnol »",
 "summary_fr": "Le site Barca Universal, citant MARCA, rapporte que le président exécutif de Gijón, José Riestra, a déclaré que Barcelone est l'équipe en meilleure forme du football espagnol, que de forts liens unissent les deux clubs à travers des noms comme Quini, Luis Enrique et Abelardo, et que c'est un plaisir de les accueillir à El Molinón.",
 "body_fr": [
  "Le site Barca Universal, citant MARCA, rapporte que le tirage des huitièmes de finale de la Coupe du Roi, qui a opposé Gijón à Barcelone, a été suivi en direct à l'académie Mareo du club, où l'équipe s'était réunie après une séance de récupération suivant sa victoire 4-2 contre Cadix.",
  "Il indique que José Riestra, président exécutif du club asturien, a déclaré à Radio MARCA Asturias à propos de cette confrontation : « C'est l'équipe en meilleure forme du football espagnol. Il y a de forts liens ici, avec des joueurs comme Quini, Luis Enrique et Abelardo. Nous partageons un grand lien. C'est un réel plaisir de pouvoir les accueillir. »",
  "Le site rappelle que le Barça revient à El Molinón plus de dix ans après sa dernière visite, et que les deux équipes se retrouveront en huitièmes entre le 5 et le 7 janvier 2027 en match unique, après la victoire 3-0 du Barça contre Saragosse.",
  "Il note que le tirage a été effectué selon le règlement de la Coupe du Roi qui empêche les quatre participants à la Supercoupe d'Espagne de s'affronter avant les quarts de finale."
 ],
 "title_arz": "خيخون عن ماتش برشلونة: «هما الفريق الأحسن حالًا في الكورة الإسبانية»",
 "summary_arz": "موقع «بارسا يونيفرسال» نقلًا عن «ماركا» قال إن خوسيه ريسترا، الرئيس التنفيذي لسبورتنغ خيخون، قال إن برشلونة هو الفريق الأحسن حالًا في كورة القدم الإسبانية، وإن بين الناديين روابط قوية بأسماء زي كيني ولويس إنريكي وأبيلاردو، وإنه من دواعي سرورهم يستقبلوه في «إل مولينون».",
 "body_arz": [
  "موقع «بارسا يونيفرسال»، نقلًا عن «ماركا»، قال إن قرعة ثمن نهائي كأس الملك اللي حطت سبورتنغ خيخون قدام برشلونة اتابعت مباشر في أكاديمية «ماريو» بتاعة النادي، حيث كان الفريق متجمع بعد حصة استرجاع بعد فوزه 4-2 على قادش.",
  "وزاد إن خوسيه ريسترا، الرئيس التنفيذي للنادي الأستوري، قال لإذاعة «ماركا أستورياس» عن المواجهة: «هما الفريق الأحسن حالًا في كورة القدم الإسبانية. فيه روابط قوية هنا، بلاعيبة زي كيني ولويس إنريكي وأبيلاردو. بينا علاقة حلوة، ومن دواعي سرورنا نستقبلهم».",
  "والتقرير فكّر إن برشلونة هيرجع لـ«إل مولينون» بعد أكتر من عقد من آخر زيارة، وإن الفريقين هيتقابلوا في ثمن النهائي بين 5 و7 يناير 2027 من ماتش واحد، بعد ما برشلونة عدى ريال سرقسطة 3-0.",
  "وأشار إن القرعة اتعملت حسب لائحة كأس الملك اللي بتمنع الفرق الأربعة المشاركة في كأس السوبر الإسباني من مواجهة بعضها قبل ربع النهائي."
 ],
 "title_ary": "خيخون على ماتش برشلونة: «هوما الفريق الأحسن فالحال فالكورة الإسبانية»",
 "summary_ary": "موقع «بارسا يونيفرسال» نقلًا على «ماركا» قال بلي خوسيه ريسترا، الرئيس التنفيذي لسبورتنغ خيخون، قال بلي برشلونة هو الفريق الأحسن فالحال فكورة القدم الإسبانية، وبلي بين الناديين روابط قوية بأسماء بحال كيني ولويس إنريكي وأبيلاردو، وبلي من دواعي سرورهم يستقبلوه ف«إل مولينون».",
 "body_ary": [
  "موقع «بارسا يونيفرسال»، نقلًا على «ماركا»، قال بلي قرعة ثمن نهائي كأس الملك اللي حطات سبورتنغ خيخون قدام برشلونة تتبعات مباشر فأكاديمية «ماريو» ديال النادي، حيت كان الفريق متجمع من بعد حصة استرجاع من بعد فوزو 4-2 على قادش.",
  "وزاد بلي خوسيه ريسترا، الرئيس التنفيذي للنادي الأستوري، قال لإذاعة «ماركا أستورياس» على المواجهة: «هوما الفريق الأحسن فالحال فكورة القدم الإسبانية. كاينين روابط قوية هنا، بلاعبين بحال كيني ولويس إنريكي وأبيلاردو. بينا علاقة زوينة، ومن دواعي سرورنا نستقبلوهم».",
  "والتقرير ذكّر بلي برشلونة غادي يرجع ل«إل مولينون» من بعد أكثر من عقد من آخر زيارة، وبلي الفريقين غادي يتلاقاو فثمن النهائي بين 5 و7 يناير 2027 من ماتش واحد، من بعد ما برشلونة داز ريال سرقسطة 3-0.",
  "وأشار بلي القرعة تدارت حسب لائحة كأس الملك اللي كتمنع الفرق الربعة المشاركة فكأس السوبر الإسباني من مواجهة بعضهم قبل ربع النهائي."
 ],
 "title_arq": "خيخون على ماتش برشلونة: «هوما الفريق الأحسن في الحال في الكورة الإسبانية»",
 "summary_arq": "موقع «بارسا يونيفرسال» نقلًا على «ماركا» قال بلي خوسيه ريسترا، الرئيس التنفيذي لسبورتنغ خيخون، قال بلي برشلونة هو الفريق الأحسن في الحال في كورة القدم الإسبانية، وبلي بين الناديين روابط قوية بأسماء بحال كيني ولويس إنريكي وأبيلاردو، وبلي من دواعي سرورهم يستقبلوه في «إل مولينون».",
 "body_arq": [
  "موقع «بارسا يونيفرسال»، نقلًا على «ماركا»، قال بلي قرعة ثمن نهائي كأس الملك اللي حطات سبورتنغ خيخون قدام برشلونة تتبعات مباشر في أكاديمية «ماريو» تاع النادي، حيت كان الفريق متجمع من بعد حصة استرجاع من بعد فوزو 4-2 على قادش.",
  "وزاد بلي خوسيه ريسترا، الرئيس التنفيذي للنادي الأستوري، قال لإذاعة «ماركا أستورياس» على المواجهة: «هوما الفريق الأحسن في الحال في كورة القدم الإسبانية. كاينين روابط قوية هنا، بلاعبين بحال كيني ولويس إنريكي وأبيلاردو. بينا علاقة زوينة، ومن دواعي سرورنا نستقبلوهم».",
  "والتقرير ذكّر بلي برشلونة غادي يرجع ل«إل مولينون» من بعد أكثر من عقد من آخر زيارة، وبلي الفريقين غادي يتلاقاو في ثمن النهائي بين 5 و7 يناير 2027 من ماتش واحد، من بعد ما برشلونة داز ريال سرقسطة 3-0.",
  "وأشار بلي القرعة تدارت حسب لائحة كأس الملك اللي تمنع الفرق الربعة المشاركة في كأس السوبر الإسباني من مواجهة بعضهم قبل ربع النهائي."
 ],
}

d['news'].insert(0, art)
d['photos']['cn413'] = {
 "src": "photos/cn413.jpg",
 "alt": "ملعب إل مولينون في خيخون",
 "pos": "50% 50%",
 "who": "ملعب إل مولينون في خيخون",
 "who_en": "El Molinon stadium in Gijon",
 "who_fr": "Le stade El Molinon à Gijon",
 "author": "TuiterKent",
 "author_en": "TuiterKent",
 "license": "CC BY-SA 3.0",
 "page": "https://commons.wikimedia.org/wiki/File:ElMolinonSportingvsAthletic30-10-11.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
