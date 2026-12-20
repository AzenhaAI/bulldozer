# Azenha.AI setup

Как устроены сайт, QR-ссылки, аналитика и SMM-инфраструктура студии. Состояние на 20.12.2026. Секретов здесь нет и быть не должно: только где что лежит и как работает.

## Репозитории
| Репозиторий | Что в нём |
|---|---|
| `AzenhaAI/azenha` | сайт azenha.ai: главная, `/ativa`, `/papagaio`, `/bulldozer`, `/alfacat`, `/studio`, `/social`, функции Cloudflare Pages, пайплайны данных Мадейры |
| `kirshp/bulldozer` | исходники BullDozer Stats (Astro); ветки SMM: `smm/vizitki`, `content-generation`, `azenha-setup` |
| `AzenhaAI/madeira-ativa` | маркетинг, YouTube, зеркало сайта |
| `AzenhaAI/stores-admin` | админка admin.azenha.ai (Cloudflare Worker `stores-admin`) |

## Сайт azenha.ai
- Cloudflare Pages, проект `azenha`, **прямая загрузка** (не сборка из git). Слияние в `main` само по себе ничего не публикует.
- Публикует `scripts/deploy_prod.sh`: копирует дерево без служебных папок и загружает его целиком (снимок, не разница). С устаревшей копии запускать нельзя: откатит чужие разделы.
- Когда выкладывается: ночные пайплайны данных, push в AlfaCat, правки `ativa/**.html|css` (workflow `deploy-ativa.yml`), либо вручную — Actions → «Deploy after an Ativa content change» → Run workflow.
- Правка главной, `/social`, `/studio` не запускает выкладку: нужен ручной запуск или ждать ночной.
- Новую страницу добавлять в `sitemap.xml`.
- Счётчики на страницах: Google Analytics `G-M2PTQLF903` и Microsoft Clarity (сниппет копировать с главной).
- Стиль главной и `/social`: шрифты Spectral и IBM Plex Mono, фон `#10281d`/`#16382a`, золото `#c9a227`/`#e0be48`, текст `#eae3d2`, зелёный `#7ecc8a`; мотив — водяное колесо.

## QR и ссылки в сторы
- `azenha.ai/qr/<app>` (`functions/qr/[app].js`), `<app>` = `ativa`, `papagaio`, `bulldozer`, `alfacat`. Lunário добавить после одобрения Android.
- iPhone → App Store, Android → Google Play, остальное → страница приложения.
- `?s=<где показан код>` и `?c=<кампания>`: только `a-z 0-9 _ -`, до 30 знаков. Попадают в campaign token App Store, install referrer Google Play и `utm_*` сайта, видны в админке.
- Метки, которые уже используются: `tiktok`, `instagram`, `facebook`, `youtube`, `pinterest`, `bluesky_post`, `bluesky_banner`, `card_banner`, `card_strip`.

## Страница соцсетей
- `azenha.ai/social` (`social/index.html`): колесо с 11 сетями, карточки, приложения. Клик по сети шлёт в Analytics событие `social_click` с параметром `network`.
- В подвале главной ссылка «Follow».
- Аккаунты: TikTok `@azenha.ai`, Instagram `@azenha.ai`, YouTube `@azenhaai`, Facebook `Azenha.AI`, X `@azenhaai`, Threads `@azenha.ai`, LinkedIn `company/azenha.ai`, Reddit `u/AzenhaAI`, Pinterest `azenhaai`, Telegram `@azenhaai` (и `@madeira_ativa`), Discord.
- При появлении новой сети править: `social/index.html`, подвал главной и `sameAs` в JSON-LD главной.

## Админка admin.azenha.ai
- Worker `stores-admin`, вход через Telegram. Данные сторов собирает скрипт на Mac владельца и кладёт в KV.
- Блок Instagram: `/api/social` (чтение), обновление по требованию, если данным больше 20 часов. Cron не используется: 5 бесплатных триггеров аккаунта заняты.
- Чтение для агента: `/agent/read/{snapshot,index,social,check}` с секретом `READ_SECRET`.
- **Не сделано:** выкатить ветку `claude/instagram-block` (`npx wrangler deploy`) и задать одинаковый `READ_SECRET` в Wrangler и в секретах окружения Android2 (через `printf`, без перевода строки).
- Почта шлёт предупреждения Cloudflare о дневном лимите Workers (75–93%); вариант — платный план за $5.

## Instagram Graph API
- Аккаунт `azenha.ai`, id `17841430302733399`. Токен лежит сетевым секретом окружения Android2 для `graph.facebook.com`; в запросах заголовок `Authorization: Bearer dummy`, настоящий подставляет прокси.
- Права включают insights и `business_discovery`. Используем только чтение.
- Наблюдаемые аккаунты: visitmadeira, portosdamadeira, madeira_islands, visit_machico, madeirawonderhikes, portosantoline.

## Ежедневная работа SMM
- Задача по расписанию «Evening SMM: next-day package to schedule», каждый день в 17:13 по Мадейре: статистика Instagram, почта (только чтение), пакет на завтра.
- Правила дня: одна тема на все сети (вторая только для LinkedIn и X, если бизнесовая), в каждую сеть 1 публикация, максимум 2.
- Время отложенных публикаций: LinkedIn 08:30, X 09:00, Threads 12:00, Shorts 17:00, TikTok и Reels 19:00, Story 19:30, Pinterest 21:00.
- Программа и материалы: артефакт «Azenha SMM Program»; готовые ролики — «Видеотека Azenha.AI».

## Правила контента
- Полоса с QR под каждой картинкой, концовка с QR в каждом ролике.
- Студия один раз: «by Azenha.AI». Всегда «BullDozer Stats». AlfaCat — только stocks and portfolio analysis.
- Фуншал не выделяем, закрытые тропы не продвигаем, цифры только из источников.
- Португалия — только в выгодном свете.
- Публикует владелец сам.

## Что доделать
1. Админка: выкатить блок Instagram и задать `READ_SECRET`.
2. Сайт: отдельный workflow выкладки для правок главной, `/social`, `/studio` (сейчас только вручную).
3. `/social`: своя картинка превью (сейчас общая `og.png`), версия на португальском.
4. Lunário Duo: добавить в `/qr`, визитки и `/social` после одобрения в Google Play.
5. Cloudflare: решить с лимитом Workers.
