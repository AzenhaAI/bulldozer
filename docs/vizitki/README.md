# Визитки приложений Azenha.AI

Всё, что уже сделано по визиткам, концовкам и полосам с QR, в одном месте. Здесь их собирают и дорабатывают.

## Что есть

| Папка | Файлы | Размер | Где используется |
|---|---|---|---|
| `cards/` | `<app>-banner-3000x1000.png` | 3000×1000 | большая визитка: логотип Azenha.AI, иконка, название, описание, адрес, значки сторов, QR |
| `cards/` | `<app>-strip-1600x170.png` | 1600×170 | узкая визитка в одну строку, под графиками и картинками |
| `endcards/` | `<app>-endcard-9x16.png` | 1080×1920 | последние 2–3 с Shorts, Reels, TikTok |
| `endcards/` | `<app>-endcard-16x9.png` | 1920×1080 | последние 5–10 с длинных роликов YouTube |
| `endcards/` | `<app>-footer-1080x300.png` | 1080×300 | полоса внизу постов, каруселей, пинов (без описания) |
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
- Редирект (проверено 20.12.2026): iPhone → App Store, Android → Google Play, компьютер → страница приложения на сайте. `s=` попадает в utm и campaign token App Store.

## Как пересобрать
```
cd docs/vizitki/src
node make_cards.cjs        # нужен playwright и шрифт Inter; пишет в ../cards/
```
- `make_cards.cjs`: названия и описания в объекте `APPS`, разметка баннера и полосы.
- `orig.cjs`: исходный скрипт Bluesky-кита, из него берутся цвета, колесо Azenha и значки сторов.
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
- Большая визитка без пустого левого края (сейчас 900 px оставлены под аватар Bluesky).
- Вертикальная визитка 1080×1920 с описанием для Stories.
- Квадрат 1080×1080 для Instagram и Telegram.
- Полоса 1080×300 с описанием, как у узкой визитки.
- Печатная визитка 85×55 мм (300 dpi, вылеты 3 мм).
