import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import json, re

def L(app, path, src, camp):
    return f"https://azenha.ai/{app}/{path}?utm_source={src}&utm_medium=social&utm_campaign={camp}"

def xlen(t):
    t2 = re.sub(r'https?://\S+', 'x' * 23, t)
    n = 0
    for ch in t2:
        n += 2 if ord(ch) > 0x10FF else 1
    return n

def it(ch, time, title, note, texts, files):
    return {"ch": ch, "time": time, "title": title, "note": note,
            "texts": [{"label": a, "text": b} for a, b in texts],
            "files": [{"label": a, "path": "m/d/" + p, "kind": k} for a, p, k in files]}

V = "video"; I = "img"
days = []

# ---------------- 2027-01-03 ----------------
r02_files = [("Видео 9:16, 12 с", "0103-r02-levada-reel.mp4", V), ("Обложка", "0103-r02-levada-cover.png", I)]
quiz = ("Guess the levada from its elevation profile: 1,692 m down to 507 m.\n"
        "A) PR 6 Levada das 25 Fontes\nB) PR 1.1 Vereda da Ilha\nC) PR 8 Vereda da Ponta de São Lourenço\n"
        "A, B or C? The answer is at the end.")
d3 = [
    it("TT", "18:00", "Short: Guess the levada r02 — TikTok + YouTube Shorts",
       "Ролик r02 без звука: добавить музыку в приложении (TikTok/YouTube). В конце официальная карточка Ativa с QR (проверено: azenha.ai/qr/ativa). Ответ в ролике: B, PR 1.1 Vereda da Ilha (профиль из levadas.json: 1692 → 507 м). Все три тропы открыты на 16.12 (trails_status.json) — утром 3.01 проверить. X-видео не делаем. Pinterest-видео по желанию, доска Madeira Levada Hikes.",
       [("TikTok", quiz + "\n\nMore profiles in Guess the Levada, free in Madeira Ativa. Link in bio.\n\n#Levadas #MadeiraHiking #LevadaWalk #Madeira #MadeiraIsland #HikingQuiz"),
        ("YouTube Shorts: title", "Guess the levada from its profile: A, B or C? #Madeira #Levadas"),
        ("YouTube Shorts: description", quiz + "\n\nMore profiles in Guess the Levada, free in Madeira Ativa:\n" + L("ativa", "levada-game", "youtube", "levada") + "\n\n#Madeira #Levadas #Hiking"),
        ("Pinterest video pin (по желанию): title", "Guess the Madeira levada from its elevation profile"),
        ("Pinterest video pin: description", "A Madeira hiking quiz: one elevation profile, 1,692 m down to 507 m, and three official trails to choose from: PR 6 Levada das 25 Fontes, PR 1.1 Vereda da Ilha or PR 8 Ponta de São Lourenço. The answer is at the end. More profiles in the free Guess the Levada game in Madeira Ativa, with each trail's status before you go."),
        ("Pinterest video pin: link", L("ativa", "levada-game", "pinterest", "levada"))],
       r02_files),
    it("IG", "19:00", "Reel r02 — Guess the levada (Madeira Ativa)",
       "Публиковать из приложения Instagram и добавить музыку (через Business Suite уйдёт без звука). Обложка — 0103-r02-levada-cover.png (кадр без плашки — допустимо). Этот же Reel r02 уже стоял 28.11 в Social Kit — если он вышел тогда, подпись всё равно та же; при желании отметить «ответ в комментарии завтра». Сторис по желанию: стикер-ссылка на игру.",
       [("Instagram", quiz + "\n\nMore profiles in Guess the Levada, free in Madeira Ativa. Link in bio.\n\n#Levadas #LevadaWalk #MadeiraHiking #PR1 #PR6 #PR8 #Madeira"),
        ("Facebook", quiz + "\n\nMore profiles in Guess the Levada, free in Madeira Ativa.\n" + L("ativa", "levada-game", "facebook", "levada")),
        ("Stories (по желанию)", "Which levada is this? A, B or C 👀\nPlay Guess the Levada 👇\n\nСтикер-ссылка: " + L("ativa", "levada-game", "instagram", "levada"))],
       r02_files),
    it("PIN", "21:00", "Pin: PR 1.1 Vereda da Ilha — profile and facts (Madeira Ativa)",
       "Доска Madeira Levada Hikes. Цифры на пине сверены с levadas.json (official: 8.2 км, 3 ч, Moderate, 1764/490 м; автобусы 103 и 138 в ~270 м от конца). Статус PR 1.1 на 16.12: open — утром 3.01 проверить; если закрыта, пин перенести. Тропа платная (IFCN booking + fee). Вечером совпадает с ответом квиза r02 (B).",
       [("Title", "PR 1.1 Vereda da Ilha, Madeira: 8.2 km downhill from Pico Ruivo"),
        ("Description", "PR 1.1 Vereda da Ilha runs one way from the Pico Ruivo shelter down to Ilha: 8.2 km, about 3 hours, moderate, from 1,764 m to 490 m and downhill all the way. Buses 103 and 138 stop about 270 m from the end in Ilha, so no car shuttle is needed. Classified trail: book and pay the IFCN fee, and check today's status in Madeira Ativa before you go."),
        ("Link", L("ativa", "trail/pr-1-1-vereda-da-ilha", "pinterest", "levada"))],
       [("Пин 1000×1500", "0103-pin-pr1-1-vereda-da-ilha.png", I)]),
]
days.append({"date": "2027-01-03", "items": d3})

