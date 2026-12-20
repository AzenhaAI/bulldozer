import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import json,re
U=lambda app,path,src,camp: f'https://azenha.ai/{app}/{path}?utm_source={src}&utm_medium=social&utm_campaign={camp}'
def T(label,text): return {'label':label,'text':text}
def Fv(label,f,kind): return {'label':label,'path':'m/d/'+f,'kind':kind}

# ---------- 19.12 ----------
stone_tt=f"""What is this stone doing on a Madeira trail? Four clues, then the answer. Guess in the comments before it shows.

It lies on PR 23 Levada da Azenha in Caniço, an official trail of 1.3 km, about 20 minutes. Today's trail status: Madeira Ativa, link in bio.

#Madeira #MadeiraIsland #Levada #MadeiraHiking #TrailQuiz"""
stone_yt_t="What is this stone doing on a Madeira trail? #shorts"
stone_yt_d=f"""Four clues, one stone. Guess before the answer.

PR 23 Levada da Azenha, Caniço, Madeira: an official trail of 1.3 km, about 20 minutes (official trail board), no entry fee.

Check today's status of Madeira's 44 official trails: {U('ativa','','youtube','pr23')}"""
stone_ig=f"""What is this stone doing on a Madeira trail? Four clues, then the answer. Your guess?

PR 23 Levada da Azenha, Caniço: an official trail of 1.3 km, about 20 minutes. Today's status of every official trail in Madeira Ativa. Link in bio.

#Madeira #MadeiraIsland #Levada #LevadaWalk #MadeiraHiking"""
stone_fb=f"""What is this stone doing on a Madeira trail? Four clues, then the answer. Your guess?

PR 23 Levada da Azenha, Caniço: an official trail of 1.3 km, about 20 minutes. Today's status of every official trail in Madeira Ativa.
{U('ativa','','facebook','pr23')}"""
stone_x=f"""What is this stone doing on a Madeira trail? Four clues, then the answer.

PR 23 Levada da Azenha, Caniço: 1.3 km, about 20 minutes.
{U('ativa','','x','pr23')}"""
stone_pin_t="What is this stone on a Madeira levada? PR 23 Levada da Azenha quiz"
stone_pin_d="Four clues and the answer: a stone you pass on PR 23 Levada da Azenha in Caniço, Madeira. The official trail is 1.3 km, about 20 minutes, with no entry fee and buses 110, 113 and 155 near the start. A short levada walk with a story behind its name. Check today's trail status in Madeira Ativa before you go."
stone_sc="What is this stone doing on a Madeira trail? Four clues, then the answer. PR 23 Levada da Azenha, Madeira · Madeira Ativa"

r05_ig="""Olreite, bísenes, bicueites, gengebia.
Madeiran words that came from English: all right, business, be quiet, ginger beer.
From the Vocabulário Popular da Madeira (1950). All 1,782 words are in Madeira Ativa. Link in bio.
#Madeira #MadeiraIsland #Madeirense #PortugueseLanguage #Etymology #Words"""
r05_fb=f"""Olreite, bísenes, bicueites, gengebia.
Madeiran words that came from English: all right, business, be quiet, ginger beer.
From the Vocabulário Popular da Madeira (1950). All 1,782 words are in Madeira Ativa.
{U('ativa','madeira_words','facebook','words')}"""
r05_alt="Madeiran words borrowed from English: olreite from “all right”, bísenes from “business”, bicueites from “be quiet”, gengebia from “ginger beer”. Vocabulário Popular da Madeira, 1950. All 1,782 words in Madeira Ativa."

miut_t="MIUT 2026 results: five races from 17 km to 110 km, winning times"
miut_d="Madeira Island Ultra Trail 2026 (25 April): Legend 110 km won in 12:48:03 (men) and 14:54:59 (women), Advanced 80 km, Discover 56 km, Marathon 40 km and Starter 17 km, with finishers for each race. Planning MIUT 2027? Start with the numbers."
miut_l=U('ativa','','pinterest','miut')
beta_t="What is beta in stocks? Volatility vs the market, explained"
beta_d="Beta measures how much a stock moves relative to the market. Beta 1 moves with the market, above 1 swings more, below 1 swings less. It is measured on past prices, so it describes rather than predicts. Investing basics from the AlfaCat glossary. Educational, not investment advice."
beta_l=U('alfacat','glossary/','pinterest','glossary')

