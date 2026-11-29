# Bluesky · Azenha.AI — план на 2 недели (1–14 декабря 2026)

Публикует владелец аккаунта вручную. Тексты постов и alt-тексты лежат в `posts.json`, графики — `p1…p6-*.png` (1600×1000, <100 КБ).
Графики пересобираются из `src/data` командой `python3 docs/bluesky/make_charts.py` из корня репозитория.

## 1. Честная оценка

- Аудитория в разы меньше, чем в X: Our World in Data — ~49 тыс. подписчиков в Bluesky, Data Visualization Society — ~10 тыс., FlowingData — ~7 тыс. (по публичному API, 29.11.2026).
- Зато она плотная по теме: dataviz, журналисты данных, исследователи. Хронологическая лента и кастомные фиды дают новому аккаунту шанс на охват без алгоритмического «прогрева».
- Ссылки здесь не режутся алгоритмом (в отличие от X) — UTM-трафик измерим.
- Ativa, PapaGaio, AlfaCat здесь вторичны: аудитория пришла за данными и методологией, а не за приложениями.
- Реалистичная цель за 2 недели: 150–300 подписчиков, если каждый день отвечать в тредах. Без ответов — десятки.

## 2. Регистрация с handle `azenha.ai`

Оба handle на 29.11 свободны (`azenha.ai`, `azenhaai.bsky.social`).

1. Зарегистрировать аккаунт на bsky.app с временным handle `azenhaai.bsky.social`, на рабочую почту студии.
2. Settings → Account → Handle → «I have my own domain» → ввести `azenha.ai`. Bluesky покажет ваш DID (`did:plc:…`).
3. **Способ A — DNS (рекомендую):** Cloudflare → DNS → Add record: Type `TXT`, Name `_atproto`, Content `did=did:plc:…`, Proxy не нужен. Не зависит от деплоя сайта.
4. **Способ B — файл:** в репозитории корневого сайта azenha.ai (не BullDozer: он отдаётся из `/bulldozer`) создать `public/.well-known/atproto-did` — одна строка с DID, без `did=` и без перевода строки в конце. Cloudflare Pages отдаёт её как есть; проверить `curl https://azenha.ai/.well-known/atproto-did` (сейчас 404). Не должно быть редиректа.
5. Нажать «Verify» → «Update».
6. Имя: `Azenha.AI`. Аватар: колесо с https://azenha.ai/favicon.svg, экспортированное в PNG 1000×1000. Это не `public/favicon.svg` из репозитория BullDozer: там буква «B».
7. Bio (≤256 символов):
   `Analytics studio in Funchal, Madeira. BullDozer: 300+ public datasets, every number linked to its source. One chart, one number, one source. azenha.ai/bulldozer`
8. Закрепить пост p1 после публикации.

## 3. Расписание

| # | Дата (15:00 по Лиссабону = 10:00 ET) | Тема | utm_campaign |
|---|---|---|---|
| p1 | вт 1 дек | Культурная карта Инглхарта–Вельцеля | cultural-map |
| p2 | чт 3 дек | Hofstede: дистанция власти × индивидуализм | cultural-dimensions |
| p3 | пн 7 дек | Hofstede: избегание неопределённости, Португалия 2-я | hofstede-uncertainty |
| p4 | ср 9 дек | Hofstede: «маскулинность», Швеция 5 / Словакия 110 | hofstede-masculinity |
| p5 | пт 11 дек | Финляндия — 1-я во всех выпусках WHR 2019–2026 | happiness-finland |
| p6 | пн 14 дек | Португалия: балл стоит, место −14 | happiness-portugal |

Каждый пост: одна картинка + **alt-текст обязательно** (в этом сообществе пост без alt воспринимают плохо) + ссылка в тексте. Пост с картинкой не показывает карточку ссылки, но сама ссылка кликабельна.

## 4. Куда подписаться и где отвечать

Фиды (закрепить у себя, туда попадают посты с #dataviz):
- Data Viz 📊 — https://bsky.app/profile/jacqueschrag.com/feed/aaandndedmea6
- 📊 Data & Viz — https://bsky.app/profile/aendra.com/feed/data
- #30DayChartChallenge — https://bsky.app/profile/ansgarw.bsky.social/feed/aaaiqrocszqie (актуален в апреле)

Стартовые наборы:
- Data visualization community (Francis Gagnon) — https://bsky.app/starter-pack/chezvoila.com/3l347rina522u
- Data Journalism (Martin Stabe, FT) — https://bsky.app/starter-pack/martinstabe.ft.com/3l373eyo7zq2u
- Data Viz Journalism/Journalists — https://bsky.app/starter-pack/vincedixon.bsky.social/3lakjcvolqo2k
- Journalism World: Data + Investigative — https://bsky.app/starter-pack/cephillips.bsky.social/3lb72fyjfyz2o
- Vis Academics — https://bsky.app/starter-pack/alex-lex.bsky.social/3lapag5lsxr2l
- Open Data (GO Open Data) — https://bsky.app/starter-pack/go-opendata.ca/3laof5cm67q2m
- FAIR and Open Data — https://bsky.app/starter-pack/opensciencenl.bsky.social/3lbtv7ctvdl2y
- Charts, open data and statistics — https://bsky.app/starter-pack/onetakechart.bsky.social/3mywua3iydz2n
- RStats — https://bsky.app/starter-pack/jeremy-data.bsky.social/3l6x3agttsg2r

Аккаунты, в чьих тредах уместно отвечать по существу (с данными, не со ссылкой на себя):
`ourworldindata.org`, `hannahritchie.bsky.social`, `datavizsociety.bsky.social`, `flowingdata.com`, `chezvoila.com`, `datawrapper.de`, `cedricscherer.com`, `eagereyes.org`, `observablehq.com`.

Правило ответов: 3–5 содержательных ответов в день; ссылку на BullDozer давать только когда там есть именно та цифра, о которой спрашивают.

Когда будет свой стартовый набор («Open data on culture & values»), Azenha.AI можно положить туда вместе с WVS, OWID, Pew и т. п.

## 5. Оговорки

- **Лицензия Hofstede:** в метаданных датасета: «free for research; commercial use needs permission». Посты студии p2–p4 — пограничный случай. Сайт уже публикует эти данные, но перед серией стоит написать на geerthofstede.com или заменить p3–p4 на темы из WVS/ISSP.
- **Ошибка в данных:** в `hofstede-*.json` у Australia и New Zealand `group: "Asia"`. На графиках не видно, но на сайте влияет на цвет/группировку.
- **«N лет подряд»:** официально WHR пишет, что Финляндия 1-я девять лет подряд. В наших данных 8 выпусков (2019–2026), поэтому в посте — «every report from 2019 to 2026».
- Ранги WHR считаются по разному числу стран (137–156), это указано на графике p6.
