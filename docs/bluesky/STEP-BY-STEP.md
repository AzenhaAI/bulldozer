# Bluesky: пошаговая инструкция

Всё, что нужно загрузить или вставить, лежит в папке `docs/bluesky/` ветки `smm/bluesky-launch`:

| Файл | Для чего |
|---|---|
| `profile/avatar-1000.png` | аватар |
| `profile/banner-3000x1000.png` | обложка профиля |
| `p0-intro.png` | картинка для первого поста |
| `POSTS.md` | тексты постов и alt-тексты, готовые к копированию |
| `p1…p6-*.png` | картинки к постам; внизу у каждой плашка: Azenha.AI, BullDozer Stats, бейджи сторов, QR `azenha.ai/qr/bulldozer?s=bluesky_post` |

Названия кнопок Bluesky иногда меняет. Если кнопка называется чуть иначе, ищите по смыслу.

---

## Шаг 1. Создать аккаунт (10 минут)

1. Откройте https://bsky.app и нажмите **Create account** (на телефоне в приложении Bluesky то же самое).
2. **Hosting provider** оставьте **Bluesky Social**.
3. **Email**: рабочая почта студии, не личная (на неё придёт код и уведомления). **Password**: сохраните в менеджер паролей. Дата рождения — ваша.
4. **Handle**: введите `azenhaai`. Получится `azenhaai.bsky.social`. Это временный адрес, на шаге 3 он сменится на `azenha.ai`.
5. Пройдите капчу и подтвердите почту кодом из письма.
6. Bluesky предложит выбрать интересы. Отметьте Science, Tech, News, Journalism (если есть Data/Statistics, их тоже). Это влияет только на ленту Discover.

## Шаг 2. Оформить профиль (5 минут)

Откройте **Profile → Edit Profile**:

1. **Avatar**: загрузите `profile/avatar-1000.png`. Bluesky обрежет его в круг, колесо в него помещается.
2. **Banner**: загрузите `profile/banner-3000x1000.png`. На обложке: Azenha.AI, иконка BullDozer Stats, ссылка azenha.ai/bulldozer, бейджи App Store и Google Play и QR-код `azenha.ai/qr/bulldozer?s=bluesky_banner` (iPhone → App Store, Android → Google Play, компьютер → сайт). Слева пусто специально: туда ложится аватар.
3. **Display name**: `Azenha.AI`
4. **Description** (скопируйте целиком):

```text
Analytics studio in Madeira. BullDozer: 300+ public datasets, every number linked to its source. One chart, one number, one source. azenha.ai/bulldozer
```

5. **Save**.

## Шаг 3. Handle `azenha.ai` через DNS (10 минут, рекомендую)

1. В Bluesky: **Settings → Account → Handle** (или Change handle) → **I have my own domain**.
2. Введите `azenha.ai`. Откройте вкладку **DNS Panel**. Bluesky покажет три поля:
   - Host: `_atproto`
   - Type: `TXT`
   - Value: `did=did:plc:xxxxxxxxxxxxxxxxxxxx` (ваш DID, у каждого аккаунта свой)
   
   **Не закрывайте эту вкладку.**
3. В новой вкладке откройте https://dash.cloudflare.com → аккаунт → домен **azenha.ai** → **DNS → Records → Add record**:
   - Type: `TXT`
   - Name: `_atproto` (только это, без `.azenha.ai`: Cloudflare допишет сам)
   - Content: вставьте строку `did=did:plc:…` из Bluesky целиком, вместе с `did=`
   - TTL: Auto
   - **Save**
4. Подождите 1–5 минут. Вернитесь в Bluesky и нажмите **Verify DNS Record**. Появится «Domain verified!» → **Update to azenha.ai**.
5. Проверка: откройте https://bsky.app/profile/azenha.ai, должен открыться ваш профиль. Старый адрес `azenhaai.bsky.social` освободится.

Если «Verify» не проходит: подождите ещё 10 минут. Проверьте, что в Content нет кавычек и пробелов и что запись именно TXT с именем `_atproto`. Проверить можно здесь: https://dns.google/query?name=_atproto.azenha.ai&type=TXT

### Шаг 3Б. Через файл (если доступа к DNS нет)

Корневой сайт azenha.ai — это репозиторий `AzenhaAI/azenha`. Его корень и есть корень сайта, папки `public/` там нет.

1. В Bluesky выберите вкладку **No DNS Panel**: она покажет DID без приставки `did=`.
2. В `AzenhaAI/azenha` создайте файл `.well-known/atproto-did`, рядом с уже лежащими там `assetlinks.json` и `apple-app-site-association`. Содержимое — одна строка без пробелов:
   ```text
   did:plc:xxxxxxxxxxxxxxxxxxxx
   ```
3. В `_headers` того же репозитория, рядом с правилами для `.well-known`, добавьте:
   ```text
   /.well-known/atproto-did
     Content-Type: text/plain
   ```
4. Задеплойте сайт и проверьте, что https://azenha.ai/.well-known/atproto-did показывает DID (сейчас там 404). Затем в Bluesky нажмите **Verify Text File** → **Update**.

## Шаг 4. Подписки и фиды (15 минут)

