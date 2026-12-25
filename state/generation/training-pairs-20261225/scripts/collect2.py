# two more sources: the consumer-finance blog with its archive, and 18F's blog from its public repository (CC0)
import glob, os, re, subprocess, sys
from collect import *
def cfpb2():
    L=sitemap('https://www.consumerfinance.gov/sitemap.xml',r'/(about-us|archive)/blog/[^/]+/?$'); log('cfpb addresses',len(L)); pages('cfpb',spread(L,1200),PD,'advice',2,450)
def f18():
    if not os.path.isdir('s18f'):
        subprocess.run('git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/18F/18f.gsa.gov s18f && cd s18f && git sparse-checkout set --no-cone /content/posts/ && git checkout -q',shell=True,check=True)
    o=Out('18f'); n=0
    for f in sorted(glob.glob('s18f/content/posts/20*.md')):
        t=open(f,errors='ignore').read(); n+=1; b=os.path.basename(f)[:-3]
        if b[:10]>=END[:10] or 'mobile-app' in b or 'cloud-is-not' in b: continue   # the two used in version 17's prompts stay out
        m=re.match(r'(?s)---\n(.*?)\n---\n(.*)',t)
        if not m: continue
        head,x=m.groups(); ti=re.search(r'(?m)^title:\s*"?(.*?)"?\s*$',head); au=re.findall(r'(?m)^- ([a-z][a-z0-9-]+)$',head.split('tags:')[0])
        x=re.sub(r'(?s)<(figure|blockquote|script|style|table).*?</\1>|\{%.*?%\}|\{:.*?\}|```.*?```',' ',x); x=re.sub(r'!\[[^\]]*\]\([^)]*\)',' ',x); x=re.sub(r'\[([^\]]+)\]\((?:\{\{.*?\}\}|[^()]*(?:\([^)]*\))?[^()]*)\)',r'\1',x); x=re.sub(r'<[^>]+>','',x)
        P=[]; li=0
        for p in re.split(r'\n\s*\n',x):
            p=p.strip()
            if not p or p.startswith(('#','>','|')): continue
            L=re.match(r'([-*+]|\d+\.)\s',p); p=re.sub(r'(?m)^([-*+]|\d+\.)\s+','',p); p=re.sub(r'\s+',' ',html.unescape(re.sub(r'\*\*|__|(?<!\w)[*_]|[*_](?!\w)|`','',p))); k=len(p.split()); li+=k if L else 0
            if L or (k>3 and not (STOP.search(p) and k<45)): P.append(p)
        x='\n\n'.join(P)
        if ok(x,li/max(1,len(x.split())),0): o.add(url='https://github.com/18F/18f.gsa.gov/blob/main/content/posts/%s.md'%b,date=b[:10],title=ti.group(1) if ti else b,author=', '.join(au),licence='CC0 1.0, 18F',kind='opinion',source='18f',text=x)
    log('18f kept',len(o.seen),'of',n)
for k in sys.argv[1:] or ('f18','cfpb2'): globals()[k]()
log('DONE2')
