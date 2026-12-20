import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import json
N={}
N['19tt']=("Файл 1219-pr23-stone-quiz.mp4 (24 с, 12,3 МБ) для TikTok, Shorts, Reels, X и Pinterest. Квиз из каталога; старая концовка без QR (с 21,0 с) заменена официальной карточкой Ativa 9:16 на 3 с, QR проверен (azenha.ai/qr/ativa). "
 "Музыка уже в ролике, под карточкой тишина. AI-метка: нет. IG/FB Reel — второй Reels за день: 12:00 или Trial Reel. X-видео по желанию (не больше 2 в неделю). "
 "Утром проверить статус PR 23 (16.12: open). Цифры: 1,3 км / ~20 мин, без платы, автобусы 110/113/155 — официальный щит (UPLOAD.md); 44 тропы — trails_status.json.")
N['19sc']="Тот же файл 1219-pr23-stone-quiz.mp4. В Snapchat ссылки не ставятся, только короткая подпись."
N['19ig']=("Reel 1219-r05-words-reel.mp4 (r05 из Social Kit + карточка Ativa 3 с, всего 12 с), обложка 1219-r05-words-cover.png. Ролик без звука: добавить музыку в приложении Instagram (через Business Suite уйдёт без звука). "
 "Слова и «1,782 words» сверены с words/madeira_vocab.json (count 1782; olreite, bísenes, bicueites, gengebia есть). Сторис по желанию, стикер: https://azenha.ai/ativa/madeira_words?utm_source=instagram&utm_medium=social&utm_campaign=words")
N['19pin1']="Пин 1219-pin-miut-races.png уже готов (EXISTS). Цифры сверены с miut_data.json (2026: Legend 110 km, 581 финишёр, 12:48:03 / 14:54:59). Доска Madeira Trail Running."
N['19pin2']="Пин 1219-pin-alfacat-beta.png уже готов (EXISTS). В описании доски Investing Basics не должно быть «ETFs»."
N['20adm']=("Проверить в azenha.ai/ativa статус PR 9 Levada do Caldeirão Verde и PR 8 Vereda da Ponta de São Lourenço. PR 9 открыта снова 16.12 (была закрыта 11–15.12), PR 8 на 16.12 open. "
 "Если PR 9 закрыта → в 18:00 и 19:00 вместо PR 9 публиковать 1220-backup-quiz-trail-highest.mp4 с текстами Backup. Также проверить ленту IG и YouTube: если «Guess the levada PR 9» уже выходил (план 28.11) → тоже backup. "
 "Если PR 8 закрыта → пин 21:00 не публиковать, перенести.")
N['20tt']=("Основной: 1220-guess-pr9.mp4 (14,5 с; старая концовка с 11,5 с заменена карточкой Ativa, QR проверен). ИИ-анимация реального фото → включить AI-метку (TikTok: AI-generated content; YouTube: Altered or synthetic content = Yes). "
 "Запасной: 1220-backup-quiz-trail-highest.mp4 (13,5 с, концовка с 10,5 с заменена; по каталогу ai = да → метку AI тоже включить). Без Pinterest-видео (PR 9 был в пинах 12.12) и без X. "
 "Цифры PR 9 — levadas.json (official: 8.7 km one way, 6:30 h, moderate; 13 туннелей). В подписях название тропы не пишем, чтобы не выдать ответ. В backup-квизе вариант A — PR 4 Levada do Barreiro, на 16.12 закрыта: в текстах не называется; ответ PR 1 частично открыт.")
N['20ig']=("Тот же файл 1220-guess-pr9.mp4, обложка — кадр «Guess the levada». AI-метка: да. Перед публикацией: если «Guess the levada PR 9» уже выходил (28.11) или PR 9 закрыта, ставить 1220-backup-quiz-trail-highest.mp4 "
 "с текстами «Backup · Instagram Reels» и «Backup · Facebook Reels» из пункта TT 18:00. Сторис со стикером по желанию: https://azenha.ai/ativa/levada-game?utm_source=instagram&utm_medium=social&utm_campaign=levada")
N['20pin']=("Пин 1220-pin-pr8-sao-lourenco.png: из kit levada-05-pr8 убран лишний логотип студии сверху, в футер добавлено «by Azenha.AI», QR → https://azenha.ai/qr/ativa?s=pinterest (проверен). "
 "Карточка DISTANCE: официальные 4 km (Visit Madeira, levadas.json official) с подписью «map 3.0 km» (OSM в Ativa); профиль, +82/−94 м и 81 м — по OSM-треку; плата 3.00 EUR — levadas.json. Публиковать, только если PR 8 утром открыта.")
N['21adm']=("1) Статус троп на сегодня → заполнить [CHECK] в посте Week 52 (Telegram) и в снимке Discord (на 16.12: 27 open · 1 partial (PR 1) · 16 closed из 44). "
 "2) PR 23 открыта? В шорте 18:00 голос говорит «PR 23 is open» — если закрыта, шорт не публиковать. "
 "3) Hofstede: разрешения на коммерческое использование нет (rights@geerthofstede.com) — решить по посту X 14:00. "
 "4) Сверить события недели в azenha.ai/ativa/events (календарь пополняется).")
