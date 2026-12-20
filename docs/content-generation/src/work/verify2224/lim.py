import re,unicodedata
def xw(t):
    t2=re.sub(r'https?://\S+','U'*23,t)
    n=0
    for ch in t2:
        o=ord(ch)
        n+= 1 if (o<=0x10FF or 0x2000<=o<=0x200D or 0x2010<=o<=0x201F or 0x2032<=o<=0x2037) else 2
    return n
T={
'x_r06':"1419.\n\nSix centuries of an island that never sat still: clearing a vertical island, sugar cane, wine carried on shoulders, travel without wheels, bananas on the terraces. Madeira's story in Madeira Ativa:\nhttps://azenha.ai/ativa/madeira_history?utm_source=x&utm_medium=social&utm_campaign=history",
'x_noite':"Tonight is the last Noite do Mercado before Christmas: Mercado dos Lavradores, from 20:00, free entry.\n\nChristmas on the island runs until 10 January. Every date in one calendar:\nhttps://azenha.ai/ativa/events?utm_source=x&utm_medium=social&utm_campaign=xmas",
}
for k,v in T.items(): print(k,xw(v))
th="Last Noite do Mercado before Christmas is tonight: Mercado dos Lavradores, from 20:00, free entry.\n\nGo early, it fills up fast. And if you miss it, Christmas on the island runs until 10 January. All the dates:\nhttps://azenha.ai/ativa/events?utm_source=threads&utm_medium=social&utm_campaign=xmas"
print('threads',len(th))
P=["Madeira history in one short, from 1419: clearing a vertical island, the sugar cane era, wine carried on shoulders, travel without wheels and bananas on the terraces. The full timeline of the island is in Madeira Ativa, the free app for trails, events and island life.",
"RSI is a momentum oscillator on a 0–100 scale. Above 70 is often called overbought, below 30 oversold, 30–70 neutral. A tendency, not a signal. Investing basics from the AlfaCat glossary. Educational, not investment advice.",
"Four extremes among the 63 countries of World Values Survey wave 7: most secular Czechia (0.57), most self-expression Germany (0.68), most traditional and most survival-oriented Egypt. Indices 0–1, Welzel's secular and emancipative values. Explore every country in BullDozer Stats.",
"Azenha is an old Portuguese word for a water mill, from the Arabic as-sāniya. On Madeira it names PR 23 Levada da Azenha in Caniço, a short official levada walk past the ruins of its mill. Check today’s trail status in Madeira Ativa before you go.",
"Countries most similar to Portugal across 168 shared indicators, by global percentiles: Italy 78%, Spain 78%, Uruguay 76%, Czechia 76%, Lithuania 75%. Every country profile in BullDozer Stats shows its latest value and world rank on each indicator, with the source.",
"A drawdown is the peak-to-trough fall of a portfolio or a stock, in percent. Max drawdown is the worst such fall over a period. A 50% fall needs a 100% gain to get back to the peak. Investing basics from the AlfaCat glossary. Educational, not investment advice.",
"Five European Portuguese words for 24 December: a consoada (Christmas Eve dinner), o bacalhau (salt cod), o Pai Natal (Father Christmas, not Papai Noel), a Missa do Galo (Midnight Mass) and Feliz Natal! or Boas Festas! Learn the Portugal way with PapaGaio.",
"Market cap = share price × shares outstanding: the market's price tag for the whole company. It is not revenue, profit or the price of one share. Investing basics from the AlfaCat glossary. Educational, not investment advice."]
print('pin desc',[len(p) for p in P])
titles=["History of Madeira since 1419: six centuries in 9 seconds","What is RSI? The relative strength index in one picture","Most secular, most traditional: the extremes of the World Values Survey","What does “azenha” mean? The water-mill word behind a Madeira levada","Which countries are most like Portugal? Statistical twins","What is a drawdown? Max drawdown explained","Christmas Eve in Portugal in 5 words: European Portuguese","What is market cap? Market capitalisation explained","Madeira since 1419 in 9 seconds #shorts","What does “azenha” mean? A Madeira word in 10 seconds #shorts","Christmas Eve in Portugal in 5 words 🎄 European Portuguese #shorts","Sport and nature on Madeira: trails, trail running, sea and sky"]
print('titles',[len(t) for t in titles])