# ---------- 20.12 ----------
pr9_tt="""Guess the levada from its elevation profile: 8.7 km one way, about 6:30 hours official time, 13 tunnels. The answer is at the end. Your guess?

Every official trail with real elevation and today's status in Madeira Ativa, link in bio.

#Levadas #LevadaWalk #MadeiraHiking #Madeira #MadeiraIsland"""
pr9_yt_t="Guess the Madeira levada from its elevation profile #shorts"
pr9_yt_d=f"""8.7 km one way, about 6:30 hours official time, 13 tunnels, moderate. Which levada is it? The answer is at the end.

More profiles in Guess the Levada, free in Madeira Ativa: {U('ativa','levada-game','youtube','levada')}"""
bk_tt="""Which official Madeira trail climbs highest? Three options, the answer at the end. Your pick?

Real elevation and today's status of all 44 official trails in Madeira Ativa, link in bio.

#MadeiraHiking #Madeira #MadeiraIsland #Levadas #TrailQuiz"""
bk_yt_t="Which official Madeira trail climbs highest? #shorts"
bk_yt_d=f"""Three official trails, one answer at the end. Heights from the official trail data (Visit Madeira).

Real elevation and today's status of all 44 official trails: {U('ativa','','youtube','quiz')}"""
bk_ig="""Which official Madeira trail climbs highest? Three options, the answer at the end. Comment your pick before it shows.

Real elevation and today's status of all 44 official trails in Madeira Ativa. Link in bio.

#MadeiraHiking #Madeira #MadeiraIsland #Levadas #TrailQuiz"""
bk_fb=f"""Which official Madeira trail climbs highest? Three options, the answer at the end. Comment your pick before it shows.

Real elevation and today's status of all 44 official trails in Madeira Ativa.
{U('ativa','','facebook','quiz')}"""
pr9_ig="""Guess the levada from its elevation profile. The answer is at the end.
8.7 km one way, about 6:30 hours official time, 13 tunnels, moderate.
More profiles in Guess the Levada, free in Madeira Ativa. Link in bio.
#Levadas #LevadaWalk #MadeiraHiking #Madeira #MadeiraIsland"""
pr9_fb=f"""Guess the levada from its elevation profile. The answer is at the end.
8.7 km one way, about 6:30 hours official time, 13 tunnels, moderate.
More profiles in Guess the Levada, free in Madeira Ativa.
{U('ativa','levada-game','facebook','levada')}"""
pr8_t="PR8 Ponta de São Lourenço hike, Madeira: distance, time, profile"
pr8_d="PR 8 Vereda da Ponta de São Lourenço on Madeira's eastern tip: officially 4 km one way from Baía d'Abra to Casa do Sardinha, about 2 h 30, moderate (Visit Madeira). The mapped track in Madeira Ativa is 3.0 km, +82 / −94 m, high point 81 m. Fee listed: 3 EUR. Elevation profile for planning the São Lourenço hike; check today's trail status before you go."
pr8_l=U('ativa','','pinterest','levada')

