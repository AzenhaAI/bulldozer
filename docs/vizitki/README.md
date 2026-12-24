# Визитки приложений Azenha.AI

Всё, что уже сделано по визиткам, концовкам и полосам с QR, в одном месте. Здесь их собирают и дорабатывают.

## Что есть

| Папка | Файлы | Размер | Где используется |
|---|---|---|---|
| `cards/` | `<app>-banner-3000x1000.png` | 3000×1000 | большая визитка: логотип Azenha.AI, иконка, название, описание, адрес, значки сторов, QR |
| `cards/` | `<app>-strip-1600x170.png` | 1600×170 | узкая визитка в одну строку, под графиками и картинками |
| `cards/` | `<app>-wide-3000x1000.png` | 3000×1000 | большая визитка без пустого левого края |
| `cards/` | `<app>-story-1080x1920.png` | 1080×1920 | вертикальная визитка с описанием для Stories (сверху 250 px и снизу 300 px свободны) |
| `cards/` | `<app>-square-1080x1080.png` | 1080×1080 | квадрат для Instagram и Telegram |
| `cards/` | `<app>-social-2160x2160.png` | 2160×2160 | раздатка с веером одной картинкой для постов в соцсетях, без линий реза (`node make_more.cjs social`: только картинки, без печатных листов) |
| `cards/` | `ativa-poster-2800x2000.png` | 2800×2000 | готовая картинка «44 trails» (`src/posters/ativa-trails.webp`, 1400×1000) с QR `?s=card_poster` и значками сторов поверх (`node make_poster.cjs`) |
| `endcards/` | `<app>-endcard-9x16.png` | 1080×1920 | последние 2–3 с Shorts, Reels, TikTok |
| `endcards/` | `<app>-endcard-16x9.png` | 1920×1080 | последние 5–10 с длинных роликов YouTube |
| `endcards/` | `<app>-footer-1080x300.png` | 1080×300 | полоса внизу постов, каруселей, пинов (без описания) |
| `endcards/` | `<app>-footer-desc-1080x300.png` | 1080×300 | та же полоса с описанием |
| `print/` | `<app>-a4-6-flyers.pdf`, `ativa-papagaio-…`, `bulldozer-alfacat-a4-6-flyers.pdf` (+ `.png`) | A4 | **раздатка v2**, 93×87 мм в ячейке 105×99, шесть на листе (2×3): три телефона с экранами, сильная строка, три пункта, QR 23,6 мм, плашка FREE · NO ADS. QR `?s=card_print` |
| `print/` | `ativa-papagaio-a4-6-flyers-pt.pdf` / `.png` | A4 | то же на португальском (pt-PT), Madeira Ativa и PapaGaio, показывать соседям; QR `?s=card_pt`; экраны PapaGaio сняты с португальским интерфейсом (`shots/papagaio-pt-*`); формулировки по страницам azenha.ai/ativa/pt/ и azenha.ai/papagaio/pt/, значки сторов английские |
| `print/` | `ativa-papagaio-a4-6-flyers-ru.pdf` / `.png` | A4 | то же на русском; QR `?s=card_ru`; экраны обоих приложений сняты с русским интерфейсом (`shots/*-ru-*`) |
| `cards/` | `<app>-flyer-<en\|pt\|ru>-2232x2088.png` | 2232×2088 | одна раздатка картинкой: четыре приложения на трёх языках; QR `card_print` / `card_pt` / `card_ru` |
| `cards/` | `ativa-papagaio-flyers-<en\|pt\|ru>-3168x1488.png`, `bulldozer-alfacat-flyers-…` | 3168×1488 | две раздатки бок о бок картинкой, на трёх языках |
| `print/` | `azenha-a4-6-flyers.pdf` (+ `.png`) | A4 | пятая карточка — студия: четыре иконки, QR на каталог `azenha.ai/qr/azenha` |
| `print/` | `…-a4-6-phone-pairs-fold.pdf` (+ `.png`) | A4 | телефончики под сгиб: метки сгиба между телефонами, Azenha.AI под правым; в сложенном виде 52,5×99 мм |
| `print/` | `<app>-a4-6-cards.pdf` (+ `.png`) | A4 | шесть визиток с описанием на листе (2×3, ячейка 105×99 мм, визитка 93×87 мм) |
| `print/` | `<app>-a4-6-fan-cards.pdf` (+ `.png`) | A4 | шесть раздаток на листе (2×3): веер из трёх экранов в светлой теме, название, четыре строки с карточки шаринга, QR 24 мм; по образцу A6-флаера (`tool/flyer.py`) |
| `print/` | `ativa-papagaio-a4-6-fan-cards.pdf`, `bulldozer-alfacat-a4-6-fan-cards.pdf` (+ `.png`) | A4 | те же раздатки, два приложения на листе: первое в левой колонке, второе в правой, по три штуки |
| `print/` | `ativa-papagaio-…` и `bulldozer-alfacat-a4-6-phone-pairs.pdf` (+ `.png`) | A4 | шесть пар «телефончиков» на листе (2×3), как `a4-6x-phone-pairs` из madeira-ativa-app `tool/flyer_phones.py` |
| `bluesky-original/` | баннер, полоса, вводный пост | — | первая версия, только BullDozer Stats (ветка `smm/bluesky-launch`) |

`<app>` = `ativa`, `papagaio`, `bulldozer`, `alfacat`.

