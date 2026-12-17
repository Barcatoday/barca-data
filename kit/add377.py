import json, io, datetime

P = '/downloads/bw/content.json'
d = json.load(open(P, encoding='utf-8'))

art = {
 "id": "377",
 "category": "انتقالات (إشاعة)",
 "date": "الخميس 17 ديسمبر 2026",
 "at": "2026-12-17T15:49:00Z",
 "photo": "cn377",
 "source": "إي إس بي إن",
 "title": "نياستاد عن اهتمام برشلونة: «كان هناك بعض التواصل»... وتركيزي على التعافي مع تفينتي",
 "summary": "قال مدافع تفينتي روود نياستاد في مقابلة مع إي إس بي إن إن هناك «بعض التواصل» بشأن اهتمام برشلونة به، وإنه يركّز الآن على التعافي من إصابة في الركبة يُتوقع أن تُبعده حتى فبراير، بعد 23 مباراة مع فريقه هذا الموسم وجائزة أفضل موهبة لشهر نوفمبر.",
 "body": [
  "قال روود نياستاد، مدافع تفينتي، إن هناك «بعض التواصل» بشأن اهتمام برشلونة به، في مقابلة مع إي إس بي إن نقلها موقع فوتبول نيوز بينه.",
  "وردًا على سؤال عن اهتمام برشلونة، قال اللاعب: «كان هناك بعض التواصل، لكن هذا ظهر للعلن سابقًا أيضًا».",
  "وأشار التقرير إلى أن نياستاد تعرّض لإصابة في الركبة خلال مباراة الكأس أمام فورتونا سيتارد، وأنه يُتوقع أن يبقى بعيدًا حتى فبراير، وأنه شدّد على أن تركيزه الآن منصبّ على التعافي والعودة إلى الملاعب مع تفينتي.",
  "وكان المدافع قد فاز بجائزة يوهان كرويف لأفضل موهبة لشهر نوفمبر، ولعب 23 مباراة مع تفينتي هذا الموسم سجّل فيها هدفين، بحسب التقرير.",
  "ويعيش تفينتي فترة متعثرة بفوز واحد في خمس مباريات، ويواجه اليوم قيرات ألماتي في الجولة الأخيرة من مرحلة الدوري في دوري المؤتمر."
 ],
 "title_en": "Nijstad on Barcelona interest: 'There has been some contact' - and my focus is getting fit for Twente",
 "summary_en": "FC Twente defender Ruud Nijstad told ESPN in an interview that there has been \u201csome contact\u201d over Barcelona's interest in him, and that he is focused on recovering from a knee injury expected to keep him out until February, after 23 games for his club this season and the November talent of the month award.",
 "body_en": [
  "FC Twente defender Ruud Nijstad said there has been \u201csome contact\u201d over Barcelona's interest in him, in an interview with ESPN relayed by Get Football News BENE.",
  "Asked about Barcelona's interest, the player said: \u201cThere has been some contact, but that has also come out earlier.\u201d",
  "The report said Nijstad suffered a knee injury in the cup match against Fortuna Sittard and is expected to be out until February, and that he stressed his focus is now on recovering and returning to action for Twente.",
  "The defender won the Johan Cruyff talent of the month award for November and has played 23 games for Twente this season, scoring two goals, according to the report.",
  "Twente are in a difficult run with one win in five matches, and face Kairat Almaty in the final round of the Conference League league phase."
 ],
 "title_fr": "Nijstad sur l'intérêt du Barça : « Il y a eu des contacts »... et je me concentre sur ma guérison à Twente",
 "summary_fr": "Le défenseur de Twente Ruud Nijstad a déclaré à ESPN qu'il y a eu « des contacts » au sujet de l'intérêt du Barça pour lui, et qu'il se concentre sur sa guérison d'une blessure au genou qui devrait l'écarter des terrains jusqu'en février, après 23 matches avec son club cette saison et le titre de meilleur talent du mois de novembre.",
 "body_fr": [
  "Le défenseur de Twente Ruud Nijstad a déclaré qu'il y a eu « des contacts » au sujet de l'intérêt du Barça pour lui, dans un entretien à ESPN relayé par Get Football News BENE.",
  "Interrogé sur l'intérêt du Barça, le joueur a répondu : « Il y a eu des contacts, mais cela était déjà sorti auparavant. »",
  "L'article indique que Nijstad s'est blessé au genou lors du match de coupe contre Fortuna Sittard et devrait être absent jusqu'en février, et qu'il a souligné que sa priorité est désormais de guérir et de revenir avec Twente.",
  "Le défenseur a remporté le prix Johan Cruyff du meilleur talent du mois de novembre et a disputé 23 matches avec Twente cette saison, marquant deux buts, selon l'article.",
  "Twente traverse une période difficile avec une seule victoire en cinq matches, et affronte Kairat Almaty lors de la dernière journée de la phase de ligue de Conference League."
 ],
 "title_arz": "نياستاد عن اهتمام برشلونة: «كان فيه شوية تواصل»... وتركيزي على التعافي مع تفينتي",
 "summary_arz": "روود نياستاد، مدافع تفينتي، قال في مقابلة مع إي إس بي إن إن فيه «شوية تواصل» بخصوص اهتمام برشلونة بيه، وإنه مركّز دلوقتي على التعافي من إصابة في الركبة متوقع تغيبه لحد فبراير، بعد 23 ماتش مع فريقه الموسم ده وجايزة أحسن موهبة لشهر نوفمبر.",
 "body_arz": [
  "روود نياستاد، مدافع تفينتي، قال إن فيه «شوية تواصل» بخصوص اهتمام برشلونة بيه، في مقابلة مع إي إس بي إن نقلها موقع فوتبول نيوز بينه.",
  "وردًا على سؤال عن اهتمام برشلونة، اللاعب قال: «كان فيه شوية تواصل، بس ده كان ظهر للعلن قبل كده كمان».",
  "والتقرير أشار إن نياستاد اتصاب في الركبة في ماتش الكأس قدام فورتونا سيتارد، وإنه متوقع يفضل بره لحد فبراير، وإنه شدّد على إن تركيزه دلوقتي على التعافي والرجوع للملاعب مع تفينتي.",
  "والمدافع كان كسب جايزة يوهان كرويف لأحسن موهبة لشهر نوفمبر، ولعب 23 ماتش مع تفينتي الموسم ده سجّل فيهم هدفين، حسب التقرير.",
  "وتفينتي عايش فترة صعبة بفوز واحد في خمس ماتشات، وبيلعب النهارده قدام قيرات ألماتي في الجولة الأخيرة من مرحلة الدوري في دوري المؤتمر."
 ],
 "title_ary": "نياستاد على اهتمام برشلونة: «كان شوية ديال التواصل»... وتركيزي على التعافي مع تفينتي",
 "summary_ary": "روود نياستاد، مدافع تفينتي، قال فمقابلة مع إي إس بي إن بلي كاين «شوية ديال التواصل» بخصوص اهتمام برشلونة بيه، وبلي مركّز دابا على التعافي من إصابة فالركبة متوقّع تغيبو حتى فبراير، من بعد 23 ماتش مع فريقو هاد الموسم وجايزة أحسن موهبة لشهر نونبر.",
 "body_ary": [
  "روود نياستاد، مدافع تفينتي، قال بلي كاين «شوية ديال التواصل» بخصوص اهتمام برشلونة بيه، فمقابلة مع إي إس بي إن نقلو موقع فوتبول نيوز بينه.",
  "وردًا على سؤال على اهتمام برشلونة، اللاعب قال: «كان شوية ديال التواصل، ولكن هادشي خرج للعلن من قبل حتى هو».",
  "والتقرير أشار بلي نياستاد تصاب فالركبة فماتش الكأس قدام فورتونا سيتارد، وبلي متوقّع يبقى برّا حتى فبراير، وبلي شدّد على بلي التركيز ديالو دابا على التعافي والرجوع للملاعب مع تفينتي.",
  "والمدافع كان ربح جايزة يوهان كرويف لأحسن موهبة لشهر نونبر، ولعب 23 ماتش مع تفينتي هاد الموسم سجّل فيهم جوج أهداف، حسب التقرير.",
  "وتفينتي كيعيش فترة صعيبة بفوز واحد فخمسة ديال الماتشات، وكيلعب اليوم قدام قيرات ألماتي فالجولة الأخيرة من مرحلة الدوري فدوري المؤتمر."
 ],
 "title_arq": "نياستاد على اهتمام برشلونة: «كان شوية تواصل»... وتركيزي على التعافي مع تفينتي",
 "summary_arq": "روود نياستاد، مدافع تفينتي، قال في مقابلة مع إي إس بي إن بلي كاين «شوية تواصل» بخصوص اهتمام برشلونة بيه، وبلي مركّز درك على التعافي من إصابة في الركبة متوقّع تغيبه حتى فبراير، من بعد 23 ماتش مع فريقو هاد الموسم وجايزة أحسن موهبة لشهر نوفمبر.",
 "body_arq": [
  "روود نياستاد، مدافع تفينتي، قال بلي كاين «شوية تواصل» بخصوص اهتمام برشلونة بيه، في مقابلة مع إي إس بي إن نقلو موقع فوتبول نيوز بينه.",
  "وردًا على سؤال على اهتمام برشلونة، اللاعب قال: «كان شوية تواصل، بصح هادشي خرج للعلن من قبل حتى هو».",
  "والتقرير أشار بلي نياستاد تصاب في الركبة في ماتش الكأس قدام فورتونا سيتارد، وبلي متوقّع يبقى برّا حتى فبراير، وبلي شدّد بلي التركيز تاعو درك على التعافي والرجوع للملاعب مع تفينتي.",
  "والمدافع كان ربح جايزة يوهان كرويف لأحسن موهبة لشهر نوفمبر، ولعب 23 ماتش مع تفينتي هاد الموسم سجّل فيهم زوج أهداف، حسب التقرير.",
  "وتفينتي راه عايش فترة صعيبة بفوز واحد في خمسة ماتشات، ويلعب اليوم قدام قيرات ألماتي في الجولة الأخيرة من مرحلة الدوري في دوري المؤتمر."
 ],
}

d['news'].insert(0, art)
d['photos']['cn377'] = {
 "src": "photos/cn377.jpg",
 "alt": "ملعب دي غرولش فيسته في إنشيده معقل تفينتي",
 "pos": "50% 50%",
 "who": "ملعب دي غرولش فيسته في إنشيده، معقل تفينتي (صورة توضيحية)",
 "who_en": "De Grolsch Veste in Enschede, FC Twente's stadium (illustrative photo)",
 "who_fr": "De Grolsch Veste à Enschede, le stade du FC Twente (photo d'illustration)",
 "author": "Steven Lek, Wikimedia Commons",
 "author_en": "Steven Lek, Wikimedia Commons",
 "license": "CC BY-SA 4.0",
 "page": "https://commons.wikimedia.org/wiki/File:De_Grolsch_Veste_Enschede_2019.jpg",
}
d['updatedAt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('news', len(d['news']), 'first id', d['news'][0]['id'])
