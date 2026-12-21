"""Daily Instagram watch: our account stats + what public Madeira business accounts posted.
Uses the Graph API token stored as a network secret for graph.facebook.com (header injected by the proxy)."""
import json,subprocess,sys,datetime,os,pathlib
OUT=pathlib.Path(os.environ.get('IG_DATA',pathlib.Path(__file__).resolve().parent.parent/'data'/'instagram'))
B='https://graph.facebook.com/v21.0'; ME='17841430302733399'
WATCH=sys.argv[1:] or ['visitmadeira','portosdamadeira','madeira_islands','visit_machico','madeirawonderhikes','portosantoline']
def get(url,params=None):
    cmd=['curl','-sS','-m','25','-G',url,'-H','Authorization: Bearer dummy']
    for k,v in (params or {}).items(): cmd+=['--data-urlencode',f'{k}={v}']
    try: return json.loads(subprocess.run(cmd,capture_output=True,text=True).stdout or '{}')
    except Exception as e: return {'error':str(e)}
out={'date':datetime.date.today().isoformat(),'me':{},'posts':[],'others':[]}
me=get(f'{B}/{ME}',{'fields':'username,followers_count,follows_count,media_count'}); out['me']=me
media=get(f'{B}/{ME}/media',{'fields':'id,media_product_type,timestamp,like_count,comments_count,caption,permalink','limit':'15'}).get('data',[])
for m in media:
    ins=get(f"{B}/{m['id']}/insights",{'metric':'reach,views,saved,shares'}).get('data',[])
    m.update({x['name']:x['values'][0]['value'] for x in ins}); m['caption']=(m.get('caption') or '')[:80]
    out['posts'].append(m)
for u in WATCH:
    r=get(f'{B}/{ME}',{'fields':f'business_discovery.username({u}){{username,followers_count,media_count,media.limit(5){{timestamp,media_product_type,like_count,comments_count,caption,permalink}}}}'})
    bd=r.get('business_discovery')
    if not bd: out['others'].append({'username':u,'error':(r.get('error') or {}).get('message','')[:120]}); continue
    for m in bd.get('media',{}).get('data',[]): m['caption']=(m.get('caption') or '')[:100]
    out['others'].append({'username':u,'followers':bd.get('followers_count'),'media':bd.get('media',{}).get('data',[])})
OUT.mkdir(parents=True,exist_ok=True)
json.dump(out,open(OUT/f"ig_{out['date']}.json",'w'),ensure_ascii=False,indent=1)
print('ME',me.get('followers_count'),'followers')
for p in out['posts'][:8]: print(' ',p['timestamp'][5:16],p.get('media_product_type'),'views',p.get('views'),'reach',p.get('reach'),'likes',p.get('like_count'),'|',p['caption'][:40])
print('OTHERS')
for o in out['others']:
    if 'error' in o: print(' ',o['username'],'-',o['error'][:70]); continue
    print(' ',o['username'],o['followers'])
    for m in o['media'][:3]: print('    ',m['timestamp'][5:16],m.get('media_product_type'),'likes',m.get('like_count'),'com',m.get('comments_count'),'|',m['caption'][:60].replace('\n',' '))
