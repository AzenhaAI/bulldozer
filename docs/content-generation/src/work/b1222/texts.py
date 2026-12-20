import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import json,re
def L(app,path,plat,camp): return f'https://azenha.ai/{app}/{path}?utm_source={plat}&utm_medium=social&utm_campaign={camp}'
def xlen(s): return len(re.sub(r'https?://\S+','x'*23,s))
F=lambda p,k:{'label':p,'path':'m/d/'+k,'kind':'video' if k.endswith('.mp4') else 'img'}
T=lambda l,t:{'label':l,'text':t}
H='history'
r06_tt=("1419 to today in nine seconds: clearing a vertical island, sugar cane, wine carried on shoulders, travel without wheels, bananas on the terraces.\n\n"
 "Six centuries of Madeira, told in Madeira Ativa. Link in bio.\n\n#MadeiraHistory #Madeira #MadeiraIsland #History #Portugal #TravelMadeira")
r06_x=("1419.\n\nSix centuries of an island that never sat still: clearing a vertical island, sugar cane, wine carried on shoulders, travel without wheels, bananas on the terraces. Madeira's story in Madeira Ativa:\n"+L('ativa','madeira_history','x',H))
noite_x=("Tonight is the last Noite do Mercado before Christmas: Mercado dos Lavradores, from 20:00, free entry.\n\nChristmas on the island runs until 10 January. Every date in one calendar:\n"+L('ativa','events','x','xmas'))
li=("Why build another stock app? Because one question kept coming up: how are my stocks actually doing, next to the market?\n\n"
 "AlfaCat answers it with four tabs and nothing else:\n→ Markets: indices and theme baskets, end of day.\n→ Screener: find stocks that fit your criteria.\n→ Portfolio: your holdings and how they move, next to the index.\n→ Ask AI: questions in plain language.\n\n"
 "The chart shows one view from the Markets tab: AlfaCat's US theme baskets in 2026, to the close of 15 December. Cybersecurity stocks +85.4%, semiconductors +33.6%, AI stocks +20.4%, against +2.0% for the Nasdaq 100 index and +0.9% for the S&P 500 index.\n\n"
 "Free, no account, no ads. Information, not investment advice.\n\n"+L('alfacat','','linkedin','workbench').replace('alfacat/?','alfacat/?')+"\n\n#stocks #portfolio #dataviz")
yt_desc=("Madeira rises straight out of the Atlantic and into the clouds, which makes the whole island one big outdoor gym. A short documentary from Madeira Ativa: walking routes and levadas, trail running and MIUT, orienteering, the sea, the air, ravines and forests, and the calendar of races and events.\n\n"
 "Chapters\n0:00 An island built for sport\n0:21 Levadas and peaks\n0:36 Trail running\n0:52 MIUT Legend\n1:04 Race results\n1:17 Orienteering\n1:27 The sea\n1:40 Sail and watch\n1:55 Ravines and forests\n2:05 Every month\n2:15 Before you go\n\n"
 "Trails, races and events in one app, with today's status of every official route: "+L('ativa','','youtube','sport')+"\n\nMadeira Ativa by Azenha.AI\n\n#Madeira #MadeiraIsland #TrailRunning")
pg_tt=("Christmas Eve in Portugal in 5 words: a consoada, o bacalhau, o Pai Natal, a Missa do Galo, Feliz Natal! Which one was new to you?\n\n"
 "Learn European Portuguese with PapaGaio. Link in bio.\n\n#EuropeanPortuguese #LearnPortuguese #Portugal #Natal #PortugueseLanguage #Christmas")
