import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import json,re
def U(app,path,src,camp): return f"https://azenha.ai/{app}/{path}?utm_source={src}&utm_medium=social&utm_campaign={camp}"
def I(ch,time,title,note,texts,files=()):
    return dict(ch=ch,time=time,title=title,note=note,texts=[dict(label=a,text=b) for a,b in texts],files=[dict(label=a,path='m/d/'+p,kind=k) for a,p,k in files])
days=[]
# ================= 29.12
BDp='country/portugal/'
d29=[
I('ADM','утро','Срок: PapaGaio New Year phrases (к 1.01)','Файлы PapaGaio к 1.01 уже готовы и лежат в m/d (0101-pg-newyear-*, 0101-pin-pt-new-year-phrases.png): проверить, что всё на месте, и при желании показать фразы носителю pt-PT.',[]),
I('LI','09:00','Studio — year in review (Azenha.AI)','Черновик. Строку «Milestones this year: [CHECK: ...]» заполнить своим списком релизов 2026 (или удалить). Проверенные факты: 44 официальных маршрута (levadas.json, count 44), 300+ публичных датасетов (как в ролике r09 и на сайте BullDozer), BullDozer Stats в Google Play и App Store (ссылки в UPLOAD.md культурной карты). Без картинки; при желании приложить 1229-pin-world-new-year.png не нужно — пост текстовый.',[
('LinkedIn',"""2026, in one post.

This year we built four small apps on public data, each with one rule: if we can't show where a number comes from, we don't publish it.

→ Madeira Ativa: all 44 official walking routes of Madeira and Porto Santo with their official status, plus races, festas, buses and ships.
→ BullDozer Stats: 300+ public datasets, with the source under every number. Now on Google Play as well as the App Store.
→ PapaGaio: a dictionary and AI coach for European Portuguese, the way Portugal speaks it.
→ AlfaCat: stocks and portfolio analysis, end of day, in plain language.

Milestones this year: [CHECK: ...]

Thank you to everyone who walked a trail with us, sent a correction or shared a chart. See you in 2027.

https://azenha.ai/?utm_source=linkedin&utm_medium=social&utm_campaign=yearinreview

#opendata #indieapps #madeira""")]),
I('PIN','10:00','The world at New Year: 5 numbers (BullDozer)','Пин 1000×1500, полоса BullDozer, QR ?s=pinterest проверен. Цифры из src/data/macro (репозиторий bulldozer): imf-population (Индия 1476.6 млн, 2026), imf-gdp-usd (США 32 642 млрд $), imf-gdp-growth (Гайана +22.3 %, 191 экономика), gpi-global-peace (Исландия 1.095, 160 стран, 2025), owid-renewables (7 стран ≥99.95 % в 2024: Albania, Bhutan, DR Congo, Ethiopia, Iceland, Nepal, Paraguay). Значения IMF за 2026 — оценки IMF (подписано на картинке). Лицензия GPI: QoG «free for research use», как у Hofstede — для коммерческого использования нужно разрешение IEP.',[
('Title','The world at New Year: 5 numbers to end 2026'),
('Description','Five numbers for the end of 2026, each with its source: India is the most populous country with 1.48 billion people; the United States is the largest economy with $32.6 trillion; Guyana grew fastest, +22.3%, of 191 economies (IMF World Economic Outlook, Oct 2026, 2026 estimates); Iceland is the most peaceful of 160 countries (Global Peace Index 2025); 7 countries made all their electricity from renewables in 2024 (Our World in Data). More in BullDozer Stats.'),
('Link',U('bulldozer','','pinterest','newyear'))],[('Pin','1229-pin-world-new-year.png','img')]),
I('YT','17:00','Long: The Cultural Map of the World (BullDozer)','Миниатюра: thumbnail_1280x720.jpg из репо + полоса BullDozer, QR ?s=youtube проверен. Видео 8:40 делает long-video job (оригинал 9:20 обрезан на 8:30 + концовка BullDozer 10 с), поэтому глава «8:30 Next: Hofstede» убрана из описания. Субтитры EN/PT/DE/RU и дубляж PT/DE/RU — файлы long-video job (1229-yt-cultural-map.*). Перед загрузкой проверить на канале, не выходило ли видео 1.12 (UPLOAD.md планировал 1.12). Строка с Portugal Short: вставить ссылку после выхода шорта в 18:00 или удалить строку. Категория Education, не для детей, ИИ-метка: нет (только синтетический голос). Музыки в файле нет — по желанию добавить в Studio. Данные WVS wave 7 — описание из UPLOAD.md.',[
('Title','The Cultural Map of the World, Explained (Inglehart–Welzel, 63 Countries)'),
('Description',f"""The Inglehart–Welzel cultural map plots 63 countries from the World Values Survey (wave 7, 2017–2022) on two value dimensions: traditional vs secular, and survival vs self-expression. Here's how to read it, and where the extremes are.

📊 Interactive cultural map: {U('bulldozer','stories/cultural-map','youtube','culture')}
🔍 Explore both dimensions yourself: https://azenha.ai/bulldozer/explore/?bx=wvs-secular&by=wvs-emancipative&utm_source=youtube&utm_medium=social&utm_campaign=culture#bivariate
🎯 Guess the country from 5 numbers: [CHECK: link to the Portugal Short after 18:00, or delete this line]
📱 BullDozer Stats for iPhone and Android: {U('bulldozer','','youtube','culture')}

Chapters
0:00 63 countries, two questions
0:30 What the World Values Survey is
1:30 How to read the two axes
3:00 The four extremes
5:00 USA vs Japan, Russia vs China
6:30 Find your own country
7:30 What this map can't tell you

Extremes in WVS wave 7
• Most secular: Czech Republic
• Most traditional & most survival-oriented: Egypt
• Most self-expression: Germany

Sources
• World Values Survey, wave 7 (2017–2022): https://www.worldvaluessurvey.org
• Indices: Christian Welzel's secular values (SACSECVAL) and emancipative values (RESEMAVAL), country averages, 0–1 scale
• Data files used in the video: https://github.com/AzenhaAI/bulldozer (src/data/surveys)

Voice: Piper TTS, LibriTTS-R voice (CC BY 4.0). Dubbed audio: Piper TTS (CC0 voices). Charts and screen recordings: BullDozer Stats by Azenha.AI.

#culturalmap #worldvaluessurvey #dataviz"""),
('Tags','cultural map, inglehart welzel cultural map, world values survey, cultural map of the world, cultural values by country, inglehart welzel, secular values, self-expression values, bulldozer stats')],[('YouTube thumbnail','1229-yt-cultural-map-thumb.jpg','img')]),
I('TT','18:00','BullDozer: угадай страну (Португалия)','Ролик bulldozer_guess_country_prt из Видеотеки: старая концовка BullDozer без QR (с 16.5 с) вырезана, добавлена официальная концовка 3 с, итого 19.5 с; QR на карточке декодируется (https://azenha.ai/qr/bulldozer). Звук свой. Подсказки в ролике: население 10.7 млн, продолжительность жизни 82.4 (#29 из 216), broadband 45.2 на 100 (#10 из 151), Global Peace Index #7 из 160, ВИЭ 85.2 % (#29 из 195). IG/FB Reels НЕ ставить (было 5.12). Shorts пропустить, если на канале уже есть шорт «угадай страну — Португалия» (UPLOAD.md культурной карты упоминал его выход 30.11) — проверить. X-видео по желанию (≤2 в неделю). Лицензия GPI: QoG research use. Картинка для Pinterest-видео — кадр «Guess the country».',[
('TikTok',"""Five real statistics, one mystery country. Guess it before the reveal 👀

10.7 million people. 82.4 years of life expectancy. 7th most peaceful of 160 countries. 85.2% of its electricity from renewables.

Answer in the comments, then check yours on BullDozer Stats. Link in bio.

#GuessTheCountry #CountryQuiz #Geography #WorldData #Statistics #Europe"""),
('YouTube Shorts: title','Guess the country from 5 real statistics #shorts'),
('YouTube Shorts: description',f"""Five real statistics, one mystery country. Can you guess it before the reveal?

Population, life expectancy, home broadband, the Global Peace Index and renewable power, each with its source.

Every country, every number sourced: {U('bulldozer','','youtube','guesscountry')}

#GuessTheCountry #geography"""),
('X video',f"""Five real statistics, one mystery country:

10.7M people · 82.4 years of life expectancy · 7th most peaceful of 160 · 85.2% renewable electricity

Guessed it? The answer is in the video.

{U('bulldozer','','x','guesscountry')}"""),
('Pinterest video pin: title','Guess the country from 5 statistics: a European country quiz'),
('Pinterest video pin: description','A geography quiz with real data: 10.7 million people, 82.4 years of life expectancy, 7th most peaceful of 160 countries, 85.2% of electricity from renewables. The answer is Portugal. Sources: World Bank, Global Peace Index 2025, Our World in Data. Every country and every number in BullDozer Stats.'),
('Pinterest video pin: link',U('bulldozer',BDp,'pinterest','guesscountry'))],[('Video 9:16','1229-guess-portugal-short.mp4','video')]),
I('SC','18:30','Snapchat: угадай страну (BullDozer)','Тот же файл 1229-guess-portugal-short.mp4. В Snapchat ссылки нет — только текст.',[
('Snapchat','Five real statistics, one mystery country 🌍 Can you guess it before the reveal?')],[('Video 9:16','1229-guess-portugal-short.mp4','video')]),
I('IG','19:00','Карусель: BullDozer — New Year stats, 6 слайдов','6 слайдов 1080×1350, полоса BullDozer на каждом; QR ?s=instagram (файлы -ig) и ?s=facebook (файлы -fb) проверены. Источник на каждом слайде. Цифры: imf-population.json (Индия 1476.626 млн, 2026), imf-gdp-usd.json (США 32 642.4 млрд $), imf-gdp-growth.json (Гайана 22.3 %, 191 экономика), gpi-global-peace.json (Исландия 1.095, 160 стран, 2025), wb-life-expectancy.json (Монако 86.5 лет, 216 стран и территорий, 2024). Значения IMF за 2026 — оценки IMF (Oct 2026). Лицензия GPI: QoG «free for research use» — коммерческое использование требует разрешения IEP.',[
('Instagram',"""The world at New Year: 2026 in 5 numbers 🌍

👥 1.48 billion people in India, the most populous country
💰 $32.6 trillion: the US economy, the largest
📈 +22.3%: Guyana, the fastest growth of 191 economies
🕊️ Iceland, the most peaceful of 160 countries
⏳ 86.5 years: life expectancy in Monaco, the longest

Where does your country land? 300+ public datasets in BullDozer Stats, a source under every number. Link in bio.

#NewYear #WorldData #DataViz #Statistics #Geography #OpenData"""),
('Facebook',f"""The world at New Year: 2026 in 5 numbers 🌍

👥 1.48 billion people in India, the most populous country
💰 $32.6 trillion: the US economy, the largest
📈 +22.3%: Guyana, the fastest growth of 191 economies
🕊️ Iceland, the most peaceful of 160 countries
⏳ 86.5 years: life expectancy in Monaco, the longest

Sources: IMF World Economic Outlook, Oct 2026 (2026 estimates), Global Peace Index 2025, World Bank.

Where does your country land? 300+ public datasets, a source under every number:
{U('bulldozer','','facebook','newyear')}"""),
('Alt text','Six slides, "The world at New Year". 1: 2026 in 5 numbers. 2: India, 1.48 billion people, the most populous country in 2026 (IMF). 3: United States, $32.6 trillion GDP, the largest economy (IMF). 4: Guyana, +22.3% real GDP growth in 2026, the fastest of 191 economies (IMF). 5: Iceland, Global Peace Index score 1.095, the most peaceful of 160 countries (Global Peace Index 2025). 6: Monaco, 86.5 years of life expectancy, the longest of 216 countries and territories (World Bank, 2024).')],
[(f'Slide {i} Instagram',f'1229-bd-newyear-0{i}-ig.png','img') for i in range(1,7)]+[(f'Slide {i} Facebook',f'1229-bd-newyear-0{i}-fb.png','img') for i in range(1,7)]),
]
days.append(dict(date='2026-12-29',items=d29))
# ================= 30.12
SHIPS_IG="""New Year's Eve is a cruise day on Madeira 🛳️

On the port schedule (APRAM, as of 16 December):
Wed 30 Dec · Mein Schiff Relax, and Balmoral from 14:00
Thu 31 Dec · Balmoral, Mein Schiff 3, Ventura and Hamburg, plus the tall ship Santa Maria Manuela
Fri 1 Jan · Mein Schiff 7 at 01:30

Schedules change, so check on the day."""
d30=[
I('ADM','утро','Утром 30.12: сверить суда 30.12–1.01','Открыть azenha.ai/ativa/ships (или apram.pt/movimento-navios?port=ptfnc) и сверить с роликом r07 и текстами 30.12 и 31.12. По cruise_calls.json на 16.12: 30.12 Mein Schiff Relax 07:00–22:00, Balmoral с 14:00 (до 31.12 23:59); 31.12 Mein Schiff 3 07:00–01:00, Ventura 08:00–02:00, Hamburg 08:00 (рейд), Santa Maria Manuela 08:00 (рейд); 1.01 Mein Schiff 7 01:30. Если что-то изменилось — сказать, перерендерю r07 и NYE-картинки.',[]),
I('TT','13:00','Shorts: история левад (Ativa)','Шорт «История левад» из Видеотеки (EN, свой голос). Старая концовка без QR (с 33.1 с) заменена официальной концовкой Ativa; голос «Madeira Ativa: every official trail…» идёт поверх неё, длина 39 с. Перекодирован до 11.6 МБ. QR на карточке декодируется. Факты из ролика: левады с 1460-х, дождь на севере — поля на юге, 3000+ км вручную, rocheiros в плетёных корзинах на верёвках, тропа левадейру. Съёмка 29.11.2026, восток острова. Без X-видео. Картинка Pinterest-видео — первый кадр «550 years of levadas».',[
('TikTok',"""How do you move water across a mountain? By hand, for 550 years 💧

Madeira's levadas were begun in the 1460s. Rain fell in the north, the fields were in the south, so the islanders cut more than 3,000 km of channels along cliffs and through tunnels. Where the rock was sheer, the rocheiros worked hanging in wicker baskets on ropes.

Today the levadeiro's path is the trail you walk. Every official trail in Madeira Ativa. Link in bio.

#Madeira #Levada #MadeiraIsland #History #Hiking #Portugal"""),
('YouTube Shorts: title','How Madeira\'s levadas were built: 550 years of water channels #shorts'),
('YouTube Shorts: description',f"""Madeira's levadas were begun in the 1460s. Rain fell in the north, the fields were in the south, so more than 3,000 km of channels were cut by hand, along cliffs and through tunnels. Today the levadeiro's path beside the water is the trail people walk.

Filmed on a levada in the east of Madeira, own footage.

Every official trail and its status: {U('ativa','','youtube','levadas')}

#Madeira #Levada"""),
('Instagram Reels',"""550 years of levadas, in 39 seconds 💧

Begun in the 1460s, cut by hand along cliffs and through tunnels: more than 3,000 km of channels carrying rain from the north to the fields in the south.

Every official trail, its status and the story behind it, in Madeira Ativa. Link in bio.

#Madeira #Levada #MadeiraIsland #MadeiraHiking #History"""),
('Facebook Reels',f"""550 years of levadas, in 39 seconds 💧

Begun in the 1460s, cut by hand along cliffs and through tunnels: more than 3,000 km of channels carrying rain from the north to the fields in the south.

Every official trail, its status and the story behind it:
{U('ativa','','facebook','levadas')}"""),
('Pinterest video pin: title','How Madeira\'s levadas were built: 550 years of hand-cut water channels'),
('Pinterest video pin: description','Madeira\'s levadas were begun in the 1460s to carry rain from the wet north to the fields in the south. More than 3,000 km of channels were cut by hand, along cliffs and through tunnels; the rocheiros worked hanging in wicker baskets. The levadeiro\'s path beside the water is today\'s hiking trail. Check every official trail\'s status in Madeira Ativa.'),
('Pinterest video pin: link',U('ativa','','pinterest','levadas'))],[('Video 9:16','1230-levada-history-short.mp4','video')]),
I('X','14:00','BullDozer: 2026 in one chart — рост 10 крупнейших экономик (IMF)','График из imf-gdp-usd.json (топ-10 по ВВП 2026 в $) и imf-gdp-growth.json (рост 2026): Индия 7.0, Китай 4.5, США 2.3, Бразилия 2.2, Германия 1.3, Великобритания 1.3, Россия 0.9, Италия 0.8, Япония 0.7, Франция 0.4. Португалия +2.1 % — в подписи на картинке. 2026 = оценка IMF WEO Oct 2026. QR ?s=x проверен. Если до 29.12 12:00 придут цифры Search Console для «самой просматриваемой истории», пост можно заменить — иначе идёт этот график.',[
('X',f"""2026 in one chart: how fast the 10 largest economies grew.

India +7.0%, China +4.5%, US +2.3%, Brazil +2.2%. At the bottom: Japan +0.7%, France +0.4%.

IMF estimates, Oct 2026. Every country on BullDozer Stats:
{U('bulldozer','','x','growth')}"""),
('Alt text','Bar chart: real GDP growth in 2026 for the 10 largest economies by 2026 GDP. India 7.0%, China 4.5%, United States 2.3%, Brazil 2.2%, Germany 1.3%, United Kingdom 1.3%, Russia 0.9%, Italy 0.8%, Japan 0.7%, France 0.4%. Portugal: 2.1%. Source: IMF World Economic Outlook, October 2026, 2026 estimates.')],[('X image','1230-x-growth-2026.png','img')]),
I('IG','19:00','Reel r07 — суда на Новый год (Ativa), пересобран','Новый ролик вместо Social Kit r07 (там «SHIPS IN FUNCHAL» и нет QR): 5 карточек из cruise_calls.json (APRAM, fetched 16.12) + официальная концовка Ativa 3 с, 20.4 с; QR на карточке декодируется. Без звука — добавить музыку в приложении. Обложка 1230-r07-ships-cover.png (простой кадр). Утром 30.12 сверить суда (см. ADM); если список изменился — перерендерю. Те же цифры в тексте помечены «as of 16 December».',[
('Instagram',SHIPS_IG+"""

Every ship, day by day, in Madeira Ativa. Link in bio.

#NewYearsEve #CruiseShip #Madeira #MadeiraIsland #VisitMadeira"""),
('Facebook',SHIPS_IG+f"""

Every ship, day by day, in Madeira Ativa:
{U('ativa','ships','facebook','newyear')}"""),
('Alt text','Animated cards on a green background: cruise ships for New Year\'s Eve on Madeira. Wednesday 30 December: Mein Schiff Relax 07:00 to 22:00, Balmoral from 14:00. Thursday 31 December: Balmoral, Mein Schiff 3, Ventura, Hamburg at anchor, and the tall ship Santa Maria Manuela at anchor. Friday 1 January: Mein Schiff 7 arrives at 01:30. Port schedule: APRAM, as of 16 December 2026. Ends with the Madeira Ativa card and a QR code.'),
('Story: стикер-ссылка',U('ativa','ships','instagram','newyear'))],[('Reel 9:16','1230-r07-ships-reel.mp4','video'),('Cover','1230-r07-ships-cover.png','img')]),
I('TH','19:30','Threads: Reel r07 — суда на Новый год','Тот же ролик 1230-r07-ships-reel.mp4 (без звука). Сверить суда утром 30.12.',[
('Threads video',f"""New Year's Eve is a cruise day on Madeira 🛳️

On the port schedule as of 16 December: Mein Schiff Relax and Balmoral on the 30th; Balmoral, Mein Schiff 3, Ventura, Hamburg and the tall ship Santa Maria Manuela on the 31st; Mein Schiff 7 at 01:30 on 1 January. Schedules change, so check on the day.

Every ship, day by day: {U('ativa','ships','threads','newyear')}""")],[('Video 9:16','1230-r07-ships-reel.mp4','video')]),
I('PIN','21:00','Pin: What is EPS? (AlfaCat glossary)','Пин 1080×1620 в той же вёрстке, что beta (1219): нижняя полоса AlfaCat с «by Azenha.AI», QR ?s=pinterest проверен. Только акции, без ETF/крипто/валют.',[
('Title','What is EPS? Earnings per share, explained simply'),
('Description','EPS, earnings per share, is a company\'s net profit divided by its number of shares: the profit that belongs to one share. EPS rising over the years means the company earns more for each share. P/E is the share price divided by EPS. Compare a company with itself over time. Stocks and portfolio analysis in AlfaCat. Information, not investment advice.'),
('Link',U('alfacat','glossary/','pinterest','glossary')),
('Board','Investing Basics & Market Charts')],[('Pin','1230-pin-alfacat-eps.png','img')]),
]
days.append(dict(date='2026-12-30',items=d30))
# ================= 31.12
NYE="""Midnight over Madeira 🎆

About 8 minutes of fireworks from 58 launch sites: 26 on the slopes above the bay, 25 along the shore, 5 at sea and 2 on Porto Santo. In 2006 Guinness World Records named it the largest fireworks display in the world.

Four cruise ships and the tall ship Santa Maria Manuela are on the port schedule for 31 December (APRAM, as of 16 December)."""
d31=[
I('TT','18:00','Micro: What is a levada? (Ativa)','Микро-факт из Видеотеки (EN, 10 с, музыка своя). Старая концовка без QR (переход с ~7.7 с) заменена официальной концовкой Ativa 3 с, итого 10.7 с; QR декодируется. Обложка 1231-what-is-a-levada-cover.jpg — кадр с вопросом. Без IG/FB Reels, Pinterest/X/Threads-видео.',[
('TikTok',"""What is a levada? 💧

A narrow channel that carries water along the slope. Madeira has over 3,000 km of them, cut by hand since the 1460s, and the paths beside them are the island's favourite walks.

Every official trail and its status in Madeira Ativa. Link in bio.

#Madeira #Levada #MadeiraIsland #Hiking #Portugal"""),
('YouTube Shorts title','What is a levada? Madeira in 10 seconds #shorts'),
('YouTube Shorts description',f"""A levada is a narrow channel that carries water along the slope. Madeira has over 3,000 km of them, cut by hand since the 1460s.

Every official trail and its status: {U('ativa','','youtube','levadas')}

#Madeira #Levada""")],[('Video 9:16','1231-what-is-a-levada-short.mp4','video'),('Cover','1231-what-is-a-levada-cover.jpg','img')]),
I('IG','19:00','Fireworks: Midnight over Madeira (Ativa) + Story','Пересобрано из Social Kit x4-nye без Funchal. Факты: страница Events Madeira «Espetáculo de Fim de Ano» (проверено 17.12): 8 минут, 58 postos (26 в амфитеатре, 25 у берега, 5 в море, 2 на Порту-Санту), Guinness 2006. Суда 31.12 — cruise_calls.json (APRAM, 16.12): Balmoral, Mein Schiff 3, Ventura, Hamburg + Santa Maria Manuela. Утром 31.12 сверить суда. QR: -ig ?s=instagram, -fb ?s=facebook, story ?s=instagram — проверены. Сторис: стикер-ссылка поверх нижней пустой зоны над полосой.',[
('Instagram',NYE+"""

Feliz Ano Novo! Every ship the port expects is in Madeira Ativa. Link in bio.

#NewYearsEve #FelizAnoNovo #Fireworks #Madeira #MadeiraIsland #VisitMadeira"""),
('Facebook',NYE+f"""

Feliz Ano Novo! Every ship the port expects, day by day:
{U('ativa','ships','facebook','newyear')}"""),
('Story link sticker',U('ativa','ships','instagram','newyear')),
('Alt text','Green card: 31 December, midnight. Midnight over Madeira. 8 minutes, 58 launch sites: 26 on the slopes above the bay, 25 along the shore, 5 at sea, 2 on Porto Santo. Guinness World Records, 2006: the largest fireworks display in the world. Four cruise ships and the tall ship Santa Maria Manuela are on the port schedule for 31 December. Programme: Events Madeira; ship calls: APRAM; checked 16 December 2026. Madeira Ativa band with a QR code.')],
[('Post Instagram','1231-nye-ig.png','img'),('Post Facebook','1231-nye-fb.png','img'),('Story','1231-nye-story.png','img')]),
I('PIN','21:00','Pin: Madeira\'s New Year fireworks in numbers (Ativa)','Пин 1000×1500, полоса Ativa, QR ?s=pinterest проверен. Цифры: Events Madeira (8 мин, 58 точек, 26/25/5/2, Guinness 2006), APRAM на 16.12 (4 круизных судна + Santa Maria Manuela). Пин вечнозелёный, но строка про суда — на 2026; в следующем году её не переиспользовать.',[
('Title','Madeira New Year\'s Eve fireworks in numbers: 8 minutes, 58 launch sites'),
('Description','Madeira\'s New Year\'s Eve fireworks: about 8 minutes at midnight from 58 launch sites, 26 on the slopes above the bay, 25 along the shore, 5 at sea and 2 on Porto Santo. In 2006 Guinness World Records named it the largest fireworks display in the world. For 31 December 2026 the port expected four cruise ships and the tall ship Santa Maria Manuela. Events and ships in Madeira Ativa.'),
('Link',U('ativa','events','pinterest','newyear')),
('Board','Madeira Travel Tips')],[('Pin','1231-pin-nye-fireworks.png','img')]),
]
days.append(dict(date='2026-12-31',items=d31))
# ================= 1.01
PGL="""Feliz Ano Novo! 🎉 5 New Year phrases the way Portugal says them:

Feliz Ano Novo! · Happy New Year!
Bom Ano! — Igualmente! · Happy New Year! — Same to you!
um Próspero Ano Novo · a prosperous New Year
a passagem de ano · New Year's Eve, the night itself
as doze passas · the twelve raisins, one for each chime at midnight"""
d01=[
I('TG','утро','Weekend pick · 2–3 Jan (draft)','Канал @madeira_ativa, черновик на пятницу 1.01. События из events.json Ativa (на 16.12): утром сверить, календарь пополняется. G.P. dos Reis (6.3 км, 3.01) — сверить время и место старта. Без «Funchal». Строка о тропах — ссылка на бота, без цифр.',[
('Post',f"""Weekend pick · 2–3 Jan

Saturday: from noon, Christmas street entertainment by the natural pools of Porto Moniz. At 17:00, Christmas in Câmara de Lobos on Praça da Autonomia.

Sunday: Christmas in Camacha from 09:00 on Largo da Achada, or Christmas in Santana from 10:00 on Praça da Cidade. Runners: the G.P. dos Reis road race, 6.3 km.

The Christmas Market and the Ethnographic Village stay open until 10 January.

Before any walk, check which trails are open: t.me/madeira_ebot?start=channel-trails
Full weekend: {U('ativa','','telegram','weekend')}""")]),
I('TT','11:00','Short: New Year phrases in European Portuguese (PapaGaio)','Файлы EXISTS: 0101-pg-newyear-short.mp4 (20.5 с, 5 фраз + концовка PapaGaio) и обложка 0101-pg-newyear-cover.png. Звуковой дорожки нет — добавить музыку в приложении. Фразы на экране: Feliz Ano Novo / Bom Ano — Igualmente / um Próspero Ano Novo / a passagem de ano / as doze passas.',[
('TikTok',PGL+"""

Practise them free in PapaGaio. Link in bio.

#FelizAnoNovo #EuropeanPortuguese #LearnPortuguese #Portugal #NewYear #Portuguese"""),
('YouTube Shorts title','5 New Year phrases in European Portuguese 🎉 #shorts'),
('YouTube Shorts description',PGL+f"""

A dictionary and AI coach for European Portuguese: {U('papagaio','','youtube','newyear')}

#FelizAnoNovo #EuropeanPortuguese"""),
('Instagram Reels',PGL+"""

Practise them free in PapaGaio. Link in bio.

#FelizAnoNovo #EuropeanPortuguese #LearnPortuguese #Portugal #NewYear"""),
('Facebook Reels',PGL+f"""

Practise them free in PapaGaio:
{U('papagaio','','facebook','newyear')}"""),
('Pinterest video title','5 New Year phrases in European Portuguese: Feliz Ano Novo and more'),
('Pinterest video description','How Portugal says Happy New Year: Feliz Ano Novo!, Bom Ano! (answer: Igualmente!), um Próspero Ano Novo, a passagem de ano (New Year\'s Eve) and as doze passas, the twelve raisins eaten at midnight, one for each chime. European Portuguese with example sentences in PapaGaio.'),
('Pinterest video link',U('papagaio','','pinterest','newyear')),
('Pinterest video board','European Portuguese')],[('Video 9:16','0101-pg-newyear-short.mp4','video'),('Cover','0101-pg-newyear-cover.png','img')]),
I('IG','19:00','Carousel: PapaGaio — New Year phrases','Файлы EXISTS: 0101-pg-newyear-01..06-ig.png (QR ?s=instagram) и -fb.png (?s=facebook). 6 слайдов: обложка + 5 фраз с примерами.',[
('Instagram',"""New Year phrases they use in Portugal 🎉 Swipe for all five, with an example each:

1. Feliz Ano Novo! · Happy New Year!
2. Bom Ano! — Igualmente! · the short greeting and the reply
3. um Próspero Ano Novo · the classic line on cards
4. a passagem de ano · New Year's Eve, the night itself
5. as doze passas · twelve raisins at midnight, a wish for each

Which one will you use tonight? Practise them free in PapaGaio. Link in bio.

#FelizAnoNovo #EuropeanPortuguese #LearnPortuguese #Portugal #PortugueseLanguage"""),
('Facebook',f"""New Year phrases they use in Portugal 🎉 Swipe for all five, with an example each:

1. Feliz Ano Novo! · Happy New Year!
2. Bom Ano! — Igualmente! · the short greeting and the reply
3. um Próspero Ano Novo · the classic line on cards
4. a passagem de ano · New Year's Eve, the night itself
5. as doze passas · twelve raisins at midnight, a wish for each

Practise them free in PapaGaio:
{U('papagaio','','facebook','newyear')}"""),
('Alt text','Six dark green slides with green accents. 1: New Year phrases they use in Portugal, 5 phrases for the passagem de ano. 2: Feliz Ano Novo! Happy New Year! Example: "Feliz Ano Novo! Que 2027 te traga muita saúde." 3: Bom Ano! — Igualmente! Happy New Year! Same to you! 4: um Próspero Ano Novo, a prosperous New Year: "Boas Festas e um Próspero Ano Novo!" 5: a passagem de ano, New Year\'s Eve: "O que vais fazer na passagem de ano?" 6: as doze passas, the twelve raisins: "À meia-noite comem-se doze passas, uma por cada badalada." PapaGaio band with a QR code on each slide.')],
[(f'Slide {i} Instagram',f'0101-pg-newyear-0{i}-ig.png','img') for i in range(1,7)]+[(f'Slide {i} Facebook',f'0101-pg-newyear-0{i}-fb.png','img') for i in range(1,7)]),
I('TH','19:00','Threads: New Year phrases (PapaGaio)','Видео EXISTS 0101-pg-newyear-short.mp4 (без звука).',[
('Threads',f"""Feliz Ano Novo! 🎉 How Portugal says it:

Feliz Ano Novo! · Happy New Year!
Bom Ano! — Igualmente! · Same to you!
um Próspero Ano Novo · a prosperous New Year
a passagem de ano · New Year's Eve
as doze passas · twelve raisins at midnight

Which one did you hear last night? {U('papagaio','','threads','newyear')}""")],[('Video 9:16','0101-pg-newyear-short.mp4','video')]),
I('PIN','21:00','Pin: 5 New Year phrases in European Portuguese (PapaGaio)','Файл EXISTS 0101-pin-pt-new-year-phrases.png (полоса PapaGaio).',[
('Title','5 New Year phrases in European Portuguese, the way Portugal says them'),
('Description','Feliz Ano Novo! (Happy New Year!), Bom Ano! (the short form), um Próspero Ano Novo (a prosperous New Year), a passagem de ano (New Year\'s Eve, the night itself) and as doze passas: at midnight in Portugal you eat twelve raisins, one per chime, with a wish for each. Practise European Portuguese free in PapaGaio.'),
('Link',U('papagaio','','pinterest','newyear')),
('Board','European Portuguese')],[('Pin','0101-pin-pt-new-year-phrases.png','img')]),
]
days.append(dict(date='2027-01-01',items=d01))
# ================= 2.01
GT="""Guess the trail 🥾 Four clues:

1. 1.3 km, about 20 minutes
2. Caniço, south-east Madeira
3. Named after a water mill
4. The ruins of that mill are on the path"""
d02=[
I('YT','11:00','Long: Madeira levada slow walk, music only (Ativa)','Миниатюра EXISTS 0102-yt-slow-walk-thumb.jpg. Видео делает long-video job (ativa_madeira_levada_slow_walk_music_only, 4:28 + концовка). Участок — неклассифицированная левада, название в тексте не даю. На 1:52 видно закрытый мост PR 10 с подписью «It was officially closed» — решение за вами (закрытые тропы не продвигаем; в тексте PR 10 не упоминается). Музыка в ролике: проверить лицензию/Content ID в Studio после загрузки. Категория Travel & Events, не для детей.',[
('Title','Madeira Levada Slow Walk: Water, Forest, No Talking (Music Only)'),
('Description',f"""A slow walk beside a levada on Madeira: running water, moss, tall trees and nothing else. No narration, just music, for a few quiet minutes.

Levadas are the island's water channels, cut by hand since the 1460s; the path beside the water is where people walk today. Filmed in the east of Madeira, own footage.

Before you go: which official trails are open today, with distances and profiles, in Madeira Ativa:
{U('ativa','','youtube','slowwalk')}

#Madeira #Levada #SlowTV"""),
('Tags','madeira, levada, madeira levada walk, slow walk, slow tv, relaxing walk, nature walk, madeira island, hiking madeira, forest walk, water sounds, madeira ativa'),
('Pinned comment','Would you walk this levada on a misty morning or a sunny afternoon? 🌲 Before any walk, check which official trails are open today in Madeira Ativa (link in the description).')]),
I('TT','18:00','Quiz: guess the trail — PR 23 (Ativa)','Файлы EXISTS: 0102-pr23-guess-trail-short.mp4 (23.8 с, свой звук, концовка Ativa) и обложка 0102-pr23-guess-trail-cover.jpg. Подсказки из ролика: 1.3 км, ~20 мин (табличка; в Ativa по OSM 0.9 км), Caniço, мельница, руины мельницы; ответ — PR 23 Vereda da Levada da Azenha. Статус PR 23 в levadas.json на 13.12 — open: утром 2.01 сверить, если закрыт — не ставить. X-видео по желанию. Без Threads-видео.',[
('TikTok',GT+"""

Got it? Answer at the end, check it in the comments. Its status today is in Madeira Ativa. Link in bio.

#Madeira #GuessTheTrail #Levada #MadeiraIsland #Hiking #Portugal"""),
('YouTube Shorts title','Guess the Madeira trail from 4 clues #shorts'),
('YouTube Shorts description',GT+f"""

The answer is at the end: PR 23, Vereda da Levada da Azenha, an official trail in Caniço.

Check its status before you go: {U('ativa','','youtube','pr23')}

#Madeira #Levada"""),
('Instagram Reels',GT+"""

Answer at the end. Tell us if you guessed it! Its status today is in Madeira Ativa. Link in bio.

#Madeira #GuessTheTrail #Levada #MadeiraIsland #MadeiraHiking"""),
('Facebook Reels',GT+f"""

Answer at the end. Tell us if you guessed it! Check its status today:
{U('ativa','','facebook','pr23')}"""),
('X video',f"""Guess the Madeira trail from 4 clues 🥾

1.3 km, about 20 minutes · Caniço · named after a water mill · the mill's ruins are on the path

Answer at the end. Status today:
{U('ativa','','x','pr23')}"""),
('Pinterest video title','Guess the trail: a short Madeira levada named after a water mill'),
('Pinterest video description','A Madeira trail quiz in four clues: 1.3 km and about 20 minutes, in Caniço in the south-east, named after a water mill whose ruins are on the path. The answer: PR 23 Vereda da Levada da Azenha, one of the shortest official trails on the island. Check its status in Madeira Ativa before you go.'),
('Pinterest video link',U('ativa','','pinterest','pr23')),
('Pinterest video board','Madeira Levada Hikes')],[('Video 9:16','0102-pr23-guess-trail-short.mp4','video'),('Cover','0102-pr23-guess-trail-cover.jpg','img')]),
I('SC','18:30','Snapchat: guess the trail (PR 23 short)','Тот же файл 0102-pr23-guess-trail-short.mp4 (EXISTS). Ссылок в Snapchat нет.',[
('Snapchat','Guess the Madeira trail from 4 clues 🥾 Answer at the end!')],[('Video 9:16','0102-pr23-guess-trail-short.mp4','video')]),
I('IG','19:00','Reel r09 — BullDozer Stats','Файлы EXISTS: 0102-r09-bulldozer-reel.mp4 (12 с, концовка BullDozer с QR) и обложка 0102-r09-bulldozer-cover.png. Без звука — добавить музыку в приложении. На экране: «300+ public datasets, every number sourced», «Country quiz: one mystery country, clue by clue», «Free · no account · no ads».',[
('Instagram',"""The world in numbers. Sourced. 🌍

300+ public datasets, a source under every number. Play the country quiz: one mystery country, clue by clue. Can you guess it?

BullDozer Stats is free, no account, no ads. Link in bio.

#WorldData #DataViz #Statistics #Geography #OpenData #CountryQuiz"""),
('Facebook',f"""The world in numbers. Sourced. 🌍

300+ public datasets, a source under every number. Play the country quiz: one mystery country, clue by clue. Can you guess it?

Free, no account, no ads:
{U('bulldozer','','facebook','bulldozer')}"""),
('Story link sticker',U('bulldozer','','instagram','bulldozer'))],[('Reel 9:16','0102-r09-bulldozer-reel.mp4','video'),('Cover','0102-r09-bulldozer-cover.png','img')]),
I('PIN','21:00','Pin: EU renewable electricity, top 10 (BullDozer Stats)','Файл EXISTS 0102-pin-eu-renewables.png. Данные: Our World in Data (CC BY 4.0), 2024; Португалия 4-я из 27 с 85.2 %.',[
('Title','Which EU countries make the most electricity from renewables? Top 10, 2024'),
('Description','Share of electricity from renewable sources in 2024, top 10 of the 27 EU countries: Luxembourg 90.7%, Denmark 89.2%, Austria 86.2%, Portugal 85.2%, Lithuania 84.3%, Latvia 73.5%, Croatia 73.4%, Sweden 69.4%, Germany 58.6%, Spain 57.3%. Four EU countries make more than 85%. Source: Our World in Data (CC BY 4.0). Explore it in BullDozer Stats.'),
('Link',U('bulldozer','','pinterest','renewables')),
('Board','World Data & Infographics')],[('Pin','0102-pin-eu-renewables.png','img')]),
]
days.append(dict(date='2027-01-02',items=d02))
issues=[
'29.12 Portugal guess-country: UPLOAD.md культурной карты упоминает выход Portugal Short 30.11 — проверьте канал YouTube; если шорт уже есть, Shorts пропустить (TikTok/X/Pinterest/Snapchat ставить).',
'29.12 YT «Cultural Map»: проверить, что видео не загружено 1.12 (UPLOAD.md). Видео 8:40 и субтитры/дубляж — от long-video job (на момент сборки файл vod/1229-yt-cultural-map-endcard.mp4 был ещё недописан). Глава «Next: Hofstede» убрана, т.к. отрезана.',
'29.12 LinkedIn: заполнить «Milestones this year: [CHECK: ...]» своим списком релизов или удалить строку.',
'Global Peace Index (пин 29.12, карусель 29.12, Portugal short): лицензия QoG «free for research use» — для коммерческого аккаунта формально нужно разрешение IEP (как с Hofstede). Решение за вами.',
'30.12 и 31.12: суда по APRAM на 16.12 — утром 30.12 сверить; при изменениях перерендерю r07 и NYE-картинки (пин тоже упоминает 4+1 судна).',
'30.12 X: если пришли цифры Search Console для «самой просматриваемой истории 2026» — пост можно заменить, иначе IMF-график.',
'Видео без звука (добавить музыку в приложении): r07 30.12, PapaGaio short 1.01, r09 2.01.',
'Концовки видео: QR на официальной карточке ведёт на https://azenha.ai/qr/<app> без ?s=платформы — так устроена сама карточка.',
'2.01 YT slow walk: на 1:52 закрытый мост PR 10 с подписью «It was officially closed» — решение за вами. Проверить лицензию музыки после загрузки.',
'2.01 PR 23: статус в levadas.json на 13.12 — open; утром 2.01 сверить. 1.01 TG: G.P. dos Reis 3.01 — сверить место/время старта.',
]
# ---- checks
def xlen(t): return len(re.sub(r'https?://\S+','x'*23,t))
bad=[]
for d in days:
    for it in d['items']:
        for t in it['texts']:
            L=t['label'];s=t['text']
            if re.search('(?i)funchal',s): bad.append(('FUNCHAL',d['date'],L))
            if re.search(r'(?i)\betf|crypto|forex',s): bad.append(('ALFA',d['date'],L))
            if L.startswith('X') and xlen(s)>280: bad.append(('X',d['date'],L,xlen(s)))
            if 'Threads' in L and len(s)>500: bad.append(('TH',d['date'],L,len(s)))
            if ('title' in L.lower() and ('Pinterest' in L or L=='Title' or 'pin' in L.lower())) and len(s)>100: bad.append(('PTITLE',d['date'],L,len(s)))
            if ('description' in L.lower() and ('Pinterest' in L or L=='Description' or 'pin' in L.lower())) and it['ch']!='YT' and len(s)>500: bad.append(('PDESC',d['date'],L,len(s)))
            if it['ch']=='YT' and L=='Title' and len(s)>100: bad.append(('YTT',L))
            if L.startswith('Instagram') and 'http' in s: bad.append(('IGLINK',d['date'],L))
            n=len(re.findall(r'(?<![\w&])#\w+',s))
            if (L.startswith('Instagram') or L.startswith('TikTok')) and not (4<=n<=7): bad.append(('HASH',d['date'],L,n))
            if not (L.startswith('Instagram') or L.startswith('TikTok')) and n>3: bad.append(('HASH>3',d['date'],L,n))
            if 'Shorts' in L and 'title' in L.lower() and len(s)>100: bad.append(('STITLE',L))
print(bad)
import os
for d in days:
    for it in d['items']:
        for f in it['files']:
            p=SMM_ROOT+'/program/'+f['path']
            if not os.path.exists(p): print('MISSING',p)
            elif os.path.getsize(p)>14e6: print('BIG',p)
json.dump(dict(days=days,issues=issues),open(SMM_ROOT+'/work/b1229/result.json','w'),ensure_ascii=False,indent=1)
