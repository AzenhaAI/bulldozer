import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import json,re
def U(app,path,src,camp): return f'https://azenha.ai/{app}/{path}?utm_source={src}&utm_medium=social&utm_campaign={camp}'
def I(ch,time,title,note,texts,files): return dict(ch=ch,time=time,title=title,note=note,texts=[dict(label=a,text=b) for a,b in texts],files=[dict(label=a,path='m/d/'+b,kind=('video' if b.endswith('.mp4') else 'img')) for a,b in files])
days=[]
# ---------------- 25.12 ----------------
bf_core="Merry Christmas and a happy 2027 from our four small apps: Madeira Ativa, PapaGaio, BullDozer Stats and AlfaCat."
d25=[
I('TG','утро','Weekend pick · 26–27 Dec (черновик)',
  "Канал @madeira_ativa, черновик на пятницу 25.12 (можно выложить утром 26.12). События из events.json Ativa на 16.12: утром сверить, календарь пополняется. Строку про тропы намеренно не ставил: 25.12 только праздничное. Названия мест без «Funchal».",
  [('Post',"Weekend pick · 26–27 Dec\n\nSaturday: an easy day after Christmas. At 19:00, the Romantic Winter Wonderland concert in the auditorium of the Centro de Congressos da Madeira.\n\nSunday: Christmas in Santana from 10:00 on Praça da Cidade. At noon, Christmas street entertainment by the natural pools of Porto Moniz. At 14:00 the Rota dos Presépios, a nativity scene route, in Seixal. From 18:30, Christmas in Câmara de Lobos.\n\nFull weekend: "+U('ativa','','telegram','weekend'))],[]),
I('TT','11:00','Boas Festas — праздничный шорт 8 с',
  "8 с: 5 с анимации + 3 с официальная концовка Ativa (QR проверен). Видео без звука: добавить музыку в приложении. Обложка 1225-boas-festas-cover.png (обычный кадр). Только праздничное, без троп. Студия названа один раз (в описании Shorts).",
  [('TikTok',"Boas Festas! 🎄 That's how Portugal wishes you a happy season.\n\n"+bf_core+"\n\n#BoasFestas #FelizNatal #MerryChristmas #Madeira #Portugal"),
   ('YouTube Shorts: title',"Boas Festas! Merry Christmas and a happy 2027 🎄 #shorts"),
   ('YouTube Shorts: description',"Boas Festas: season's greetings, the Portuguese way.\n\nMerry Christmas and a happy 2027 from Madeira Ativa, PapaGaio, BullDozer Stats and AlfaCat, by Azenha.AI.\n\n"+U('ativa','','youtube','xmas')+"\n\n#BoasFestas #FelizNatal"),
   ('Instagram Reels',"Boas Festas! 🎄\n\n"+bf_core+" See you in 2027. Link in bio.\n\n#BoasFestas #FelizNatal #MerryChristmas #Madeira #MadeiraIsland"),
   ('Facebook Reels',"Boas Festas! 🎄\n\n"+bf_core+" See you in 2027.\n\n"+U('ativa','','facebook','xmas'))],
  [('Шорт 9:16, 8 с','1225-boas-festas-short.mp4'),('Обложка','1225-boas-festas-cover.png')]),
I('X','14:00','Boas Festas (коротко, по желанию)',
  "По желанию. Картинка 16:9 с полосой Ativa (QR ?s=x). Тот же файл идёт в Threads.",
  [('X',"Boas Festas! 🎄\n\nMerry Christmas and a happy 2027. Thank you for following our four small apps this year: Madeira Ativa, PapaGaio, BullDozer Stats and AlfaCat.\n\n"+U('ativa','','x','xmas'))],
  [('Картинка X/Threads','1225-boas-festas-x.png')]),
I('TH','14:00','Boas Festas (Threads)',
  "Картинка та же, что для X (QR в полосе ведёт на ?s=x — для Threads допустимо; если важна точная метка, скажите — пересоберу с ?s=threads).",
  [('Threads',"Boas Festas! 🎄\n\nMerry Christmas and a happy 2027. Thank you for following our four small apps this year: Madeira Ativa, PapaGaio, BullDozer Stats and AlfaCat. See you in 2027.\n\n"+U('ativa','','threads','xmas'))],
  [('Картинка','1225-boas-festas-x.png')]),
I('IG','19:00','Boas Festas (студия, пост)',
  "Пересобрано из Social Kit xmas/x6-greeting: убраны «from Madeira» и отдельная надпись Azenha.AI (студия только в полосе «by Azenha.AI»), лого-колесо заменено звездой. Полоса Ativa ?s=instagram (в Social Kit пост стоял в разделе Ativa). Один файл для IG и FB.",
  [('Instagram',"Boas Festas! 🎄\n\nMerry Christmas and a happy 2027. Thank you for following our four small apps this year: Madeira Ativa, PapaGaio, BullDozer Stats and AlfaCat. See you in 2027.\n\nAll four apps: link in bio.\n\n#BoasFestas #FelizNatal #MerryChristmas #Madeira #MadeiraIsland"),
   ('Facebook',"Boas Festas! 🎄\n\nMerry Christmas and a happy 2027. Thank you for following our four small apps this year: Madeira Ativa, PapaGaio, BullDozer Stats and AlfaCat. See you in 2027.\n\n"+U('ativa','','facebook','xmas')),
   ('Alt text',"A gold star on dark green with small gold and green dots. Text: Boas Festas. Merry Christmas and a happy 2027. At the bottom, the Madeira Ativa band with App Store and Google Play badges and a QR code.")],
  [('Пост 4:5','1225-boas-festas-ig.png')]),
I('PIN','21:00','Pin: Christmas words in European Portuguese (PapaGaio)',
  "Фразы — стандартный pt-PT, но написаны агентом: желательна проверка носителем (в словаре PapaGaio сверено только «bacalhau», эти слова не сверял). Полоса PapaGaio ?s=pinterest, QR проверен. Доска European Portuguese.",
  [('Title',"Christmas words in Portugal — the way Portugal says them, not Brazil"),
   ('Description',"Seven Christmas words and phrases in European Portuguese: Feliz Natal! (Merry Christmas), o Pai Natal (Father Christmas; in Brazil, Papai Noel), a prenda (the present), a consoada (the Christmas Eve family dinner), o bolo-rei (the ring-shaped king cake), o presépio (the nativity scene) and Boas Festas! (Season's greetings). Save it for a Christmas in Portugal. PapaGaio is a free dictionary and AI coach for the Portuguese of Portugal."),
   ('Link',U('papagaio','','pinterest','xmas')),
   ('Board',"European Portuguese")],
  [('Пин 1000×1500','1225-pin-pg-xmas-words.png')]),
]
days.append(dict(date='2026-12-25',items=d25))
# ---------------- 26.12 ----------------
tf_q="True or false: Madeira's water mills had big vertical wheels."
tf_a="False. They used a horizontal wheel, the rodízio, under the millstones. A jet of water from a steep chute spun it."
d26=[
I('TT','18:00','Правда или нет: вертикальные колёса мельниц (PR 23)',
  "Квест из Видеотеки (quest_tf_vertical_wheels, EN). Старая концовка без QR вырезана с 7.55 с, добавлена концовка Ativa 3 с (QR проверен), итого 10.6 с. Звук свой. Обложка — кадр с вопросом. Факты: ролик + документалка о мельницах (струя воды, жёлоб). Без X/Threads-видео.",
  [('TikTok',tf_q+" 🤔\n\n"+tf_a+"\n\nMore island history in Madeira Ativa. Link in bio.\n\n#Madeira #MadeiraIsland #WaterMill #History #TrueOrFalse #Portugal"),
   ('YouTube Shorts: title',"True or false: Madeira's mills had big vertical wheels? #shorts"),
   ('YouTube Shorts: description',tf_q+"\n\n"+tf_a+"\n\nSix centuries of island history in Madeira Ativa: "+U('ativa','madeira_history','youtube','mills')+"\n\n#Madeira #WaterMill"),
   ('Instagram Reels',tf_q+" 🤔\n\nWatch for the answer, then tell us if you got it right.\n\n"+tf_a+"\n\nMore island history in Madeira Ativa. Link in bio.\n\n#Madeira #MadeiraIsland #WaterMill #History #TrueOrFalse"),
   ('Facebook Reels',tf_q+" 🤔\n\n"+tf_a+"\n\nMore island history in Madeira Ativa:\n"+U('ativa','madeira_history','facebook','mills')),
   ('Pinterest video: title',"True or false: Madeira's water mills had vertical wheels?"),
   ('Pinterest video: description',"A quick Madeira history quiz. "+tf_a+" The same kind of mill stood along the island's levadas. More Madeira history in Madeira Ativa."),
   ('Pinterest video: link',U('ativa','madeira_history','pinterest','mills'))],
  [('Шорт 9:16','1226-mills-true-false-short.mp4'),('Обложка','1226-mills-true-false-cover.jpg')]),
I('SC','18:30','Правда или нет: колёса мельниц',
  "Тот же файл. В Snapchat ссылки нет — только текст.",
  [('Snapchat',"True or false: Madeira's water mills had big vertical wheels? 🤔 Answer at the end.")],
  [('Шорт 9:16','1226-mills-true-false-short.mp4')]),
I('IG','19:00','Reel r01 — MIUT 141 → 3,282',
  "Social Kit r01 + концовка Ativa 3 с (QR проверен), 12 с. Видео без звука: добавить музыку в приложении. Цифры 141 (2008) и 3,282 (2026) — total_registered в miut_data.json. X-видео по желанию.",
  [('Instagram',"141 runners in 2008. 3,282 in 2026.\n\nThe Madeira Island Ultra Trail, edition by edition, in Madeira Ativa. Link in bio.\n\n#MIUT #MadeiraIslandUltraTrail #TrailRunning #UltraTrail #Madeira #MadeiraIsland"),
   ('Facebook',"141 runners in 2008. 3,282 in 2026.\n\nThe Madeira Island Ultra Trail, edition by edition, in Madeira Ativa.\n\n"+U('ativa','','facebook','miut')),
   ('X video',"141 runners in 2008. 3,282 in 2026.\n\nThe Madeira Island Ultra Trail, edition by edition:\n"+U('ativa','','x','miut')+"\n\n#MIUT")],
  [('Reel 9:16, 12 с','1226-r01-miut-reel.mp4'),('Обложка','1226-r01-miut-cover.png')]),
I('YT','19:00','PR 23 Levada da Azenha — медленная прогулка',
  "Видео собирает long-video job (4:51: старая концовка «Ships in Funchal» срезана на 4:42.9 + карточка Ativa 16:9 8 с; субтитры EN/PT/DE/RU с переписанными строками про Funchal). Здесь: тексты и миниатюра (кит-миниатюра + полоса Ativa ?s=youtube, QR проверен). Главы пересобраны так, чтобы каждая ≥10 с (слиты 0:00+0:07, 2:37+2:45, 3:05+3:14, глава 4:43 убрана). Утром проверить статус PR 23 (на 16.12 open) — в ролике сказано «PR 23 is open». Во вшитых карточках Funchal упоминается дважды в историческом контексте (1:42, 4:23–4:30) — решение за вами. Конечный экран: с 4:43 (последние 8 с).",
  [('Title',"PR 23 Levada da Azenha: A Slow Walk to the Mill Behind Our Name (Madeira)"),
   ('Description',"A slow, quiet walk along PR 23, the Levada da Azenha in Caniço, Madeira: 1.3 km, about 20 minutes, past a stone washhouse, a channel cut into volcanic rock, the stone arch of the Ponte da Azenha, and the ruins of the azenha, the water mill this levada is named after. Our studio carries its name.\n\nNo talking: the stories are on screen. Subtitles in English, Portuguese, German and Russian. Filmed on 30 November 2026.\n\n🥾 Today's status of Madeira's 44 official trails: "+U('ativa','','youtube','azenhawalk')+"\n📜 The history of Madeira: "+U('ativa','madeira_history','youtube','azenhawalk')+"\n📱 Get Madeira Ativa for iPhone or Android: https://azenha.ai/qr/ativa?s=youtube\n\nChapters\n0:00 PR 23 Levada da Azenha: the official board\n0:21 Point 1: the stone washhouse\n0:33 What is a levada?\n0:46 Azenha means water mill\n1:00 Caniço and the first mill\n1:14 Terraces: farming a vertical island\n1:28 Rain in the north, farms in the south\n1:42 Gardens: flowers off the ships\n1:55 Rota da Azenha: a cultural route\n2:09 Point 2: dug into volcanic slag\n2:23 The levadeiro's path\n2:37 Points 3 and 4: Ponte da Azenha and the mill behind the name\n3:05 The rodízio, and why the studio is called Azenha\n3:28 Check the status before you go\n3:41 Getting to PR 23\n3:55 Point 5: the terrace walls\n4:09 After sugar came the vine\n4:23 Point 6: Ponte das Capitanias, the border bridge\n\nPR 23 at a glance (official trail board): 1.3 km · 20 min · 271–304 m · from the ER 204 road at Azenha to the Caminho Velho do Castelo. Buses 110, 113 and 155 stop near the start. No entry fee.\n\nFacts: the official PR 23 board and panels on the trail; Madeira Ativa (trail data, history of Madeira); Elucidário Madeirense. Trail data © OpenStreetMap contributors.\nMusic: \"COTTAGECORE\" by lindseysewell and \"Calm Game Music 1\" by Airwolf89 (CC0, freesound.org). Icons: Lucide.\nMadeira Ativa by Azenha.AI.\n\n#madeira #levada #slowtv"),
   ('Tags',"madeira, levada da azenha, PR23 madeira, caniço, madeira levada walk, easy levada walk madeira, slow tv, madeira water mill, azenha, madeira hiking, madeira trails, short levada walk"),
   ('Pinned comment',"Azenha means water mill, and yes, that's where our studio's name comes from. Have you walked PR 23? 👇"),
   ('Settings',"Audience: not made for kids. Category: Travel & Events. Video language: English. Altered or synthetic content: No. Subtitles: upload EN, PT (Portugal), DE, RU (With timing). Playlist: Madeira Levadas & Trails, PR by PR (Madeira Ativa). End screen: last 8 s (from 4:43): Subscribe + the water mills documentary. Card at 0:46: the water mills documentary. Thumbnail: 1226-yt-pr23-thumb.jpg. Schedule: Sat 26.12, 19:00 Lisbon.")],
  [('Миниатюра 1280×720','1226-yt-pr23-thumb.jpg')]),
I('PIN','21:00','MIUT in 17 editions: 1,000 → 2,000 → 3,000 runners',
  "Заголовок на картинке — про рост по вехам (не «141 → 3,282», это было 15.12). Цифры: miut_data.json, total_registered: 2008 141, 2015 1,321, 2016 2,026, 2022 3,161, 2024 3,415 (рекорд), 2026 3,282; 17 записей, гонок не было в 2010 и 2020. Полоса Ativa ?s=pinterest, QR проверен. Доска MIUT / trail running.",
  [('Title',"MIUT in 17 editions: 1,000 → 2,000 → 3,000 runners"),
   ('Description',"How the Madeira Island Ultra Trail grew: 141 registered runners at the first edition in 2008, past 1,000 in 2015 (1,321), past 2,000 in 2016 (2,026), past 3,000 in 2022 (3,161). The record so far is 3,415 in 2024, and 3,282 ran in 2026. Seventeen editions, with no race in 2010 and 2020. Every edition and race in Madeira Ativa."),
   ('Link',U('ativa','','pinterest','miut'))],
  [('Пин 1000×1500','1226-pin-miut-milestones.png')]),
]
days.append(dict(date='2026-12-26',items=d26))
# ---------------- 27.12 ----------------
why="This millstone sits on PR 23 Levada da Azenha, a short official trail on Madeira. Azenha is Portuguese for a water mill: water falls, a wheel turns, grain becomes flour.\n\nWe named our studio after it. An azenha turns a flow into something useful. We do the same with data."
d27=[
I('TT','18:00','Почему студия называется Azenha (шорт)',
  "Шорт студии из Видеотеки (EN, 29 с). Студийная концовка «Apps and AI analytics, from Funchal» (карточка с 23.0 с и голос с 23.4 с) вырезана: видео до 23.0 с + 0.8 с стоп-кадр, звук обрезан до фразы, затем концовка Ativa 3 с (QR проверен), итого 26.7 с, 11.8 МБ. Вшитые субтитры «from Funchal» не попадают. Обложка — cover_studio_en.jpg из кита. Без X/Threads-видео. Утром проверить статус PR 23 (на 16.12 open).",
  [('TikTok',why+"\n\nCheck PR 23's status in Madeira Ativa. Link in bio.\n\n#Madeira #Levada #WaterMill #PR23 #MadeiraIsland #Portugal"),
   ('YouTube Shorts: title',"Why we are called Azenha #shorts"),
   ('YouTube Shorts: description',why+"\n\nPR 23 Levada da Azenha, Caniço. Check today's trail status: "+U('ativa','','youtube','azenha')+"\n\n#Madeira #Levada"),
   ('LinkedIn video',"Why is our studio called Azenha?\n\nOn a short levada path in Caniço, Madeira, PR 23 Levada da Azenha, there is an old millstone. It belonged to the azenha, the water mill the trail is named after: water falls, a wheel turns, and grain becomes flour.\n\nAn azenha takes a flow and turns it into something useful. That is our job too, only the flow is data: public datasets, surveys and research turned into apps and dashboards people actually use.\n\nThe trail is in Madeira Ativa, one of those apps, with today's status:\n"+U('ativa','','linkedin','azenha')+"\n\n#madeira #data"),
   ('Pinterest video: title',"Why we are called Azenha: the water mill on PR 23, Madeira"),
   ('Pinterest video: description',"A millstone on PR 23 Levada da Azenha in Caniço, one of Madeira's shortest official trails. Azenha is Portuguese for a water mill: water falls, a wheel turns, grain becomes flour. Check the trail's status in Madeira Ativa before you go."),
   ('Pinterest video: link',U('ativa','','pinterest','azenha'))],
  [('Шорт 9:16, 26.7 с','1227-why-azenha-short.mp4'),('Обложка','1227-why-azenha-cover.jpg')]),
I('IG','19:00','Reel: Why we are called Azenha (PR 23)',
  "Тот же файл и обложка. Звук свой (голос). Не путать с постом 9.12 про PR 23 — текст другой, без цифр трассы.",
  [('Instagram',why+"\n\nCheck PR 23's status in Madeira Ativa before you go. Link in bio.\n\n#Levadas #LevadaWalk #WaterMill #Madeira #MadeiraIsland #PR23"),
   ('Facebook',why+"\n\nCheck PR 23's status in Madeira Ativa before you go.\n\n"+U('ativa','','facebook','azenha'))],
  [('Reel 9:16','1227-why-azenha-short.mp4'),('Обложка','1227-why-azenha-cover.jpg')]),
I('PIN','21:00',"Madeira's water mills: the horizontal wheel (rodízio)",
  "Факты из документального ролика «Water mills of Madeira» (EN srt): горизонтальное колесо под мельницей, струя из жёлоба, перепад 4–35 м, исследование 2021 (Arquivo Histórico da Madeira) — предшественники турбины Пелтона, мельница São Jorge в Achadinha (Santana) старше 300 лет и работает. Схема нарисована, без фото — лицензий не нужно. Полоса Ativa ?s=pinterest, QR проверен.",
  [('Title',"Madeira's water mills: the horizontal wheel (rodízio)"),
   ('Description',"Madeira's old water mills turned on a horizontal wheel, the rodízio, hidden in a chamber under the mill house. Water from a levada ran down a steep chute, falling 4 to 35 metres, and its jet spun the curved blades. A vertical shaft carried the turn up to the millstone. A 2021 study calls these wheels precursors of the Pelton turbine. One mill still works: São Jorge, at Achadinha in Santana. More island history in Madeira Ativa."),
   ('Link',U('ativa','madeira_history','pinterest','mills'))],
  [('Пин 1000×1500','1227-pin-water-mills-rodizio.png')]),
]
days.append(dict(date='2026-12-27',items=d27))
# ---------------- 28.12 ----------------
race="The 67th Volta à Cidade, Madeira's São Silvestre race, runs 5.85 km through the city streets tonight. Kids' races from 18:15 to 18:45, main race at 20:00."
d28=[
I('TG','утро','Week 53 — This week on Madeira (28 Dec – 3 Jan)',
  "Канал @madeira_ativa. События из events.json / eventsmadeira.json на 16.12 — утром сверить. Тропы заполнить в понедельник по IFCN/Ativa ([CHECK]; на 16.12 было 27 открыто · 1 частично · 16 закрыто из 44). Время São Silvestre: детские 18:15–18:45, основной старт 20:00 (правила AARAM, eventsmadeira). Концерты OCM 28.12 и 1.01 распроданы — не включал. Funchal нигде не упоминается.",
  [('Post',"This week on Madeira · 28 Dec – 3 Jan\n\n🏃 Races\nMon 28 · São Silvestre: the 67th Volta à Cidade, 5.85 km. Kids' races 18:15–18:45, main race 20:00\nMon 28 · Marítimo vs SC Braga, Estádio do Marítimo, 18:00\nFri 1 · Madeira Plunge, New Year's Day charity sea dip at the Lido, 10:00\nSun 3 · G.P. dos Reis, 6.3 km\n\n🎄 Festas\nMon 28 · Christmas in Camacha, parish church, 19:00\nTue 29 · Christmas street entertainment, Porto Moniz natural pools, 12:00\nWed 30 · Com Música para o Ano Novo, Teatro Municipal Baltazar Dias, 18:00\nThu 31 · New Year's Eve: 8 minutes of fireworks at midnight, over the bay and Porto Santo\nFri 1 · Christmas in Santana, Praça da Cidade, 10:00\nSat 2 · Christmas in Câmara de Lobos, 17:00\nSun 3 · Nativity scene awards and street entertainment, Porto Moniz, 12:00\n\n🥾 Trails, as of [CHECK: date] (IFCN)\n[CHECK] open · [CHECK] partly open · [CHECK] closed, of 44. Live: t.me/madeira_ebot\n\n💡 Friday 1 January is a public holiday. The Christmas lights and markets stay up until 10 January.\n\nEverything else: "+U('ativa','','telegram','week-53'))],[]),
I('DC','утро','#trail-conditions — снимок статуса (понедельник)',
  "Цифры заполнить утром 28.12 по Ativa/IFCN ([CHECK]). Формат как у закрепа 16.12.",
  [('Discord',"🟢 Trail status snapshot — 28 Dec 2026\nOf 44 official trails: [CHECK] open · [CHECK] partially open · [CHECK] closed (source: IFCN, via Madeira Ativa).\nHoliday week: paths get busy, and conditions change after rain. Check on the morning you go.\nLive status, today's weather along each route and IPMA warnings: "+U('ativa','','discord','trail_status')+"\nWalked one today? Post: trail · date · conditions (dry / muddy / foggy / closed).")],[]),
I('ADM','утро','Цифры Search Console для поста «самая просматриваемая история 2026»',
  "Прислать до 29.12 12:00 в сессию LinkedIn + X: топ-историю BullDozer Stats за 2026 по показам/кликам (Search Console) и просмотры (аналитика). Если не придёт — 30.12 остаётся график IMF.",[],[]),
I('PIN','10:00','New Year on Madeira: what to know',
  "Источники: events.json/eventsmadeira.json (Espetáculo de Fim de Ano: 8 минут фейерверка, Funchal | Porto Santo; Madeira Plunge 1.01 10:00, Lido; Christmas programme до 10.01). Список судов не указан — смотреть в день. Полоса Ativa ?s=pinterest, QR проверен.",
  [('Title',"New Year on Madeira: what to know (fireworks, ships, 1 January)"),
   ('Description',"New Year's Eve on Madeira: 8 minutes of fireworks at midnight, over the bay and over Porto Santo, free to watch. Cruise ships come in for the night, so check the port list on the day. On 1 January there's the Madeira Plunge, a charity sea dip at the Lido at 10:00, and it's a public holiday. The Christmas lights and markets stay up until 10 January. Every date in Madeira Ativa."),
   ('Link',U('ativa','events','pinterest','newyear'))],
  [('Пин 1000×1500','1228-pin-new-year-eve.png')]),
I('IG','12:00','Пост 🎄 São Silvestre сегодня (Ativa) — вместо x3-race',
  "Вместо x3-race (там Funchal в заголовке). 67-я гонка (eventsmadeira), 5.85 км (events.json), детские 18:15–18:45, основной старт 20:00 (правила AARAM). Утром сверить, что гонка в силе. Файлы: ig/fb/story с QR под свою платформу, проверены. В сторис стикер-ссылку поставить в пустое место над полосой.",
  [('Instagram',"Tonight: São Silvestre on Madeira. 🏃\n\n"+race+"\n\nRun it or cheer from the pavement. Races and results in Madeira Ativa. Link in bio.\n\n#SaoSilvestre #RoadRunning #Running #Madeira #MadeiraIsland"),
   ('Facebook',"Tonight: São Silvestre on Madeira. 🏃\n\n"+race+"\n\nRun it or cheer from the pavement. Races and results in Madeira Ativa.\n\n"+U('ativa','events','facebook','race')),
   ('Alt text',"Dark green card. Tonight, Monday 28 December: São Silvestre tonight. The 67th Volta à Cidade, Madeira's São Silvestre race: 5.85 km through the streets of the city. Kids' races 18:15 to 18:45, main race 20:00. Run it or cheer from the pavement. Madeira Ativa band with a QR code at the bottom."),
   ('Story: стикер-ссылка',U('ativa','events','instagram','race'))],
  [('Instagram 4:5','1228-race-ig.png'),('Facebook 4:5','1228-race-fb.png'),('Story 9:16','1228-race-story.png')]),
I('TH','13:00','Threads: São Silvestre сегодня',"Картинка с QR ?s=threads.",
  [('Threads',"Tonight: São Silvestre on Madeira. 🏃\n\n"+race+"\n\nRun it or cheer from the pavement:\n"+U('ativa','events','threads','race'))],
  [('Картинка','1228-race-th.png')]),
I('X','14:00','New Year show — салют 31.12 (Ativa)',
  "Источник: Events Madeira (eventsmadeira.json, проверено 16.12): «Oito minutos de fogo de artifício», Funchal | Porto Santo. На картинке строка источника. QR ?s=x проверен.",
  [('X',"New Year's Eve on Madeira: 8 minutes of fireworks at midnight, over the bay and over Porto Santo (Events Madeira, 16 Dec). Free to watch. 🎆\n\nEvery New Year event on the island:\n"+U('ativa','events','x','newyear')),
   ('Alt text',"Dark green card. Thursday 31 December, midnight: 8 minutes of fireworks at midnight. Over the bay and over Porto Santo, to welcome 2027. Free. Programme: Events Madeira, checked 16 Dec 2026. Madeira Ativa band with a QR code.")],
  [('Картинка 16:9','1228-x-new-year-show.png')]),
I('TT','18:00','Micro: как работали мельницы Мадейры (Ativa)',
  "Микро-факт из Видеотеки (fact_how_madeira_mills_worked, EN). Старая концовка без QR вырезана с 7.55 с + концовка Ativa 3 с (QR проверен), 10.6 с. Звук свой. Только TikTok и Shorts (без Reels, Pinterest, X, Threads).",
  [('TikTok',"How did Madeira's water mills work? 💧\n\nA jet of water spun a horizontal wheel, the rodízio, under the millstones. A shaft carried the turn straight up to the stone.\n\nMore island history in Madeira Ativa. Link in bio.\n\n#Madeira #MadeiraIsland #WaterMill #History #Portugal"),
   ('YouTube Shorts: title',"How did Madeira's water mills work? #shorts"),
   ('YouTube Shorts: description',"A jet of water spun a horizontal wheel, the rodízio, under the millstones. A vertical shaft carried the turn up to the millstone.\n\nSix centuries of island history in Madeira Ativa: "+U('ativa','madeira_history','youtube','mills')+"\n\n#Madeira #WaterMill")],
  [('Шорт 9:16','1228-mills-micro-short.mp4')]),
]
days.append(dict(date='2026-12-28',items=d28))
issues=[
 "Boas Festas (25.12): сделал с полосой и концовкой Madeira Ativa (в Social Kit пост в разделе Ativa). Если нужен чисто студийный вариант без полосы — скажите.",
 "Boas Festas: X и Threads используют один файл 1225-boas-festas-x.png с QR ?s=x (так в плане).",
 "Концовки видео: QR на официальной карточке ведёт на https://azenha.ai/qr/ativa (без ?s=платформы) — так устроена сама карточка.",
 "YT 26.12: главы переделаны под правило ≥10 с; во вшитых карточках Funchal дважды (1:42, 4:23–4:30) — решение за вами. Видео 4:51 — от long-video job.",
 "PapaGaio-пин 25.12: слова pt-PT не сверены носителем/словарём.",
 "28.12: числа троп (TG, Discord) — [CHECK] утром; São Silvestre — сверить, что старт в силе.",
 "Шорты Boas Festas и r01 без звука — добавить музыку в приложении.",
]
# limits
def xw(t):
    t2=re.sub(r'https?://\S+','x'*23,t); n=0
    for ch in t2: n+=2 if ord(ch)>0x10FF else 1
    return n