**Фиды**: откройте ссылку → **Pin to home**. Фид появится вкладкой на главной.

- https://bsky.app/profile/jacqueschrag.com/feed/aaandndedmea6 (Data Viz 📊)
- https://bsky.app/profile/steveharoz.com/feed/aaaizix3x5clu (StatsSky, Steve Haroz; лента 📊 Data & Viz от aendra.com с 10.12 не работает)

**Стартовые наборы**: откройте ссылку и пролистайте список. Не нажимайте Follow all на всё подряд: подпишитесь выборочно, примерно на 30–50 аккаунтов в день. Массовые подписки с нового аккаунта выглядят как спам.

1. https://bsky.app/starter-pack/chezvoila.com/3l347rina522u (Data visualization community) — главный
2. https://bsky.app/starter-pack/martinstabe.ft.com/3l373eyo7zq2u (Data Journalism)
3. https://bsky.app/starter-pack/vincedixon.bsky.social/3lakjcvolqo2k (Data Viz Journalism)
4. https://bsky.app/starter-pack/alex-lex.bsky.social/3lapag5lsxr2l (Vis Academics)
5. https://bsky.app/starter-pack/go-opendata.ca/3laof5cm67q2m (Open Data)
6. https://bsky.app/starter-pack/opensciencenl.bsky.social/3lbtv7ctvdl2y (FAIR and Open Data)
7. https://bsky.app/starter-pack/onetakechart.bsky.social/3mywua3iydz2n (Charts, open data and statistics)

Обязательно подпишитесь на: `ourworldindata.org`, `hannahritchie.bsky.social`, `datavizsociety.bsky.social`, `flowingdata.com`, `chezvoila.com`, `datawrapper.de`, `cedricscherer.com`, `eagereyes.org`, `observablehq.com`.

## Шаг 5. Первый пост-знакомство (сегодня, сразу после шагов 1–3)

1. Нажмите **New Post** (карандаш).
2. Скопируйте текст **p0** из `POSTS.md`.
3. Прикрепите картинку `p0-intro.png` → на превью **ALT** → вставьте alt-текст p0 из `POSTS.md` → **Save**.
4. Внизу окна проверьте, что язык поста — **English**.
5. **Post**.
6. На опубликованном посте: **⋯ → Pin to your profile**.

## Шаг 6. Посты с графиками (по расписанию)

| Пост | Когда (по Лиссабону) | Картинка |
|---|---|---|
| p1 | пн 14 дек, 15:00 | `p1-cultural-map.png` |
| p2 | вт 15 дек, 15:00 | `p2-power-distance-individualism.png` |
| p3 | чт 17 дек, 15:00 | `p3-uncertainty-avoidance.png` |
| p4 | пт 18 дек, 15:00 | `p4-masculinity.png` |
| p5 | пн 21 дек, 15:00 | `p5-finland-happiness.png` |
| p6 | вт 22 дек, 15:00 | `p6-portugal-happiness.png` |

15:00 в Лиссабоне — это 10:00 в Нью-Йорке: Европа ещё онлайн, Америка уже проснулась. После 22 декабря и до 5 января лучше сделать паузу: в праздники охват низкий.

Для каждого поста:

1. **New Post** → вставьте **текст поста** из `POSTS.md`.
2. Нажмите значок картинки и выберите PNG из таблицы. Карточка ссылки исчезнет, это нормально: ссылка в тексте всё равно кликабельна.
3. На превью картинки нажмите **ALT** → вставьте **alt-текст** из `POSTS.md` → **Save**. Пропускать нельзя: в dataviz-сообществе пост с графиком без alt считают невежливым, и его меньше репостят.
4. Язык — **English** → **Post**.
5. Первые 30–60 минут отвечайте на все ответы под постом. На вопросы о данных отвечайте цифрой и источником.

## Шаг 7. Каждый день, 15–20 минут

- Откройте закреплённые фиды Data Viz и оставьте 3–5 содержательных ответов: дополнение, цифра, источник. Ссылку на BullDozer давайте, только если там есть именно та цифра, о которой речь.
- Репостните 1–2 хороших чужих графика (Repost или Quote с одной фразой от себя).
- Ответьте всем, кто написал вам.

## Шаг 8. Как понять, что работает

- Сканы QR видны отдельно: App Store Connect → кампании `bluesky_banner` / `bluesky_post`; Google Play → install referrer `utm_source=bluesky_banner` / `bluesky_post`; сайт → `utm_medium=qr`.
- В аналитике сайта фильтр **utm_source = bluesky**. Кампании: `intro`, `cultural-map`, `cultural-dimensions`, `hofstede-uncertainty`, `hofstede-masculinity`, `happiness-finland`, `happiness-portugal`.
- В Bluesky смотрите лайки, репосты и ответы под каждым постом. Встроенной статистики охвата в Bluesky нет.
- Через 2 недели пришлите мне цифры: подписчики, переходы по кампаниям, лучший и худший пост. Подготовлю следующую серию.

## Перед публикацией p2–p4 (Hofstede)

В метаданных данных Hofstede написано «free for research; commercial use needs permission». Решите до 15 декабря: написать на geerthofstede.com или заменить p2–p4 темами из World Values Survey / ISSP (могу подготовить замену).