# ---------------- 2027-01-04 ----------------
week1 = """This week on Madeira · 4 – 10 Jan

🎄 The last days of Christmas
Tue 5 · 15:00 Cantar dos Reis, Porto Moniz town hall
Tue 5 · 18:30 Christmas in Câmara de Lobos, Curral das Freiras
Tue 5 · 19:00 Vamos Cantar os Reis, Jardim Municipal [CHECK: 18:00 on eventsmadeira]
Tue 5 · 20:00 Christmas in Santana, last night
Tue 5 · Vila Natal in Ponta do Sol, last day
Wed 6 · Christmas Village on Praça do Município, last day
Fri 8 · 17:00 Christmas in Câmara de Lobos, Praça da Autonomia
Sat 9 · Christmas in Ribeira Brava on the seafront, last day
Sun 10 · 15:00 Christmas in Câmara de Lobos, Praça da Autonomia
Sun 10 · Christmas Market on Av. Arriaga and the Ethnographic Village on Largo da Restauração, last day

🎻 Music
Thu 7 · 21:30 Solistas OCM wind quintet, Reid's Palace
Sat 9 · 18:00 OCM chamber music: Quinteto de Sopros Atlântida, Assembleia Legislativa (Colégio dos Jesuítas)

🏃 Sport
Sat 9 · 18:15 Madeira Orienteering Festival, Night Sprint, Botanical Garden (€5)
Sun 10 · Câmara de Lobos run, 9.4 km
Sun 10 · 15:30 CD Nacional vs Gil Vicente, Estádio da Madeira

🥾 Trails, as of [CHECK: date] (IFCN)
[CHECK: open] open · [CHECK: partial] partly open · [CHECK: closed] closed, of 44.
Classified trails need a booking and a fee. Live: t.me/madeira_ebot

💡 Wed 6 is Dia de Reis: bolo-rei and the Epiphany songs. The words in European Portuguese: @papagaio_ebot

Everything else: """ + L("ativa", "", "telegram", "week-1").replace("ativa/?", "ativa/?")

dc = """🟢 Trail status snapshot — [CHECK: date] Jan 2027
Of 44 official trails: [CHECK: 27] open · [CHECK: 1] partially open · [CHECK: 16] closed (source: IFCN, via Madeira Ativa).
⚠️ Classified trails work with booking and a fee (model in force since 1 Jan 2026) — check IFCN's FAQ before you go.
Live status, today's weather along each route and IPMA warnings: """ + L("ativa", "", "discord", "trail_status") + """
Walked one today? Post: trail · date · conditions (dry / muddy / foggy / closed)."""

rain_files = [("Видео 9:16, 10.6 с", "0104-rain-true-false-short.mp4", V), ("Обложка", "0104-rain-true-false-cover.jpg", I)]
rain_core = ("True or false: on Madeira, most rain falls in the south.\n\n"
             "False. The rain falls on the north side. The sun and the farms are on the south: that is why the levadas exist, carrying water from one side of the island to the other.")
lto_x = ("China scores 118 on Hofstede's long-term orientation. Pakistan: 0.\n\n"
         "Japan 80, the US 29, median 39 across 26 countries. High means perseverance and thrift for the future; low, respect for tradition and the present.\n"
         + L("bulldozer", "dataset/hofstede-long-term/", "x", "culture"))
xmas_ig = ("Christmas isn't over yet on Madeira.\n\n"
           "Cantar os Reis, the Epiphany songs, on 5 January: 15:00 at the Porto Moniz town hall and 19:00 in the Jardim Municipal. "
           "The Christmas Village on Praça do Município is open until 6 January, Christmas in Ribeira Brava until 9 January, "
           "and the Christmas Market on Av. Arriaga and the Ethnographic Village on Largo da Restauração until 10 January.\n\n")
