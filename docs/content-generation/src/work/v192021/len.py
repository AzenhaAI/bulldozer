import re,sys
def xw(t):
    urls=re.findall(r'https?://\S+',t); s=re.sub(r'https?://\S+','',t)
    n=0
    for ch in s:
        o=ord(ch)
        n+= 1 if (o<=0x10FF or 0x2000<=o<=0x200D or 0x2010<=o<=0x201F or 0x2032<=o<=0x2037) else 2
    return n+23*len(urls)
X1="""What is this stone doing on a Madeira trail? Four clues, then the answer.

PR 23 Levada da Azenha, Caniço: 1.3 km, about 20 minutes.
https://azenha.ai/ativa/?utm_source=x&utm_medium=social&utm_campaign=pr23"""
X2="""Slovakia scores 110 on Hofstede's masculinity index, Japan 95. Sweden: 5, the lowest of 65 countries. Portugal: 31.

High means achievement and competition, low means cooperation and quality of life.
https://azenha.ai/bulldozer/dataset/hofstede-masculinity/?utm_source=x&utm_medium=social&utm_campaign=culture"""
TH="""Christmas in European Portuguese, the way Portugal says it:
Feliz Natal! – Merry Christmas!
o Pai Natal – Santa (Brazil: Papai Noel)
a prenda – the present
a consoada – Christmas Eve dinner
o bolo-rei – the king cake
o presépio – the nativity scene (on Madeira: a lapinha)
a Missa do Galo – Midnight Mass
Boas Festas! – Happy holidays!
Which one is new to you?
https://azenha.ai/papagaio/?utm_source=threads&utm_medium=social&utm_campaign=xmas"""
print(xw(X1),xw(X2),len(TH))
for s in ["What is this stone on a Madeira levada? PR 23 Levada da Azenha quiz","MIUT 2026 results: five races from 17 km to 110 km, winning times","What is beta in stocks? Volatility vs the market, explained","PR8 Ponta de São Lourenço hike, Madeira: distance, time, profile","PR 23 Levada da Azenha, Madeira: the water-mill levada in 20 minutes","What is dividend yield? Formula and what to watch"]: print(len(s))