days=[]
# 22.12
days.append({'date':'2026-12-22','items':[
 {'ch':'LI','title':'AlfaCat — Four tabs (stocks and portfolio only)','time':'09:00',
  'note':'График: alfacat/data/indices.json (repo AzenhaAI/azenha), рост с 31.12.2025 по закрытие 15.12.2026; корзины Crypto stocks, BTC, золото, нефть исключены по правилу. Если хотите цифры на 21.12 — попросить перерисовать в утро поста. Названия четырёх вкладок (Markets, Screener, Portfolio, Ask AI) сверить с приложением. Квадрат QR ведёт на ?s=linkedin.',
  'texts':[T('LinkedIn',li),T('Alt text','Bar chart: AlfaCat US theme baskets, change in 2026 to the close of 15 December. Cybersecurity stocks +85.4%, semiconductor stocks +33.6%, AI stocks +20.4%, all US stocks (AlfaCat Composite) +4.2%, Nasdaq 100 index +2.0%, S&P 500 index +0.9%, GLP-1 stocks +0.8%, defence stocks −2.0%, power-for-AI stocks −12.1%.')],
  'files':[F('LinkedIn chart','1222-li-alfacat-themes.png')]},
 {'ch':'TT','title':'r06 History of Madeira since 1419 — TikTok + Shorts (Ativa)','time':'13:00',
  'note':'Видео без звука: добавить музыку в приложении. Ролик r06 из Social Kit + официальная концовка Ativa 3 с (QR проверен). X-видео по желанию (не больше 2 в неделю). Картинка Pinterest-видео: обложка 1222-r06-history-cover.png.',
  'texts':[T('TikTok',r06_tt),T('Shorts title','Madeira since 1419 in 9 seconds #shorts'),
   T('Shorts description',"Six centuries of an island that never sat still: clearing a vertical island, sugar cane, wine carried on shoulders, travel without wheels, bananas on the terraces.\n\nThe full story in Madeira Ativa: "+L('ativa','madeira_history','youtube',H)+"\n\n#Madeira #MadeiraHistory #Shorts"),
   T('X video',r06_x),
   T('Pinterest video pin — title','History of Madeira since 1419: six centuries in 9 seconds'),
   T('Pinterest video pin — description','Madeira history in one short, from 1419: clearing a vertical island, the sugar cane era, wine carried on shoulders, travel without wheels and bananas on the terraces. The full timeline of the island is in Madeira Ativa, the free app for trails, events and island life.'),
   T('Pinterest video pin — link / board',L('ativa','madeira_history','pinterest',H)+'\nBoard: Madeira Travel Tips')],
  'files':[F('Reel / Short / TikTok','1222-r06-history-reel.mp4'),F('Cover','1222-r06-history-cover.png')]},
 {'ch':'SC','title':'Snapchat: r06 History of Madeira (Ativa)','time':'18:00','note':'Тот же файл, что в TikTok; без ссылок. Добавить музыку в приложении.',
  'texts':[T('Snapchat','Madeira since 1419 in 9 seconds: sugar cane, wine on shoulders, bananas on the terraces · Madeira Ativa')],'files':[F('Snap','1222-r06-history-reel.mp4')]},
 {'ch':'IG','title':'Reel r06 — History of Madeira since 1419 (Ativa)','time':'19:00','note':'Тексты из Social Kit (r06). Видео без звука: добавить музыку в приложении. Обложка — 1222-r06-history-cover.png (кадр без полосы, это допустимо).',
  'texts':[T('Instagram',"1419.\n\nSix centuries of an island that never sat still: clearing a vertical island, sugar cane, wine carried on shoulders, travel without wheels, bananas on the terraces.\n\nThe full story in Madeira Ativa. Link in bio.\n\n#MadeiraHistory #Madeira #MadeiraIsland #History #Portugal"),
   T('Facebook',"1419.\n\nSix centuries of an island that never sat still: clearing a vertical island, sugar cane, wine carried on shoulders, travel without wheels, bananas on the terraces.\n\nThe full story in Madeira Ativa.\n\n"+L('ativa','madeira_history','facebook',H))],
  'files':[F('Reel','1222-r06-history-reel.mp4'),F('Cover','1222-r06-history-cover.png')]},
 {'ch':'YT','title':'Sport and nature on Madeira (Ativa, long)','time':'19:00',
  'note':'Видео собирает long-video job (vod/1222-…); фраза «Sail out of Funchal» (~1:41) заглушена. Главы взяты из файла chapters.txt исходника: после сборки проверить, что концовка не сдвинула 2:15. Миниатюра 1280×720 с полосой Ativa, QR ?s=youtube проверен. В описании нет цифр и упоминаний платы за тропы.',
  'texts':[T('Title','Sport and nature on Madeira: trails, trail running, sea and sky'),T('Description',yt_desc)],
  'files':[F('Thumbnail','1222-yt-sport-thumb.jpg')]},
 {'ch':'PIN','title':'Pins: RSI (AlfaCat) + World Values Survey extremes (BullDozer Stats)','time':'21:00',
  'note':'Пины из Pinterest Kit: убран лишний логотип сверху, добавлено «by Azenha.AI», QR заменён на ?s=pinterest (проверены). На пине BullDozer имя исправлено на «BullDozer Stats». Цифры WVS сверены с surveys/wvs-secular.json и wvs-emancipative.json (Чехия 0.574, Германия 0.676, Египет 0.174/0.237; 64 записи = 63 страны + Макао). Описание доски без «ETFs».',
  'texts':[T('RSI — title','What is RSI? The relative strength index in one picture'),
   T('RSI — description','RSI is a momentum oscillator on a 0–100 scale. Above 70 is often called overbought, below 30 oversold, 30–70 neutral. A tendency, not a signal. Investing basics from the AlfaCat glossary. Educational, not investment advice.'),
   T('RSI — link / board',L('alfacat','glossary/','pinterest','glossary')+'\nBoard: Investing Basics & Market Charts'),
   T('WVS — title','Most secular, most traditional: the extremes of the World Values Survey'),
   T('WVS — description',"Four extremes among the 63 countries of World Values Survey wave 7: most secular Czechia (0.57), most self-expression Germany (0.68), most traditional and most survival-oriented Egypt. Indices 0–1, Welzel's secular and emancipative values. Explore every country in BullDozer Stats."),
   T('WVS — link / board',L('bulldozer','stories/cultural-map/','pinterest','culture')+'\nBoard: World Data & Infographics')],
  'files':[F('RSI pin','1222-pin-rsi.png'),F('WVS pin','1222-pin-wvs-extremes.png')]}]})