d4 = [
    it("TG", "утро", "Week 1 — This week on Madeira (4–10 Jan)",
       "Канал @madeira_ativa. События из events.json (16.12) и eventsmadeira.json. Утром: заполнить блок троп по живому статусу (на 16.12: 27 open · 1 partial · 16 closed из 44) и удалить [CHECK]. Время Vamos Cantar os Reis: events.json/DRC 19:00, eventsmadeira 18:00 — сверить на сайте DRC. Night Sprint 9.01 есть только в events.json — если не подтверждается, строку убрать. Ссылки на бота без ?start=, пока ветка telegram-start-deeplinks не в main.",
       [("Post", week1)], []),
    it("DC", "утро", "#trail-conditions — trail status snapshot (pin)",
       "Канал #trail-conditions, закрепить, старый снимок 15.12 открепить. Цифры [CHECK] — значения на 16.12 (trails_status.json): 27 / 1 / 16; утром заменить на текущие и поставить дату.",
       [("Discord", dc)], []),
    it("ADM", "утро", "Нужен новый длинный ролик на неделю 4–10.01",
       "Длинного YouTube-ролика на 4–10.01 в плане нет: заказать в сессии Video Generation (тема на выбор: Ativa — зимние левады или BullDozer — госдолг IMF под посты 5–6.01). Публикует владелец.",
       [], []),
    it("TH", "12:00", "Threads: True or false — rain in the south (video)",
       "Видео с музыкой (дорожка есть), реальная съёмка PR 23, не AI. Последние 3 с — карточка Ativa с QR. Утверждение «дожди на севере, солнце и хозяйства на юге» — из каталога видеотеки (micro-квест 4.01).",
       [("Threads", rain_core + "\n\nLevadas and trails, with today's status in Madeira Ativa:\n" + L("ativa", "levada", "threads", "rain"))],
       [("Видео", "0104-rain-true-false-short.mp4", V)]),
    it("X", "14:00", "Culture: long-term orientation — China 118, Pakistan 0 (BullDozer Stats)",
       "Цифры сверены с src/data/surveys/hofstede-long-term.json (26 стран, 2010; медиана 39). Лицензия Hofstede: free for research, commercial use needs permission — пост оставлен по решению от 16.12, но учитывать риск. Португалии в этом наборе нет.",
       [("X", lto_x),
        ("Alt text", "Bar chart from BullDozer Stats: Hofstede long-term orientation scores for 26 countries, highest to lowest. China is highest at 118, Japan 80, United States 29, Pakistan lowest at 0. A dashed line marks the median of 39. Source: Hofstede cultural dimensions, 2010 index values.")],
       [("Картинка X 1200×675", "0104-x-long-term-orientation.png", I)]),
    it("TT", "18:00", "Short: True or false — does most rain fall in the south? (Madeira Ativa)",
       "Ролик со звуком (музыка уже есть), обложка 0104-rain-true-false-cover.jpg. Конечная карточка Ativa с QR проверена. IG/FB Reels этого ролика — днём или как Trial Reel (в 19:00 выходит пост).",
       [("TikTok", rain_core + "\n\nEvery levada and its status today in Madeira Ativa. Link in bio.\n\n#Madeira #Levadas #MadeiraIsland #TrueOrFalse #MadeiraHiking"),
        ("YouTube Shorts: title", "True or false: most of Madeira's rain falls in the south? #Madeira #Levadas"),
        ("YouTube Shorts: description", rain_core + "\n\nLevadas and trails in Madeira Ativa:\n" + L("ativa", "levada", "youtube", "rain") + "\n\n#Madeira #Levadas #Shorts"),
        ("Instagram Reels", rain_core + "\n\nEvery levada and its status today in Madeira Ativa. Link in bio.\n\n#Madeira #Levadas #MadeiraIsland #LevadaWalk #TrueOrFalse"),
        ("Facebook Reels", rain_core + "\n\nEvery levada and its status today in Madeira Ativa:\n" + L("ativa", "levada", "facebook", "rain"))],
       rain_files),
    it("IG", "19:00", "Post: Christmas isn’t over yet (Madeira Ativa)",
       "Картинки: 0104-x5-still-ig.png (QR ?s=instagram) и 0104-x5-still-fb.png (QR ?s=facebook), проверены. ВАЖНО: Vamos Cantar os Reis 5.01 — DRC/events.json 19:00 Jardim Municipal, eventsmadeira 18:00; на картинке 19:00. Утром сверить; если 18:00 — поправить текст (картинку можно оставить только при совпадении). Старый текст из Social Kit говорил «Praça do Povo» — неверно, не использовать. Сторис по желанию.",
       [("Instagram", xmas_ig + "Every date in Madeira Ativa. Link in bio.\n\n#CantarOsReis #NatalNaMadeira #MadeiraChristmas #Madeira #MadeiraIsland"),
        ("Facebook", xmas_ig + "Every date in Madeira Ativa:\n" + L("ativa", "events", "facebook", "xmas")),
        ("Alt text", "Poster on dark green: \"Still on in January. Christmas isn't over yet.\" A list of dates: 5 Jan 15:00, Cantar os Reis, Epiphany songs, Porto Moniz town hall; 5 Jan 19:00, Cantar os Reis, Jardim Municipal; until 6 Jan, Christmas Village, Praça do Município; until 9 Jan, Christmas in Ribeira Brava on the seafront; until 10 Jan, Christmas Market on Av. Arriaga and Ethnographic Village on Largo da Restauração. Madeira Ativa band with QR code at the bottom."),
        ("Stories (по желанию)", "Christmas isn't over yet 🎄\nCantar os Reis on 5 January, markets until the 10th.\nEvery date 👇\n\nСтикер-ссылка: " + L("ativa", "events", "instagram", "xmas"))],
       [("Instagram 1080×1350", "0104-x5-still-ig.png", I), ("Facebook 1080×1350", "0104-x5-still-fb.png", I)]),
    it("PIN", "21:00", "Video pin: True or false — where Madeira’s rain falls (Madeira Ativa)",
       "Видео-пин, обложка 0104-rain-true-false-cover.jpg. Доска Madeira Levada Hikes.",
       [("Title", "True or false: most of Madeira's rain falls in the south?"),
        ("Description", "A quick Madeira levada quiz. False: the rain falls on the north side of the island, while the sun and the farms are on the south. That is why the levadas exist, the water channels that carry it across. Filmed on PR 23 Levada da Azenha. Every levada and its status today in the free Madeira Ativa app."),
        ("Link", L("ativa", "levada", "pinterest", "rain"))],
       rain_files),
]
days.append({"date": "2027-01-04", "items": d4})