N['21tg']=("Канал @madeira_ativa, текстовый пост. События — events.json (сформирован 16.12), утром сверить. Блок троп заполнить утром (на 16.12: 27 / 1 / 16; закрыты в т.ч. PR 10 и PR 17). "
 "Volta à Cidade: в events.json 18:00, по правилам AARAM главный старт 20:00 (детские забеги 18:15–18:45) — в тексте 20:00. «Funchal» нигде не пишем (Volta à Cidade без «do Funchal»). "
 "Ссылки t.me/madeira_ebot?start=… работают только после слияния ветки telegram-start-deeplinks, поэтому стоит простой t.me/madeira_ebot. Строка 💡 — связка с каруселью PapaGaio 19:00.")
N['21dc']="Канал #trail-conditions. Цифры заполнить утром по azenha.ai/ativa (16.12: 27 / 1 / 16). Закрепить вместо снимка от 16.12."
N['21x']=("Картинка 1221-x-masculinity.png (1200×675, полоса BullDozer Stats, QR ?s=x проверен). Данные: bulldozer/src/data/surveys/hofstede-masculinity.json — 65 стран, значения 2010: Slovakia 110, Japan 95, Portugal 31, Sweden 5, медиана 50. "
 "Лицензия Hofstede: бесплатно для исследований, коммерческое использование — с разрешения (rights@geerthofstede.com). Alt text вставить при прикреплении картинки.")
N['21th']=("Текстовый пост (≤500 знаков), те же 8 слов, что в карусели 19:00. prenda и lapinha сверены со словарём PapaGaio; остальные — стандартный pt-PT, желательно проверка носителем.")
N['21tt']=("Файл 1221-pr23-story.mp4 (52,9 с, 13,3 МБ): шорт с голосом (EN) из каталога; старая карточка (с 46,8 с) заменена карточкой Ativa, голос «PR 23 is open. Check today's status…» идёт поверх новой карточки — утром проверить статус PR 23. "
 "Сжат двумя проходами (~1,85 Мбит/с, лёгкое шумоподавление), чтобы влезть в 14 МБ. AI-метка: нет. Без IG/FB Reels (27.12 Reel «why Azenha»), без X/Threads/LinkedIn. На 0–7 с в кадре официальный щит тропы с мелкой надписью-указателем «Funchal».")
N['21ig']=("10 слайдов 1080×1350: 1221-pg-xmas-01..10-ig.png для Instagram (QR ?s=instagram), 1221-pg-xmas-01..10-fb.png для Facebook (QR ?s=facebook); все QR проверены. Слайд 1 — обложка, 2–9 — слова с примером, 10 — призыв. "
 "«Papai Noel» серым и зачёркнут красным. prenda и lapinha сверены со словарём PapaGaio; consoada, bolo-rei, presépio, Missa do Galo отдельной статьи в словаре нет — рекомендую проверку носителем.")
N['21pin']=("Пин 1221-pin-alfacat-dividend-yield.png: из kit alfacat-06 убран лишний логотип, «by Azenha.AI» в футере, QR → https://azenha.ai/qr/alfacat?s=pinterest (проверен). В описании доски — без «ETFs».")
N['issues']=[
 "20.12: если PR 9 утром закрыта или Reel/Short «Guess the levada PR 9» уже выходил 28.11 — публиковать запасной квиз (тексты Backup готовы). В запасном квизе вариант A — PR 4 Levada do Barreiro (на 16.12 закрыта): в подписях не названа, но в кадре видна — решить, допустимо ли.",
 "Пин PR 8: на картинке расстояние исправлено на официальные 4 km с подписью «map 3.0 km»; профиль и шкала 0–3 km — по OSM-треку. Проверить, устраивает ли такая подача.",
 "В шортах PR 23 (квиз 19.12, 13–15 с; story 21.12, 0–7 с) на фото официального щита тропы мелко читается указатель «Funchal». Решить: оставить (это реальный щит) или замазать.",
 "Story 21.12: голос «PR 23 is open» звучит поверх новой карточки — публиковать, только если PR 23 открыта 21.12.",
 "X 21.12 (Hofstede masculinity): данные «free for research, commercial use needs permission» — разрешения нет, решение за владельцем.",
 "Карусель и Threads PapaGaio 21.12: примеры предложений написаны по стандартному pt-PT; в словаре PapaGaio подтверждены только prenda и lapinha — нужна проверка носителем.",
 "Week 52: время Volta à Cidade 28.12 расходится (events.json 18:00, правила AARAM — главный старт 20:00); в тексте 20:00. Блок троп и Discord — [CHECK] заполнить утром 21.12.",
 "Ролики 1219-pr23-stone-quiz и 1221-pr23-story сжаты двухпроходным кодированием с лёгким шумоподавлением (12,3 и 13,3 МБ): CRF 28 давал 15,5 и 36 МБ. QR в конечной карточке всех роликов — официальный azenha.ai/qr/ativa (без ?s=)."
]
json.dump(N,open(SMM_ROOT+'/work/b1219/notes.json','w'),ensure_ascii=False,indent=1)