# ---------- 21.12 ----------
tg=f"""This week on Madeira · 21 – 27 Dec

🏃 Races
Fri 25 · Madeira Running Xmas Edition, Av. do Mar, 09:00 (free)
Mon 28 · Volta à Cidade 5.85 km, the São Silvestre race, main start 20:00

🎄 Festas
Mon 21 · Christmas street entertainment at the Porto Moniz natural pools, 12:00
Tue 22 · Christmas in Câmara de Lobos, Estreito market square, 17:30
Wed 23 · Noite do Mercado at the Mercado dos Lavradores from 20:00, the last market night (free)
Wed 23 · The last of the Missas do Parto, the dawn masses before Christmas
Fri 25 & Sun 27 · Christmas in Santana, Praça da Cidade, 10:00
Sat 26 · "Romantic Winter Wonderland" concert, Congress Centre auditorium, 19:00
Sun 27 · Rota dos Presépios, a nativity-scene walk from Seixal church, 14:00 (free)
All week · Mercadinho de Natal on Av. Arriaga and the Aldeia Etnográfica (until 10 Jan), Aldeia de Natal (until 6 Jan)

🥾 Trails, as of [CHECK: 21 Dec] (IFCN)
[CHECK: 27 as of 16.12] open · [CHECK: 1] partly open · [CHECK: 16] closed, of 44
Closed include [CHECK: PR 10 Levada do Furado, PR 17 Caminho do Pináculo e Folhadal].
PR 1 Vereda do Areeiro is [CHECK: only partly open].
Classified trails need a booking and a fee.
Live status: t.me/madeira_ebot

💡 Thursday 24 is the consoada, Christmas Eve dinner. On Madeira the nativity scene is a lapinha. The words in European Portuguese: @papagaio_ebot

Everything else: {U('ativa','','telegram','week-52')}"""
dc=f"""🟢 Trail status snapshot — 21 Dec 2026
Of 44 official trails: [CHECK: 27 as of 16.12] open · [CHECK: 1] partially open · [CHECK: 16] closed (source: IFCN, via Madeira Ativa).
⚠️ Since 1 Jan 2026 classified trails have a new fee & booking model — check IFCN's FAQ before you go.
Live status, today's weather along each route and IPMA warnings: {U('ativa','','discord','trail_status')}
Walked one today? Post: trail · date · conditions (dry / muddy / foggy / closed)."""
xm=f"""Slovakia scores 110 on Hofstede's masculinity index, Japan 95. Sweden: 5, the lowest of 65 countries. Portugal: 31.

High means achievement and competition, low means cooperation and quality of life.
{U('bulldozer','dataset/hofstede-masculinity/','x','culture')}"""
xm_alt="Bar chart of Hofstede's masculinity index for 65 countries, highest to lowest. Highlighted: Slovakia 110, Japan 95, Portugal 31, Sweden 5. Median 50. Source: Hofstede cultural dimensions, 2010 index values."
th=f"""Christmas in European Portuguese, the way Portugal says it:
Feliz Natal! – Merry Christmas!
o Pai Natal – Santa (Brazil: Papai Noel)
a prenda – the present
a consoada – Christmas Eve dinner
o bolo-rei – the king cake
o presépio – the nativity scene (on Madeira: a lapinha)
a Missa do Galo – Midnight Mass
Boas Festas! – Happy holidays!
Which one is new to you?
{U('papagaio','','threads','xmas')}"""
st_tt="""The levada our studio is named after. PR 23 Levada da Azenha in Caniço: an official trail of 1.3 km, about 20 minutes, past a stone washhouse and the ruins of its water mill, the azenha.

Today's status of Madeira's official trails: Madeira Ativa, link in bio.

#Madeira #MadeiraIsland #Levada #Canico #WaterMill"""
st_yt_t="The levada our studio is named after (PR 23, Madeira) #shorts"
st_yt_d=f"""PR 23 Levada da Azenha, Caniço, Madeira: 1.3 km, about 20 minutes on the official trail board, no entry fee. A stone washhouse, a channel cut into volcanic rock and the ruins of the azenha, the water mill this levada is named after. Filmed on 30 November 2026.

Check today's trail status: {U('ativa','','youtube','pr23')}"""
st_pin_t="PR 23 Levada da Azenha, Madeira: the water-mill levada in 20 minutes"
st_pin_d="A short levada walk in Caniço, Madeira: PR 23 Levada da Azenha, 1.3 km and about 20 minutes on the official trail board, no entry fee, buses 110, 113 and 155 near the start. On the way: a stone washhouse, a channel cut into volcanic rock and the ruins of the azenha, the water mill the trail is named after. Check today's trail status before you go."
pg_ig="""Christmas words, the way Portugal says them.
Feliz Natal, o Pai Natal (Brazil says Papai Noel), a prenda, a consoada, o bolo-rei, o presépio (on Madeira: a lapinha), a Missa do Galo and Boas Festas. Swipe for an example sentence with each.
Which one was new to you?
PapaGaio is a free dictionary and AI coach for European Portuguese. Link in bio.
#EuropeanPortuguese #LearnPortuguese #ptPT #NatalEmPortugal #LivingInPortugal #MadeiraExpats"""
pg_fb=f"""Christmas words, the way Portugal says them.
Feliz Natal, o Pai Natal (Brazil says Papai Noel), a prenda, a consoada, o bolo-rei, o presépio (on Madeira: a lapinha), a Missa do Galo and Boas Festas. Swipe for an example sentence with each.
Which one was new to you?
PapaGaio is a free dictionary and AI coach for European Portuguese.
{U('papagaio','','facebook','xmas')}"""
pg_alt="Ten slides in PapaGaio colours: Christmas words in European Portuguese, each with English and an example sentence: Feliz Natal, o Pai Natal (Brazil: Papai Noel, crossed out), a prenda, a consoada, o bolo-rei, o presépio (on Madeira: a lapinha), a Missa do Galo, Boas Festas. Last slide: PapaGaio, a free European Portuguese dictionary and AI coach."
dy_t="What is dividend yield? Formula and what to watch"
dy_d="Dividend yield = annual dividend per share ÷ share price × 100%: the income return before any price change. A falling price pushes the yield up, so a high yield can be a warning, not a bargain. Investing basics from the AlfaCat glossary. Educational, not investment advice."
dy_l=U('alfacat','glossary/','pinterest','glossary')