# ---------------- 2027-01-05 ----------------
li = """Case: one IMF table, one readable page.

The IMF publishes general government gross debt for 193 economies. On BullDozer Stats it becomes a single page: 2019 to 2026, every country ranked, the change since any year, and the source under every number.

What one question shows, change 2020 → 2025 across the 27 EU countries:
• 17 of 27 cut their debt ratio
• Greece −63 points of GDP, Cyprus −59, Portugal −44
• 10 rose, Finland the most at +13

BullDozer Stats by Azenha.AI: take a public dataset, check it, and let it answer a question in one view.

Source: IMF World Economic Outlook, October 2026.
""" + L("bulldozer", "dataset/imf-govt-debt/", "linkedin", "debt") + "\n\n#OpenData #DataVisualization #PublicFinance"

r10_files = [("Видео 9:16, 12 с", "0105-r10-alfacat-reel.mp4", V), ("Обложка", "0105-r10-alfacat-cover.png", I)]
r10_core = "Markets without the noise: end-of-day market data, theme baskets, a screener of 2,500+ stocks, Ask AI, news and a portfolio.\n\nAlfaCat is free, with no account and no ads. Information, not investment advice."
d5 = [
    it("LI", "09:00", "Case: IMF government debt — macro data in one page (BullDozer Stats)",
       "Цифры сверены с src/data/macro/imf-govt-debt.json (IMF WEO Oct 2026, 193 экономики, 2019–2026): 17 из 27 стран ЕС снизили долг 2020→2025; Греция −63.3, Кипр −58.6, Португалия −44.4, Финляндия +13.1. Картинка 0105-li-imf-debt.png, QR ?s=linkedin проверен.",
       [("LinkedIn", li)],
       [("Картинка LinkedIn 1200×627", "0105-li-imf-debt.png", I)]),
    it("TT", "18:00", "Short: AlfaCat r10 — TikTok + YouTube Shorts",
       "Ролик r10 без звука: добавить музыку в приложении. На экране «Screener: 2,500+ stocks» — подтверждено: в скринере alfacat ~2 546 акций (без ETF/крипты/FX). НЕ писать «2,600+». Конечная карточка AlfaCat с QR проверена.",
       [("TikTok", r10_core + " Link in bio.\n\n#StockMarket #Stocks #StockScreener #MarketData #Investing"),
        ("YouTube Shorts: title", "AlfaCat: stock markets without the noise #Stocks #StockMarket"),
        ("YouTube Shorts: description", r10_core + "\n\n" + L("alfacat", "", "youtube", "alfacat") + "\n\n#Stocks #StockMarket #Shorts")],
       r10_files),
    it("IG", "19:00", "Reel r10 — AlfaCat: markets without the noise",
       "Публиковать из приложения Instagram с музыкой. Обложка 0105-r10-alfacat-cover.png. Никогда не писать «2,600+» (в старом Social Kit так было). Только акции и портфель — без ETF, крипты, валют. r10 уже выходил 8.12 по Social Kit — повтор по плану.",
       [("Instagram", r10_core + " Link in bio.\n\n#StockMarket #MarketData #StockScreener #Stocks #MarketNews"),
        ("Facebook", r10_core + "\n" + L("alfacat", "", "facebook", "alfacat")),
        ("Stories (по желанию)", "Markets without the noise 📈\nFree, no account, no ads 👇\n\nСтикер-ссылка: " + L("alfacat", "", "instagram", "alfacat"))],
       r10_files),
    it("SC", "19:30", "Snapchat: AlfaCat r10 short",
       "Snapchat: ссылки не работают, только текст. Добавить музыку в Snapchat.",
       [("Snapchat", "Markets without the noise 📈 AlfaCat: free stock data, no account, no ads. Search AlfaCat in the app store.")],
       [("Видео", "0105-r10-alfacat-reel.mp4", V)]),
    it("PIN", "21:00", "Pin: Who cut public debt since 2020? 27 EU countries (BullDozer Stats)",
       "Доска World Data & Infographics. Цифры сверены с imf-govt-debt.json. QR ?s=pinterest проверен.",
       [("Title", "Who cut public debt since 2020? 27 EU countries, IMF data"),
        ("Description", "Change in general government gross debt from 2020 to 2025, in points of GDP, for all 27 EU countries. 17 of 27 cut their debt ratio: Greece −63, Cyprus −59 and Portugal −44 cut it the most. Ten rose, Finland the most at +13. Source: IMF World Economic Outlook, October 2026. Every country and year on BullDozer Stats."),
        ("Link", L("bulldozer", "dataset/imf-govt-debt/", "pinterest", "debt"))],
       [("Пин 1000×1500", "0105-pin-imf-debt-cuts.png", I)]),
]
days.append({"date": "2027-01-05", "items": d5})