# 23.12
days.append({'date':'2026-12-23','items':[
 {'ch':'IG','title':'Пост: Noite do Mercado — последняя ночь рынка (Ativa)','time':'12:00',
  'note':'Факты: events.json (Noite do Mercado no Mercado dos Lavradores, 23.12, 20:00, Free) и eventsmadeira.json (Noites do Mercado 9–23.12). Утром проверить, что событие не перенесено. ig.png — для Instagram (QR ?s=instagram), fb.png — для страницы Azenha.AI в Facebook (?s=facebook).',
  'texts':[T('Instagram',"Tonight is the last Noite do Mercado before Christmas 🎄\n\nMercado dos Lavradores, from 20:00, free entry.\n\nChristmas on the island runs until 10 January. Every date is in Madeira Ativa. Link in bio.\n\n#NoiteDoMercado #MadeiraChristmas #Madeira #MadeiraIsland #NatalNaMadeira"),
   T('Facebook',"Tonight is the last Noite do Mercado before Christmas 🎄\n\nMercado dos Lavradores, from 20:00, free entry.\n\nChristmas on the island runs until 10 January. Every date in one calendar in Madeira Ativa:\n"+L('ativa','events','facebook','xmas')),
   T('Alt text','Green card: Tonight, 23 December. Noite do Mercado. The last market night before Christmas, at Mercado dos Lavradores. From 20:00, free entry. Christmas on the island runs until 10 January. Madeira Ativa app band with store badges and QR code.')],
  'files':[F('Instagram','1223-noite-ig.png'),F('Facebook','1223-noite-fb.png')]},
 {'ch':'TH','title':'Threads: last Noite do Mercado (Ativa)','time':'12:00','note':'Карточка того же дизайна, QR ?s=threads.',
  'texts':[T('Threads',"Last Noite do Mercado before Christmas is tonight: Mercado dos Lavradores, from 20:00, free entry.\n\nGo early, it fills up fast. And if you miss it, Christmas on the island runs until 10 January. All the dates:\n"+L('ativa','events','threads','xmas'))],
  'files':[F('Threads card','1223-th-noite-do-mercado.png')]},
 {'ch':'TT','title':'Micro PR 23: what does “azenha” mean? (Ativa)','time':'13:00',
  'note':'Микро-ролик из каталога (fact_what_azenha_means_en), старая концовка без QR отрезана на 7.65 с, добавлена официальная концовка Ativa 3 с (QR проверен). Звук исходника сохранён до 7.65 с с затуханием. Перед постом проверить статус PR 23 (16.12 — открыта). Без IG/FB Reels и без X.',
  'texts':[T('TikTok',"What does “azenha” mean? A water mill. An old Portuguese word, from the Arabic as-sāniya.\n\nThis one gave its name to PR 23 Levada da Azenha in Caniço. Today's trail status in Madeira Ativa, link in bio.\n\n#Madeira #MadeiraIsland #Levada #Portuguese #WaterMill"),
   T('Shorts title','What does “azenha” mean? A Madeira word in 10 seconds #shorts'),
   T('Shorts description',"Azenha: a water mill. An old Portuguese word, from the Arabic as-sāniya, and the name of PR 23 Levada da Azenha in Caniço, Madeira.\n\nTrail status and every official route: "+L('ativa','','youtube','pr23')+"\n\n#Madeira #Levada #Shorts"),
   T('Pinterest video pin — title','What does “azenha” mean? The water-mill word behind a Madeira levada'),
   T('Pinterest video pin — description','Azenha is an old Portuguese word for a water mill, from the Arabic as-sāniya. On Madeira it names PR 23 Levada da Azenha in Caniço, a short official levada walk past the ruins of its mill. Check today’s trail status in Madeira Ativa before you go.'),
   T('Pinterest video pin — link / board',L('ativa','','pinterest','pr23')+'\nBoard: Madeira Levada Hikes')],
  'files':[F('Short / TikTok','1223-azenha-meaning-short.mp4')]},
 {'ch':'X','title':'Noite do Mercado — last market night (Ativa)','time':'14:00','note':'Карточка 1600×900, QR ?s=x.',
  'texts':[T('X',noite_x),T('Alt text','Green card: Tonight, Wednesday 23 December. Noite do Mercado. The last market night before Christmas, at Mercado dos Lavradores. From 20:00, free entry. Christmas on the island runs until 10 January.')],
  'files':[F('X card','1223-x-noite-do-mercado.png')]},
 {'ch':'IG','title':'Сторис 🎄 s2-nights — last Noite do Mercado (Ativa)','time':'17:00',
  'note':'Старая s2-nights из Social Kit содержала список городов (с Funchal) и даты 9–23.12, поэтому сторис пересобрана: «Tonight · 23 December · The last Noite do Mercado». Стикер-ссылку поставить в пустую зону под текстом. story.png — Instagram, story-fb.png — Facebook. Добавить в Highlight Ativa.',
  'texts':[T('Instagram — link sticker',L('ativa','events','instagram','xmas')),T('Facebook — link sticker',L('ativa','events','facebook','xmas')),T('Link sticker text','All Christmas dates')],
  'files':[F('Story Instagram','1223-s2-nights-story.png'),F('Story Facebook','1223-s2-nights-story-fb.png')]},
 {'ch':'PIN','title':"Pins: Portugal's statistical twins (BullDozer Stats) + drawdown (AlfaCat)",'time':'21:00',
  'note':'Цифры twins сверены со страницей azenha.ai/bulldozer/country/portugal (репо azenha): Италия 78%, Испания 78%, Уругвай 76%, Чехия 76%, Литва 75%, 168 показателей. Если на странице к 23.12 цифры изменятся — пин не трогать, но описание сверить. Футер: «BullDozer Stats», QR ?s=pinterest проверены.',
  'texts':[T('Twins — title','Which countries are most like Portugal? Statistical twins'),
   T('Twins — description','Countries most similar to Portugal across 168 shared indicators, by global percentiles: Italy 78%, Spain 78%, Uruguay 76%, Czechia 76%, Lithuania 75%. Every country profile in BullDozer Stats shows its latest value and world rank on each indicator, with the source.'),
   T('Twins — link / board',L('bulldozer','country/portugal/','pinterest','countries')+'\nBoard: World Data & Infographics'),
   T('Drawdown — title','What is a drawdown? Max drawdown explained'),
   T('Drawdown — description','A drawdown is the peak-to-trough fall of a portfolio or a stock, in percent. Max drawdown is the worst such fall over a period. A 50% fall needs a 100% gain to get back to the peak. Investing basics from the AlfaCat glossary. Educational, not investment advice.'),
   T('Drawdown — link / board',L('alfacat','glossary/','pinterest','glossary')+'\nBoard: Investing Basics & Market Charts')],
  'files':[F('Twins pin','1223-pin-portugal-twins.png'),F('Drawdown pin','1223-pin-drawdown.png')]}]})
