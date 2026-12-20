import json,re,sys
d=json.load(open(sys.argv[1]))
def xlen(t):
    t2=re.sub(r'https?://\S+','U'*23,t); n=0
    for ch in t2:
        o=ord(ch); n+= 1 if (o<=0x10FF or 0x2000<=o<=0x200D or 0x2010<=o<=0x201F or 0x2032<=o<=0x2037) else 2
    return n
for day in d['days']:
  for it in day['items']:
    for t in it['texts']:
      L=t['label']; s=t['text']; f=[]
      if 'unchal' in s: f.append('FUNCHAL')
      if re.search(r'\bETF|crypto|forex',s,re.I): f.append('ETF')
      if re.search(r'Bull[dD]ozer(?! Stats)',s) and 'azenha.ai/bulldozer' not in s.replace('BullDozer Stats',''): pass
      for m in re.findall(r'https?://azenha\S+',s):
        if not re.search(r'\?(.*&)?utm_source=\w+&utm_medium=social&utm_campaign=\w+',m): f.append('UTM:'+m)
        src=re.search(r'utm_source=(\w+)',m)
      tags=len(re.findall(r'(?<!\w)#\w+',s))
      ch=it['ch']
      if L in('X','X video'): f.append(f'x={xlen(s)}')
      if 'Threads' in L: f.append(f'th={len(s)}')
      if L in('Title','Pinterest video title','Pinterest video pin: title') and it['ch'] in('PIN','TT'): f.append(f'pt={len(s)}')
      if 'escription' in L and ('Pinterest' in L or ch=='PIN'): f.append(f'pd={len(s)}')
      if ch=='YT' and L=='Title' or 'Shorts' in L and 'title' in L: f.append(f'yt={len(s)}')
      if L=='Post': f.append(f'tg={len(s)}')
      f.append(f'#={tags}')
      if 'Instagram' in L and 'http' in s: f.append('IG-LINK')
      print(day['date'],it['ch'],it['time'],L,' '.join(f))