# ---------------- 2027-01-06 ----------------
reis = """Today is o Dia de Reis, Epiphany. Five words for it in European Portuguese:

👑 o Dia de Reis: Epiphany, 6 January
🐫 os Reis Magos: the Three Wise Men
🍰 o bolo-rei: the king cake, ring-shaped, with candied fruit
🫘 a fava: the dried bean inside. Whoever finds it buys next year's bolo-rei
🎶 cantar os Reis: going round singing the Epiphany songs

Practise them with PapaGaio: """ + L("papagaio", "", "threads", "reis")

mill_files = [("Видео 9:16, 10.6 с", "0106-first-mill-short.mp4", V), ("Обложка", "0106-first-mill-cover.jpg", I)]
mill_core = "Where was Madeira's first water mill?\n\nAt Caniço, by one old record: the Elucidário Madeirense. The place is still called Azenha, and PR 23 Levada da Azenha is named after it."
japan_x = ("205% of GDP: Japan's public debt in 2025, the highest in the G7. Down from 229% in 2020.\n\n"
           "Italy 137, the US 124, France 116, Canada 114, the UK 102, Germany 63.\n\n"
           "IMF World Economic Outlook, October 2026:\n" + L("bulldozer", "dataset/imf-govt-debt/", "x", "debt"))