for d in days:
    for it in d['items']:
        for t in it['texts']:
            L,tx=t['label'],t['text']; tags=len(re.findall(r'(?<!\S)#\w+',tx))
            warn=''
            if L in('X','X video') and xw(tx)>280: warn='X>280'
            if L=='Threads' and len(tx)>500: warn='TH>500'
            if L=='Title' and it['ch']=='PIN' and len(tx)>100: warn='pin title'
            if L=='Description' and it['ch']=='PIN' and len(tx)>500: warn='pin desc %d'%len(tx)
            if 'Pinterest video: description'==L and len(tx)>500: warn='pv desc'
            if L in ('Title','YouTube Shorts: title') and it['ch'] in('YT','TT') and len(tx)>100: warn='yt title'
            if L in('TikTok','Instagram','Instagram Reels') and not 4<=tags<=7: warn='tags %d'%tags
            if L not in('TikTok','Instagram','Instagram Reels','Tags') and tags>3: warn='tags %d'%tags
            if re.search('funchal',tx,re.I): warn+=' FUNCHAL'
            if L in('Instagram','Instagram Reels') and 'http' in tx: warn+=' IGLINK'
            if tx.count('Azenha.AI')>1: warn+=' STUDIO2'
            if warn or L in ('X','X video','Threads'): print(d['date'],it['ch'],L,len(tx),xw(tx) if L.startswith('X') else '',warn)
json.dump(dict(days=days,issues=issues),open(SMM_ROOT+'/work/b1225/result.json','w'),ensure_ascii=False,indent=1)
print('ok')