N=json.load(open(SMM_ROOT+'/work/b1219/notes.json'))
days=[
 {'date':'2026-12-19','items':[
  {'ch':'TT','title':'Quiz: what is this stone? PR 23 Levada da Azenha (Ativa)','time':'12:00','note':N['19tt'],
   'texts':[T('TikTok',stone_tt),T('YouTube Shorts · title',stone_yt_t),T('YouTube Shorts · description',stone_yt_d),T('Instagram Reels',stone_ig),T('Facebook Reels',stone_fb),T('X video',stone_x),T('Pinterest video · title',stone_pin_t),T('Pinterest video · description',stone_pin_d),T('Pinterest video · link',U('ativa','','pinterest','pr23')),T('Pinterest video · board','Madeira Levada Hikes')],
   'files':[Fv('Видео 9:16 (все площадки)','1219-pr23-stone-quiz.mp4','video')]},
  {'ch':'SC','title':'Snapchat: quiz «what is this stone?» (Ativa)','time':'13:00','note':N['19sc'],'texts':[T('Snapchat',stone_sc)],'files':[Fv('Видео 9:16','1219-pr23-stone-quiz.mp4','video')]},
  {'ch':'IG','title':'Reel r05 — Madeiran words from English (Ativa)','time':'19:00','note':N['19ig'],'texts':[T('Instagram',r05_ig),T('Facebook',r05_fb),T('Alt text',r05_alt)],
   'files':[Fv('Reel (без звука)','1219-r05-words-reel.mp4','video'),Fv('Обложка Reel','1219-r05-words-cover.png','img')]},
  {'ch':'PIN','title':'MIUT 2026: five races, winning times (Ativa)','time':'21:00','note':N['19pin1'],'texts':[T('Title',miut_t),T('Description',miut_d),T('Link',miut_l),T('Board','Madeira Trail Running')],'files':[Fv('Пин (готов)','1219-pin-miut-races.png','img')]},
  {'ch':'PIN','title':'What is beta in stocks? (AlfaCat glossary)','time':'21:30','note':N['19pin2'],'texts':[T('Title',beta_t),T('Description',beta_d),T('Link',beta_l),T('Board','Investing Basics & Market Charts')],'files':[Fv('Пин (готов)','1219-pin-alfacat-beta.png','img')]},
 ]},
 {'date':'2026-12-20','items':[
  {'ch':'ADM','title':'Утро 20.12: статус PR 9 и PR 8','time':'09:00','note':N['20adm'],'texts':[],'files':[]},
  {'ch':'TT','title':'Guess the levada — PR 9 (TikTok, Shorts)','time':'18:00','note':N['20tt'],
   'texts':[T('TikTok',pr9_tt),T('YouTube Shorts · title',pr9_yt_t),T('YouTube Shorts · description',pr9_yt_d),T('Backup · TikTok',bk_tt),T('Backup · Shorts title',bk_yt_t),T('Backup · Shorts description',bk_yt_d),T('Backup · Instagram Reels',bk_ig),T('Backup · Facebook Reels',bk_fb)],
   'files':[Fv('Основное видео: PR 9','1220-guess-pr9.mp4','video'),Fv('Запасное видео: квиз «climbs highest»','1220-backup-quiz-trail-highest.mp4','video')]},
  {'ch':'IG','title':'Reel: Guess the levada — PR 9 (Ativa)','time':'19:00','note':N['20ig'],'texts':[T('Instagram',pr9_ig),T('Facebook',pr9_fb)],'files':[Fv('Reel','1220-guess-pr9.mp4','video')]},
  {'ch':'PIN','title':'PR 8 Ponta de São Lourenço: distance, time, profile (Ativa)','time':'21:00','note':N['20pin'],'texts':[T('Title',pr8_t),T('Description',pr8_d),T('Link',pr8_l),T('Board','Madeira Levada Hikes')],'files':[Fv('Пин 1080×1620','1220-pin-pr8-sao-lourenco.png','img')]},
 ]},
 {'date':'2026-12-21','items':[
  {'ch':'ADM','title':'Утро 21.12: проверки перед публикацией','time':'09:00','note':N['21adm'],'texts':[],'files':[]},
  {'ch':'TG','title':'Week 52 — This week on Madeira (21–27 Dec)','time':'утро','note':N['21tg'],'texts':[T('Telegram @madeira_ativa',tg)],'files':[]},
  {'ch':'DC','title':'#trail-conditions — снимок статуса 21.12','time':'утро','note':N['21dc'],'texts':[T('Discord',dc)],'files':[]},
  {'ch':'X','title':'Masculinity: Sweden 5, Slovakia 110, Japan 95 (BullDozer Stats)','time':'14:00','note':N['21x'],'texts':[T('X',xm),T('Alt text',xm_alt)],'files':[Fv('X картинка 1200×675','1221-x-masculinity.png','img')]},
  {'ch':'TH','title':'Threads: Christmas words in pt-PT (PapaGaio)','time':'15:00','note':N['21th'],'texts':[T('Threads',th)],'files':[]},
  {'ch':'TT','title':'PR 23: the levada our studio is named after (Ativa)','time':'18:00','note':N['21tt'],
   'texts':[T('TikTok',st_tt),T('YouTube Shorts · title',st_yt_t),T('YouTube Shorts · description',st_yt_d),T('Pinterest video · title',st_pin_t),T('Pinterest video · description',st_pin_d),T('Pinterest video · link',U('ativa','','pinterest','pr23')),T('Pinterest video · board','Madeira Levada Hikes')],
   'files':[Fv('Видео 9:16 с голосом','1221-pr23-story.mp4','video')]},
  {'ch':'IG','title':'Carousel: PapaGaio — Christmas words in pt-PT','time':'19:00','note':N['21ig'],'texts':[T('Instagram',pg_ig),T('Facebook',pg_fb),T('Alt text',pg_alt)],
   'files':[Fv(f'Instagram · слайд {i}',f'1221-pg-xmas-{i:02d}-ig.png','img') for i in range(1,11)]+[Fv(f'Facebook · слайд {i}',f'1221-pg-xmas-{i:02d}-fb.png','img') for i in range(1,11)]},
  {'ch':'PIN','title':'What is dividend yield? (AlfaCat glossary)','time':'21:00','note':N['21pin'],'texts':[T('Title',dy_t),T('Description',dy_d),T('Link',dy_l),T('Board','Investing Basics & Market Charts')],'files':[Fv('Пин 1080×1620','1221-pin-alfacat-dividend-yield.png','img')]},
 ]},
]
issues=N['issues']
out={'days':days,'issues':issues}
json.dump(out,open(SMM_ROOT+'/work/b1219/result.json','w'),ensure_ascii=False,indent=1)