bus_core = "136 bus lines and 2,722 stops on Madeira.\n\nCash only on board: 2.05 € within one municipality, 2.65 € between municipalities, 6.70 € on the Aerobus. Cheaper with a GIRO card: 1.45 € and 2.00 €."
r04_files = [("Видео 9:16, 12 с", "0106-r04-bus-reel.mp4", V), ("Обложка", "0106-r04-bus-cover.png", I)]
d6 = [
    it("TH", "12:00", "Threads: Dia de Reis in European Portuguese (PapaGaio)",
       "Только текст. Слова — стандартный pt-PT, написаны агентом; желательно, чтобы носитель проверил (в словаре PapaGaio проверено только «bacalhau»). Обычай с fava (кто найдёт — покупает bolo-rei в следующем году) — по заданию плана.",
       [("Threads", reis)], []),
    it("TT", "12:00", "Micro: Madeira’s first water mill (Ativa, PR 23)",
       "Ролик с музыкой, реальная съёмка PR 23 (не AI). Факт из каталога: первая мельница в Канису по Elucidário Madeirense. Статус PR 23 на 16.12: open. X-видео не делаем. Pinterest-видео — доска Madeira Levada Hikes. IG/FB Reels — днём (вечером Reel r04).",
       [("TikTok", mill_core + " Link in bio.\n\n#Madeira #MadeiraHistory #WaterMill #Levadas #MadeiraIsland"),
        ("YouTube Shorts — title", "Where was Madeira's first water mill? #Madeira #History"),
        ("YouTube Shorts — description", mill_core + "\n\nPR 23 Levada da Azenha in Madeira Ativa:\n" + L("ativa", "trail/pr-23-levada-da-azenha", "youtube", "mill") + "\n\n#Madeira #Levadas #Shorts"),
        ("Instagram Reels", mill_core + " Link in bio.\n\n#Madeira #MadeiraHistory #WaterMill #Levadas #MadeiraIsland"),
        ("Facebook Reels", mill_core + "\n" + L("ativa", "trail/pr-23-levada-da-azenha", "facebook", "mill")),
        ("Pinterest video pin — title", "Where was Madeira's first water mill? A short history fact"),
        ("Pinterest video pin — description", "Madeira's first water mill stood at Caniço, according to an old record, the Elucidário Madeirense. The place is still called Azenha, the Portuguese word for a water mill, and the short official trail PR 23 Levada da Azenha follows the channel there. Trail details and status in the free Madeira Ativa app."),
        ("Pinterest video pin — link / board", L("ativa", "trail/pr-23-levada-da-azenha", "pinterest", "mill") + "\nBoard: Madeira Levada Hikes")],
       mill_files),
    it("X", "14:00", "IMF debt — one number: Japan 205% (BullDozer Stats)",
       "Цифры сверены с imf-govt-debt.json: Japan 228.8 (2020) → 204.8 (2025); G7 2025: Italy 137.1, US 124.4, France 115.5, Canada 113.6, UK 102.1, Germany 62.7. QR ?s=x проверен.",
       [("X", japan_x),
        ("Alt text", "BullDozer Stats card: \"205% of GDP: Japan's public debt, the highest in the G7. Down from 229% in 2020.\" Bar chart of G7 general government gross debt in 2025, % of GDP: Japan 205, Italy 137, United States 124, France 116, Canada 114, United Kingdom 102, Germany 63. Source: IMF World Economic Outlook, October 2026.")],
       [("Картинка X 1200×675", "0106-x-japan-debt.png", I)]),
    it("IG", "19:00", "Reel r04 — Madeira by bus (Ativa)",
       "Ролик r04 без звука: публиковать из приложения Instagram и добавить музыку. Цифры: 136 линий / 2722 остановки (bus/network.json), тарифы Portaria 128/2026 (bus.html: 2.05 / 2.65 / 6.70, GIRO 1.45 / 2.00). 6.01 утром проверить azenha.ai/ativa/bus — если тарифы изменились, поправить текст. r04 уже выходил 12.12 — повтор по плану.",
       [("Instagram", bus_core + "\n\nEvery line, stop and next departure in Madeira Ativa. Link in bio.\n\n#Madeira #MadeiraIsland #MadeiraTravel #VisitMadeira #PublicTransport #TravelTips"),
        ("Facebook", bus_core + "\n\nEvery line, stop and next departure in Madeira Ativa.\n" + L("ativa", "bus", "facebook", "bus")),
        ("Story link sticker", "No car? 🚌 136 bus lines, cash fares from 2.05 €.\nNext departure 👇\n\nСтикер-ссылка: " + L("ativa", "bus", "instagram", "bus")),
        ("Alt text", "Animated card on dark green, \"Madeira by bus\": 136 bus lines and 2,722 stops. \"Cash only on board.\" One ride in the same municipality 2.05 €, between municipalities 2.65 €, Aerobus 6.70 €, cheaper with a GIRO card. Ends with the Madeira Ativa app card and QR code.")],
       r04_files),
    it("PIN", "20:00", "Pin: Madeira bus fares (Ativa)",
       "Доска Madeira Travel Tips. Все тарифы на пине сверены с ativa/bus.html (Portaria 128/2026): наличные 2.05/2.65/6.70; GIRO карта 0.50, 1.45/2.00/5.55; дневные по острову 6.55/16.70/31.10 (не для Aerobus). QR ?s=pinterest проверен.",
       [("Title", "Madeira bus fares: what a bus ride costs on the island"),
        ("Description", "Madeira by bus: 136 lines and 2,722 stops. Cash only on board: 2.05 € within one municipality, 2.65 € between municipalities, 6.70 € on the Aerobus. With a GIRO card (0.50 € once): 1.45 €, 2.00 € and 5.55 €. Island-wide day tickets: 1, 3 or 7 days for 6.55, 16.70 or 31.10 €, not valid on the Aerobus. Check fares before you travel; every line and next departure in Madeira Ativa."),
        ("Link", L("ativa", "bus", "pinterest", "bus")),
        ("Board", "Madeira Travel Tips"),
        ("Alt text", "Infographic \"What a bus ride costs on Madeira\": 136 bus lines, 2,722 stops. Cash on board: same municipality 2.05 €, between municipalities 2.65 €, Aerobus 6.70 €. With a GIRO card: 1.45 €, 2.00 €, Aerobus 5.55 €. Island-wide day tickets for 1, 3 and 7 days: 6.55, 16.70 and 31.10 €. Madeira Ativa band with QR code.")],
       [("Пин 1000×1500", "0106-pin-bus-fares.png", I)]),
]
days.append({"date": "2027-01-06", "items": d6})

# ---------------- 2027-01-07 ----------------
tw_files = [("Видео 9:16, 10.6 с", "0107-twenty-minute-trail-short.mp4", V), ("Обложка", "0107-twenty-minute-trail-cover.jpg", I)]
tw_core = "An official Madeira trail in 20 minutes?\n\nPR 23 Levada da Azenha, Caniço: 1.3 km, no entry fee, buses 110, 113 and 155."
boa_x = ("Trail Boa Ventura, Sunday 17 January, São Vicente on Madeira's north coast: 11 km or 27.5 km.\n\n"
         "The first race of the Trail Madeira 2027 calendar. Next: Porto Moniz, 14 Feb. Check registration before you plan.\n"
         + L("ativa", "events", "x", "races"))