# 24.12
days.append({'date':'2026-12-24','items':[
 {'ch':'ADM','title':'Срок: BullDozer New Year stats (пост 29.12). LinkedIn молчит 24–26.12','time':'утро','note':'Сегодня крайний срок по материалу BullDozer New Year stats для поста 29.12. В LinkedIn 24–26.12 ничего не публикуем.','texts':[],'files':[]},
 {'ch':'ADM','title':'До 28.12 прислать список релизов 2026 для LinkedIn 29.12','time':'утро','note':'Нужен ваш список релизов студии за 2026 год (что и когда вышло) до 28.12 — без него пост-итог 29.12 не собрать.','texts':[],'files':[]},
 {'ch':'TT','title':'Christmas Eve in Portugal in 5 words (PapaGaio) — short + Reels','time':'11:00',
  'note':'Новый ролик 17 с (5 карточек + официальная концовка PapaGaio 3 с, QR проверен). Без звука — добавить музыку в приложении. Слова и примеры — стандартный pt-PT из набора 21.12; желательно проверка носителем (в словаре PapaGaio сверено только «bacalhau»). Обложка — кадр без полосы.',
  'texts':[T('TikTok',pg_tt),T('Shorts title','Christmas Eve in Portugal in 5 words 🎄 European Portuguese #shorts'),
   T('Shorts description',"A consoada, o bacalhau, o Pai Natal, a Missa do Galo and Feliz Natal: five words for Christmas Eve, the way Portugal says them.\n\nLearn European Portuguese with PapaGaio: "+L('papagaio','','youtube','xmas')+"\n\n#EuropeanPortuguese #LearnPortuguese #Shorts"),
   T('Instagram Reels',"Christmas Eve in Portugal in 5 words 🎄\n\na consoada · o bacalhau · o Pai Natal · a Missa do Galo · Feliz Natal!\n\nWhich one was new to you? European Portuguese with PapaGaio. Link in bio.\n\n#EuropeanPortuguese #LearnPortuguese #Portugal #Natal #PortugueseLanguage"),
   T('Facebook Reels',"Christmas Eve in Portugal in 5 words 🎄 a consoada, o bacalhau, o Pai Natal, a Missa do Galo, Feliz Natal! Which one was new to you?\n\nLearn European Portuguese with PapaGaio:\n"+L('papagaio','','facebook','xmas')),
   T('Pinterest video pin — title','Christmas Eve in Portugal in 5 words: European Portuguese'),
   T('Pinterest video pin — description','Five European Portuguese words for 24 December: a consoada (Christmas Eve dinner), o bacalhau (salt cod), o Pai Natal (Father Christmas, not Papai Noel), a Missa do Galo (Midnight Mass) and Feliz Natal! or Boas Festas! Learn the Portugal way with PapaGaio.'),
   T('Pinterest video pin — link / board',L('papagaio','','pinterest','xmas')+'\nBoard: European Portuguese')],
  'files':[F('Short / Reel / TikTok','1224-xmas-eve-words-short.mp4'),F('Cover','1224-xmas-eve-words-cover.png')]},
 {'ch':'IG','title':'Reel 11:00: Christmas Eve in 5 words (PapaGaio)','time':'11:00','note':'Указатель: видео 1224-xmas-eve-words-short.mp4 и тексты Instagram Reels / Facebook Reels — в пункте TT 11:00. Обложка 1224-xmas-eve-words-cover.png.','texts':[],'files':[]},
 {'ch':'PIN','title':'Pin: What is market cap? (AlfaCat)','time':'21:00','note':'Пин из Pinterest Kit: лишний логотип убран, «by Azenha.AI» добавлено, QR ?s=pinterest проверен.',
  'texts':[T('Title','What is market cap? Market capitalisation explained'),
   T('Description',"Market cap = share price × shares outstanding: the market's price tag for the whole company. It is not revenue, profit or the price of one share. Investing basics from the AlfaCat glossary. Educational, not investment advice."),
   T('Link / board',L('alfacat','glossary/','pinterest','glossary')+'\nBoard: Investing Basics & Market Charts')],
  'files':[F('Pin','1224-pin-market-cap.png')]}]})
# checks
for d in days:
    for it in d['items']:
        for t in it['texts']:
            s=t['text']; l=t['label']
            if 'Funchal' in s or 'ETF' in s or 'crypto' in s.lower(): print('BAD',l,it['title'])
            if l.startswith('X'): print('X',l,xlen(s))
            if l=='Threads': print('TH',len(s))
            if 'title' in l.lower() and 'Pinterest' in l or l.endswith('— title') or l=='Title': print('T',l,len(s))
            if 'description' in l.lower() and ('Pinterest' in l or '—' in l or l=='Description') and it['ch']!='YT': print('D',l,len(s))
            if it['ch'] in ('IG','TT') and l in('Instagram','TikTok','Instagram Reels'): print('#',l,s.count('#'))
json.dump({'days':days},open(SMM_ROOT+'/work/b1222/result.json','w'),ensure_ascii=False,indent=1)
