import re,json,sys
src=open('build.py').read().split("html = open('page.tpl.html')")[0]
def run(extra):
    s=src
    if extra:
        ic=json.load(open('../viz/icons.json'))
        for k,f in(('snapchat.com','snapchat'),('bsky.app','bluesky')):
            p=re.search(r'<path d="[^"]+"/>',open(f'../work/si_{f}.svg').read()).group(0)
            ic[f'https://{k}/x']=f'<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="currentColor">{p}</svg>'
        json.dump(ic,open('../work/icons13.json','w'));s=s.replace("../viz/icons.json","../work/icons13.json")
        s=s.replace(" ('x.com','X'"," ('snapchat','Snapchat','@azenha.ai','https://www.snapchat.com/@azenha.ai','watch','Spotlight clips: the island, a parrot and a cat in a few seconds.'),\n ('x.com','X'")
        s=s.replace(" ('threads','Threads'"," ('bsky','Bluesky','@azenha.ai','https://bsky.app/profile/azenha.ai','read','One chart at a time, with the numbers and the source.'),\n ('threads','Threads'")
        s=s.replace('eleven paddles','thirteen paddles')
    g={};exec(s,g);return g
live=open('../work/social_src.html').read()
rel=lambda t:t.replace('<a class="card" href=','<a rel="me noopener" class="card" href=').replace('<a href="https','<a rel="me noopener" href="https')
a=run(False);b=run(True);out=live
for k in('wheel','groups','foot'):
    o=rel(a[k]);n=rel(b[k]);print(k,out.count(o));assert out.count(o)==1;out=out.replace(o,n)
out=out.replace('eleven channels','thirteen channels').replace('TikTok, Instagram, YouTube, Facebook, X, Threads,','TikTok, Instagram, YouTube, Facebook, Snapchat, X, Bluesky, Threads,')
print(out.count('eleven'),out.count('snapchat.com'),out.count('bsky.app'),len(out)-len(live));open('../work/social_new.html','w').write(out)