orient = "New to orienteering on Madeira?\n\nMap symbols, control descriptions, which class to enter, how a race works and how to join a local club. One page, in English, Portuguese, German and Russian, in Madeira Ativa."
night = "\n\nFirst chance to try: the Night Sprint of the Madeira Orienteering Festival, Saturday 9 January, 18:15, in the Botanical Garden."
r08_files = [("Видео 9:16, 12 с", "0107-r08-orienteering-reel.mp4", V), ("Обложка", "0107-r08-orienteering-cover.png", I)]
d7 = [
    it("ADM", "утро", "Прислать цифры Insights в сессию Instagram + Facebook для плана на январь",
       "Instagram/Facebook Insights за 19.12–6.01: охват, сохранения, переходы по ссылке и в профиле по каждому посту/Reel. Прислать в сессию Instagram + Facebook для плана на вторую половину января.",
       [], []),
    it("TT", "12:00", "Micro: an official trail in 20 minutes (PR 23)",
       "Ролик с музыкой, реальная съёмка PR 23. В ролике 1.3 км — по официальной табличке; в Ativa/OSM (levadas.json и страница тропы) 0.9 км — расхождение известно. Автобусы 110/113/155 и «без платы» сверены с levadas.json. Статус PR 23 на 16.12 open — утром проверить. Pinterest и X не делаем. IG/FB Reels днём (вечером Reel r08).",
       [("TikTok", tw_core + " Link in bio.\n\n#Madeira #Levadas #MadeiraHiking #EasyHike #MadeiraIsland"),
        ("YouTube Shorts — title", "An official Madeira trail in 20 minutes? PR 23 #Madeira #Hiking"),
        ("YouTube Shorts — description", tw_core + "\n\nPR 23 in Madeira Ativa, with today's status:\n" + L("ativa", "trail/pr-23-levada-da-azenha", "youtube", "pr23") + "\n\n#Madeira #Levadas #Shorts"),
        ("Instagram Reels", tw_core + " Link in bio.\n\n#Madeira #Levadas #MadeiraHiking #EasyHike #MadeiraIsland"),
        ("Facebook Reels", tw_core + "\n" + L("ativa", "trail/pr-23-levada-da-azenha", "facebook", "pr23"))],
       tw_files),
    it("X", "14:00", "Trail Boa Ventura, 17 Jan: 11 and 27.5 km (Ativa)",
       "Дата и дистанции — events.json (Trail Boa Ventura 11/27.5 km, 17.01.2027, календарь TM 2027 Associação de Atletismo da Madeira). Окно регистрации не проверено — перед публикацией открыть регистрацию; если закрыта, убрать «Check registration». 17.01.2027 — воскресенье. QR ?s=x проверен.",
       [("X", boa_x),
        ("Alt text", "Madeira Ativa card: \"Trail Boa Ventura\", Sunday 17 January, São Vicente, north coast. Two distances: 11 km short race and 27.5 km long race. Next: Porto Moniz, 14 Feb. Dates and distances can change: check registration before you plan. Source: Trail Madeira 2027 calendar, Associação de Atletismo da Madeira.")],
       [("Картинка X 1200×675", "0107-x-trail-boa-ventura.png", I)]),
    it("IG", "19:00", "Reel r08 — orienteering (Ativa)",
       "Ролик r08 без звука: публиковать из приложения Instagram с музыкой. Языки страницы (en/pt/de/ru) сверены с ativa/orienteering.html. Абзац про Night Sprint 9.01 (Botanical Garden, 18:15, €5) есть только в events.json — утром подтвердить у организатора (CNSV); если не подтверждается — удалить абзац «First chance to try…».",
       [("Instagram", orient + night + " Link in bio.\n\n#Orienteering #Orientacao #Madeira #MadeiraIsland #TrailRunning #Outdoors"),
        ("Facebook", orient + night + "\n" + L("ativa", "orienteering", "facebook", "orienteering")),
        ("Story link sticker", "New to orienteering? 🧭\nThe basics in one page 👇\n\nСтикер-ссылка: " + L("ativa", "orienteering", "instagram", "orienteering")),
        ("Alt text", "Animated card on dark green, \"Orienteering on Madeira. New to orienteering? Start here:\" a checklist: map symbols, control descriptions, which class to enter, how a race works, how to join a local club. Ends with the Madeira Ativa app card and QR code.")],
       r08_files),
    it("PIN", "20:00", "Pin: Madeira trail races 2027 (Ativa)",
       "Доска Madeira Trail Running. Даты/дистанции — из картинки (календарь Trail Madeira 2027 и сайты забегов через события Ativa, 15.12). Даты могут меняться. QR ?s=pinterest проверен.",
       [("Title", "Madeira trail races 2027: dates and distances, January to September"),
        ("Description", "Madeira's trail running calendar for 2027: Trail Boa Ventura 17 Jan (11 and 27.5 km), Trail do Porto Moniz 14 Feb, Porto Santo Nature Trail 6 Mar, Trail do Ludens 21 Mar, MIUT 24 Apr (up to 110 km), Trail da Calheta 16 May, Cristo Rei Trail 26 Jun, Porto da Cruz Natura 18 Jul, Camacha Trail 1 Aug and Câmara de Lobos 18 Sep. Dates can change: check before you register. Full calendar in Madeira Ativa."),
        ("Link", L("ativa", "events", "pinterest", "races")),
        ("Board", "Madeira Trail Running"),
        ("Alt text", "List \"Madeira trail running: Trail races 2027, dates and distances, January to September\": 17 Jan Trail Boa Ventura, São Vicente, 11 and 27.5 km; 14 Feb Trail do Porto Moniz, 13, 26 and 46.5 km; 6 Mar Porto Santo Nature Trail, 14, 30 and 46 km; 21 Mar Trail do Ludens, Machico, 15 and 30 km; 24 Apr MIUT, Porto Moniz to Machico, up to 110 km; 16 May Trail da Calheta, 17 and 35 km; 5 Jun Dog Trail de Machico, distances TBA; 26 Jun Cristo Rei Trail, Caniço, 16 and 28 km; 18 Jul Trail Porto da Cruz Natura, 15, 30 and 50 km; 1 Aug Camacha Trail, 9, 15 and 26 km; 18 Sep Trail de Câmara de Lobos, 15, 27 and 46 km. Madeira Ativa band with QR code.")],
       [("Пин 1000×1500", "0107-pin-trail-races-2027.png", I)]),
]
days.append({"date": "2027-01-07", "items": d7})