# ---- checks ----
import os
def xlen(s): return len(re.sub(r'https?://\S+','x'*23,s))
bad=[]
for d in days:
    for it in d['items']:
        for t in it['texts']:
            s=t['text']; L=t['label']
            if 'Funchal' in s or 'funchal' in s.lower(): bad.append(('FUNCHAL',d['date'],L))
            if re.search(r'\bETF|crypto|currenc',s,re.I): bad.append(('ALFA',d['date'],L))
            if 'Bulldozer' in s and 'BullDozer' not in s: bad.append(('BD',L))
            hs=len(re.findall(r'(?<!\w)#\w+',s))
            ig_tt=L in ('Instagram','TikTok','Instagram Reels','Backup · TikTok','Backup · Instagram Reels')
            if ig_tt and not (4<=hs<=7): bad.append(('HASH',d['date'],L,hs))
            if not ig_tt and hs>3: bad.append(('HASH>3',d['date'],L,hs))
            if L in ('X','X video'): 
                n=xlen(s); print('X',d['date'],L,n); 
                if n>280: bad.append(('XLEN',n))
            if L=='Threads': print('TH',len(s)); 
            if 'title' in L.lower() and ('YouTube' in L or 'Shorts' in L) and len(s)>100: bad.append(('YTT',L))
            if L in ('Title',) or 'Pinterest video · title' in L: 
                if len(s)>100: bad.append(('PINT',L,len(s)))
            if L in ('Description','Pinterest video · description') and len(s)>500: bad.append(('PIND',L,len(s)))
            if ('Instagram' in L) and 'http' in s: bad.append(('IGLINK',L))
            if 'Instagram' in L and 'Link in bio' not in s and 'link in bio' not in s: bad.append(('IGBIO',d['date'],L))
            for url in re.findall(r'https://azenha\.ai/\S+',s):
                if 'utm_source=' not in url: bad.append(('UTM',url))
            if L=='Telegram @madeira_ativa': print('TG',len(s))
        for f in it['files']:
            p=SMM_ROOT+'/program/'+f['path']
            if not os.path.exists(p): bad.append(('MISSING',p))
            elif os.path.getsize(p)>14e6: bad.append(('BIG',p))
print('BAD',bad)
