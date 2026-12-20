# Генерация контента SMM Azenha.AI

Скрипты, которыми собирались ролики, картинки, пины и тексты для соцсетей с 16.12.2026. Здесь их собирают в одно целое и дорабатывают.

## Что есть
| Папка | Что внутри |
|---|---|
| `src/kit/kit.py` | общие функции: `apply_band(src, out, app, platform)` — полоса с иконкой, адресом, значками сторов и QR под картинку; `add_endcard_video(src, out, app, orient, secs, cut_at, keep_audio)` — концовка с QR к ролику; `qr_check(path)`; `probe` |
| `src/kit/badges, icons, endcards` | официальные значки App Store и Google Play, иконки приложений 512×512, концовки 9:16 и 16:9 и полосы 1080×300 |
| `src/ant`, `src/nvda` | ролики «Guess the stock» (AlfaCat) и карточки для X, LinkedIn, Threads |
| `src/debt`, `src/g20b`, `src/now/g20.py` | квиз о госдолге G20, пузырьковая диаграмма и ролик «самые быстрорастущие», график ВВП и ВВП на человека (BullDozer Stats) |
| `src/q12` | квиз «Portugal or Brazil?» (PapaGaio) |
| `src/now` | праздничные карточки (Missas do Parto, WTA Madeira) |
| `src/wkd` | карточка «Weekend pick» для Telegram |
| `src/pgday` | длинное видео PapaGaio с концовкой, субтитрами и дорожками PT/DE/RU |
| `src/work/b1219…b1229, b0103` | сборка пакетов дней по программе: тексты (`texts.py`), картинки, пины, ролики, обложки |
| `src/work/long` | длинные ролики YouTube: левады, водяные мельницы, спорт, PR 23, культурная карта; субтитры, звук, полосы |
| `src/igwatch/watch.py` | ежедневная статистика Instagram через Graph API (только чтение) |
| `src/kit/music.py` | собственная фоновая музыка, синтезированная кодом (укулеле, глокеншпиль, лёгкий ритм; стили `happy` и `calm`), без чужих прав: `add_music(video, out, style)`, громкость −16 LUFS |
| `src/kit/partner.py` | партнёрская концовка: в центре соцсети партнёра (приют, клуб, событие), внизу маленькая строка «Part of the <App> series · by Azenha.AI» с иконкой и QR `?s=<площадка>`. По решению владельца (20.12.2026) в партнёрских роликах заменяет полную концовку; проверка: `check.py --partner` |
| `src/quiz` | шаблон квиз-ролика: `quiz.py` + данные `quizzes/*.json` |
| `src/viz` | генератор визиток (подробнее в ветке `smm/vizitki`) |
| `spec.md` | спецификация плана 19.12–7.01: все пункты, каналы, тексты и файлы |

## Как запускать
- Python 3.11, pillow, qrcode, opencv-python-headless, numpy; ffmpeg; Node с Playwright для HTML-рендеров; шрифт Inter.
- Рабочая папка задаётся переменной окружения `SMM_ROOT`; без неё скрипты останавливаются с подсказкой:
  ```bash
  export SMM_ROOT=/path/to/smm-work
  python3 docs/content-generation/src/debt/b.py
  ```
  - Код берётся из репозитория относительно самого скрипта: `kit/`, `srt.py`, `audiofix.py`, данные `src/data/...`.
  - Медиа, промежуточные файлы и результаты лежат в `$SMM_ROOT`, структура как в старой сессии: `program/m/d/` (готовые файлы дня), `vod/` (длинные ролики), `work/<пакет>/` (кадры, tmp, dl, result.json), `src/pinkit/`, `pgday/`, `<проект>/` (например, `debt/fr/` для кадров квиза). Папки для кадров скрипт сам не создаёт.
  - Ресурсы кита (`icons/`, `endcards/`, `badges/`) ищутся сначала в `src/kit/`, потом в `$SMM_ROOT/kit/`. В Python: `kit.root('program/m/d')` — путь внутри `SMM_ROOT`, `kit.KIT` — папка кита.
  - Значки `src/kit/badges/`: `apple.png` — «Download on the App Store», чёрный, US-UK, из официального SVG Apple (developer.apple.com/assets/elements/badges), растеризован в 718×240; `google.png` — «Get it on Google Play», en, официальный PNG Google (play.google.com/intl/en_us/badges). Значки не перерисовывать и не перекрашивать.