issues = [
    "5.01 Vamos Cantar os Reis: время расходится (DRC/events.json 19:00, eventsmadeira 18:00) — сверить утром 4.01 до поста IG и Week 1; картинка 0104-x5-still показывает 19:00.",
    "Night Sprint 9.01 (Botanical Garden 18:15) есть только в events.json — если не подтверждается, убрать строку в Week 1 и абзац в Reel r08 7.01.",
    "Тропы: Week 1 и Discord 4.01 содержат [CHECK] — заполнить живым статусом (на 16.12: 27 open · 1 partial · 16 closed из 44). Перед постами проверить PR 1.1, PR 6, PR 8 (3.01) и PR 23 (4, 6, 7.01).",
    "Hofstede (X 4.01): лицензия только для исследований, коммерческое использование требует разрешения — решение за владельцем.",
    "Reels r02, r10, r04 уже выходили (28.11, 8.12, 12.12 по Social Kit) — по плану повторяются; r02, r04, r08, r10 без звука — добавить музыку в приложении.",
    "PR 23: в роликах 1.3 км (официальная табличка), на странице Ativa 0.9 км (OSM) — известное расхождение.",
    "Нет длинного YouTube-ролика на 4–10.01 — заказать в сессии Video Generation.",
    "Слова Dia de Reis (Threads 6.01) — стандартный pt-PT от агента, желательна проверка носителем.",
    "Запрос пользователя в этом запуске звучал как «Подключить статистику» — с задачей подготовки текстов он прямо не связан; если имелось в виду другое (например, подключение статистики/Insights), уточнить.",
]

out = {"days": days, "issues": issues}
json.dump(out, open(SMM_ROOT+'/work/b0103/out.json', 'w'), ensure_ascii=False, indent=1)

# checks
import os
base = SMM_ROOT+'/program/'
for d in days:
    for x in d['items']:
        for f in x['files']:
            assert os.path.exists(base + f['path']), f['path']
        for t in x['texts']:
            s = t['text']; lab = t['label']
            if 'Funchal' in s: print('FUNCHAL', x['title'], lab)
            if x['ch'] == 'X' and lab == 'X': print('X', xlen(s))
            if lab == 'Threads': print('TH', len(s))
            if x['ch'] == 'TG': print('TG', len(s))
            if 'title' in lab.lower() and len(s) > 100: print('LONG TITLE', lab, len(s))
            if x['ch'] == 'PIN' and lab == 'Description' or 'Pinterest' in lab and 'description' in lab:
                print('PIN desc', len(s), x['title'][:30])
            if x['ch'] == 'PIN' and lab == 'Title': print('PIN title', len(s))
            if lab in ('Instagram', 'TikTok', 'Instagram Reels'):
                n = len(re.findall(r'#\w', s)); print('tags', n, lab, x['title'][:25])
            elif lab not in ('Alt text',):
                n = len(re.findall(r'#\w', s))
                if n > 3: print('TOO MANY TAGS', n, lab, x['title'][:25])
            for kw in ['ETF', 'crypto', 'FX', '2,600']:
                if kw in s: print('BAD', kw, lab)
print('ok')