## Описания на визитках
- Madeira Ativa: Trails, events and the island today
- PapaGaio: European Portuguese as Portugal speaks it
- BullDozer Stats: The world in numbers, sourced
- AlfaCat: Stocks and portfolio analysis (только акции и портфель, без ETF, крипто и валют)

## QR
- Визитки: `https://azenha.ai/qr/<app>?s=card_banner` и `?s=card_strip`.
- Концовки и полосы 1080×300: `https://azenha.ai/qr/<app>` без метки.
- Новые форматы: `?s=card_wide`, `card_story`, `card_square`, `card_footer`, `card_social`; печать: визитки `?s=print`, телефончики `?s=flyer`, раздатки с веером `?s=flyer_fan`.
- Редирект (проверено 20.12.2026): iPhone → App Store, Android → Google Play, компьютер → страница приложения на сайте. `s=` попадает в utm и campaign token App Store.

## Как пересобрать
```
cd docs/vizitki/src
node make_cards.cjs        # нужен playwright и шрифт Inter; пишет в ../cards/
```
- `make_cards.cjs`: названия и описания в объекте `APPS`, разметка баннера и полосы.
- `make_qr.py` и `make_more.cjs`: QR и разметка форматов wide, story, square, footer-desc и печатных листов (`python3 make_qr.py && node make_more.cjs`). Значки сторов здесь берутся из `badges/` (официальные PNG).
- Плитки на телефончиках: разделы и их строчки с живых карточек шаринга (og-картинка страницы `azenha.ai/<app>`, прочитаны 20.12.2026): у Madeira Ativa пять разделов, у остальных шесть. У AlfaCat из строчек убраны ETF, крипто и валюты. Числа на карточках меняются (44 тропы, 110,000+ слов, 290+ показателей): перед новой печатью сверить.
- Печатные листы A4: лист целиком делится на шесть равных ячеек 105×99 мм (2×3), макет стоит по центру своей ячейки, не ближе 6 мм к краю бумаги (вне непечатаемой зоны). Три реза, поля не срезаются: один вертикальный посередине и два горизонтальных. Все шесть кусков одинаковые, если печатать в масштабе 100% (Actual size), без Fit to page.
- Метки реза: штрихи у края бумаги и маленькие кресты в точках пересечения резов, всё в белых промежутках между макетами. Если принтер сдвигает изображение, резать по линейке: 105 мм от бокового края, 99 и 198 мм от верхнего.
- После разбора печатных образцов (23.12.2026): на телефончиках четыре пункта вместо шести, названия 8 pt и строки 6,2 pt в макете (на бумаге ×0,94), QR 19,5 мм в макете (18,3 мм на бумаге), строка FREE · NO ADS / Scan to download.
- Каналы раздачи v2: `CH=hotel node make_more.cjs new` (также `cafe`, `event`) собирает те же листы с QR `?s=card_hotel` и суффиксом `-hotel` в имени; без `CH` метка `card_print`. `node make_more.cjs new` собирает только v2 и телефончики.
- `azenha.ai/qr/azenha` ведёт на `azenha.ai/apps/` и метку `s=` в адрес не переносит (проверено 23.12.2026): переходы с карточки студии по каналам пока не различить.
- `make_fans.py`: веера телефонов `fans/<app>.png` и ряд из трёх телефонов `fans/<app>-row.png` (для v2) из скриншотов в `shots/`, все в светлой теме. Madeira Ativa: скриншоты из карточки в App Store (iTunes lookup API). PapaGaio, BullDozer Stats, AlfaCat: в сторе экраны тёмные, поэтому сняты светлые экраны веб-версии на azenha.ai (393×802, ×3), строка состояния дорисована. Экраны подобраны так, чтобы продавать без чтения: карта мира, рейтинг и пузырьки у BullDozer Stats, графики акций у AlfaCat, разговорник и карточки у PapaGaio.
- `orig.cjs`: исходный скрипт Bluesky-кита, из него берутся цвета и колесо Azenha. Значки сторов в `make_cards.cjs` — официальные PNG из `badges/`; нарисованные кодом остались только в `bluesky-original/`.
- `qr/*.svg`: QR-коды (python `qrcode`, SvgPathImage, border=0, уровень M).
- `icons/`: иконки 512×512 из AzenhaAI/azenha `<app>/icon-512.png`.
- `badges/`: официальные значки App Store и Google Play для `kit.py`.
- `kit.py`: `apply_band()` ставит полосу с QR под картинку, `add_endcard_video()` добавляет концовку к ролику.

## Правила
- Значки сторов официальные: не перерисовывать, не перекрашивать, не растягивать, одной высоты.
- Студия упоминается один раз: Azenha.AI.
- Всегда «BullDozer Stats».
- Lunário Duo добавить после одобрения в Google Play.

## Идеи доработки
- Печатная визитка 85×55 мм для типографии (300 dpi, вылеты 3 мм).
- Листы на 10 и 12 телефончиков, как `a4-10x-phones` и `a4-12x-phones`.

- Португальские и русские тексты раздаток лежат в `PT` и `RU` в `src/make_more.cjs`. У BullDozer Stats и AlfaCat португальских и русских страниц нет: тексты переведены с английской карточки, экраны в веере английские. Тексты вычитаны агентами-корректорами (pt-PT и русский), живой носитель их не смотрел.