- Медиафайлы (ролики, исходные фото, готовые картинки) в ветку не входят: они в артефакте программы и видеотеки.
- Токен Instagram в коде не хранится: прокси подставляет его для graph.facebook.com, в запросе стоит `Authorization: Bearer dummy`.

## Правила контента
- Каждая картинка приложения заканчивается полосой: иконка, название, azenha.ai/<app>, значки App Store и Google Play, QR на `azenha.ai/qr/<app>?s=<площадка>`. Ролик заканчивается официальной концовкой с QR (3 с для коротких, 5–10 с для длинных).
- Студия упоминается один раз: «by Azenha.AI». Всегда «BullDozer Stats». AlfaCat — только stocks and portfolio analysis.
- Фуншал не выделяем; закрытые тропы не продвигаем; цифры только из источников (2+).
- Португалия — только в выгодном свете.
- Alt text к каждой картинке. Праздничные картинки — в праздничном дизайне.
- Публикует владелец сам.

## Режим публикаций (с 21.12)
Одна тема в день для всех сетей; вторая только для LinkedIn и X, если она бизнесовая. В каждую сеть 1 публикация в день, максимум 2. Пакет на завтра приходит вечером, владелец ставит отложенные публикации: LinkedIn 08:30, X 09:00, Threads 12:00, Shorts 17:00, TikTok и Reels 19:00, Story 19:30, Pinterest 21:00.

## Идеи доработки
- ~~Вынести пути в `SMM_ROOT`~~ — сделано 20.12.2026.
- Один шаблон квиз-ролика (вопрос, варианты, таймер, ответ, концовка) с данными из JSON вместо отдельного `b.py` на каждый ролик. **Начато:** `src/quiz/quiz.py` + `src/quiz/quizzes/*.json` (поля описаны в начале `quiz.py`; поле `source` обязательно, эмодзи в тексте запрещены — в Inter их нет). Запуск: `SMM_ROOT=... python3 src/quiz/quiz.py src/quiz/quizzes/<имя>.json`.
- Общий модуль текстов для площадок (TikTok, Shorts, Reels, X, Threads, LinkedIn, Pinterest) и alt text. **Сделано:** `src/kit/texts.py` + спецификации постов `src/posts/*.json` (поля описаны в начале модуля): `python3 src/kit/texts.py src/posts/<имя>.json --out texts.md`. Даёт тексты по площадкам с UTM-ссылками (`utm()`), «link in bio» там, где ссылки не кликаются, «<App>, by Azenha.AI» один раз на пост, alt text; проверяет лимиты (X считает ссылку за 23 знака), ссылки и наличие alt text, затем прогоняет результат через `check.py`. Посты без бренда (как Reel CROA) модуль пока не делает.
- Проверка перед выдачей: QR декодируется, концовка на месте, размер ≤ лимита площадки, правила контента соблюдены. **Сделано:** `src/kit/check.py` — `python3 src/kit/check.py FILES... --app <app> --platform <площадка>` (картинки: QR полосы с `?s=`, размер, alt text из `FILE.alt.txt` или раздела «Alt text»; ролики: официальная концовка, размер ≤ 14 МБ, звук; тексты: Funchal, «BullDozer Stats», «by Azenha.AI» один раз на пост, AlfaCat без ETF/crypto/FX, токены). `--unbranded` — пост без полосы по решению владельца; `--code DIR` — токены и абсолютные пути в коде. Закрытые тропы и цифры без источника проверка не ловит — это по-прежнему вручную.
- Подключение персонажа и анимации из сессии SMM Video.
