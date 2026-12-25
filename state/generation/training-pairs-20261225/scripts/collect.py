# Human side of the training pairs: whole texts written before 30 November 2022 under licences that allow commercial use.
# One line a text in texts/<source>.jsonl: url, date, title, author, licence, kind, text. Says it is a program, keeps each site's waiting time, sends no personal details.
# usage: python3 collect.py [source ...]     (it goes on where it stopped)
import concurrent.futures as cf, html, json, os, re, sys, time, urllib.parse, urllib.request
os.makedirs('texts',exist_ok=True); os.makedirs('state',exist_ok=True)
UA={'User-Agent':'corpus-fetch/1.0'}; END='2022-11-30T00:00:00'
OGL='Open Government Licence v3.0'; PD='public domain, United States government work (17 USC 105)'
def get(u,tries=3):
    for i in range(tries):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60); return r.read(9000000).decode('utf-8','ignore'),r.headers
        except urllib.error.HTTPError as e:
            if e.code in (400,401,403,404,410): return None,{}
            time.sleep(20*(i+1))
        except Exception: time.sleep(15*(i+1))
    return None,{}
STOP=re.compile(r"(?i)(sign up|subscribe|follow us|follow .{1,40} on twitter|@\w+ on twitter|read more:|related (posts|articles|stories)|leave a comment|share this|email alerts|this post (was|is) (originally|also)|originally (published|appeared)|republished|photo (by|credit)|image (by|credit)|all rights reserved|https?://\S+$)")
def clean(h):
    """paragraphs of running text; headings, captions, quotes set apart, tables and boilerplate go. Returns text, share of words in lists, share in block quotes."""
    h=re.sub(r'(?is)<(script|style|figure|figcaption|table|aside|form|iframe|noscript|svg|button|nav)\b.*?</\1>',' ',h); w=lambda t:len(t.split())
    T=lambda t:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',re.sub(r'(?i)<br[^>]*>',' ',t)))).strip()
    q=sum(w(T(x)) for x in re.findall(r'(?is)<blockquote.*?</blockquote>',h)); h=re.sub(r'(?is)<blockquote.*?</blockquote>',' ',h)
    P=[]; li=0
    for tag,x in re.findall(r'(?is)<(p|li)\b[^>]*>(.*?)</\1>',h):
        t=T(x)
        if tag.lower()=='li': li+=w(t); P.append(t)
        elif w(t)>3 and not (STOP.search(t) and w(t)<45): P.append(t)
    t='\n\n'.join(p for p in P if p); n=max(1,w(t)); return t,li/n,q/n
def ok(t,li,q): n=len(t.split()); return 300<=n<=900 and li<.25 and q<.2 and t.count('\n\n')>=3 and sum(ord(c)>0x2fff or 0x370<=ord(c)<0x1e00 for c in t)<20
def bad(raw): return re.search(r'(?i)(originally (published|appeared)|republished (here|with|from|by)|guest post by .{0,60}(university|ltd|inc)|translated by|cross-?posted)',raw)
class Out:
    def __init__(s,k):
        s.f='texts/%s.jsonl'%k; s.seen=set()
        if os.path.exists(s.f): s.seen={json.loads(l)['url'] for l in open(s.f)}
    def add(s,**d):
        if d['url'] in s.seen: return
        s.seen.add(d['url']); open(s.f,'a').write(json.dumps(d,ensure_ascii=False)+'\n')
def log(*a): print(time.strftime('%H:%M:%S',time.gmtime()),*a,flush=True)
def wp(k,base,lic,kind,delay,want,extra='',step=1):
    """a WordPress site's own feed, 100 posts a page; step>1 spreads the pages over the years"""
    o=Out(k); st='state/%s.json'%k; done=set(json.load(open(st))) if os.path.exists(st) else set(); page=1; read=0
    while len(o.seen)<want:
        if page not in done:
            t,H=get(base+'/wp-json/wp/v2/posts?per_page=100&page=%d&before=%s&_embed=author%s'%(page,END,extra)); time.sleep(delay)
            if not t: break
            try: J=json.loads(t)
            except Exception: break
            for p in J:
                read+=1; raw=p['content']['rendered']; x,li,q=clean(raw)
                if not ok(x,li,q) or bad(raw): continue
                a=(p.get('_embedded',{}).get('author') or [{}])[0].get('name',''); o.add(url=p['link'],date=p['date'][:10],title=html.unescape(re.sub('<[^>]+>','',p['title']['rendered'])),author=a,licence=lic,kind=kind,source=k,text=x)
            done.add(page); json.dump(sorted(done),open(st,'w'))
            total=int(H.get('X-WP-TotalPages') or 1)
            if page+step>total: break
        page+=step
    log(k,'kept',len(o.seen),'read now',read)
def pages(k,urls,lic,kind,delay,want,body=None):
    """single pages from a list of addresses; the date must stand on the page"""
    o=Out(k); st='state/%s.json'%k; done=set(json.load(open(st))) if os.path.exists(st) else set(); n=0
    for u in urls:
        if len(o.seen)>=want: break
        if u in done: continue
        t,_=get(u); time.sleep(delay); done.add(u); n+=1
        if n%20==0: json.dump(sorted(done),open(st,'w'))
        if not t: continue
        d=re.search(r'(?:article:published_time|datePublished|dcterms\.created|DC\.date|"datePublished")"?\s*(?:content=|:)\s*"(\d{4}-\d\d-\d\d)',t) or re.search(r'<time[^>]*datetime="(\d{4}-\d\d-\d\d)',t)
        if not d:
            m=re.search(r'Last updated:\s*</?[^>]*>?\s*([A-Z][a-z]+ \d{1,2}, \d{4})',t) or re.search(r'Last updated:\s*([A-Z][a-z]+ \d{1,2}, \d{4})',t)
            try: day=time.strftime('%Y-%m-%d',time.strptime(m.group(1),'%B %d, %Y')) if m else None
            except Exception: day=None
        else: day=d.group(1)
        if not day or day>=END[:10]: continue
        if body:
            m=re.search(body,t); t2=t[m.start():] if m else t
        else: t2=t
        t2=re.split(r'(?i)<footer|id="comments"|class="[^"]*related',t2)[0]; x,li,q=clean(t2)
        if not ok(x,li,q) or bad(t2): continue
        ti=re.search(r'(?is)<title>(.*?)</title>',t); o.add(url=u,date=day,title=html.unescape(ti.group(1)).strip() if ti else '',author='',licence=lic,kind=kind,source=k,text=x)
    json.dump(sorted(done),open(st,'w')); log(k,'kept',len(o.seen),'read now',n)
def sitemap(u,pat,delay=2):
    t,_=get(u); time.sleep(delay); L=re.findall(r'<loc>\s*([^<\s]+)',t or ''); return [html.unescape(x) for x in L if re.search(pat,x)]
def spread(L,n):
    import random; r=random.Random(20261225); L=sorted(set(L)); r.shuffle(L); return L[:n]
UK={'insidegovuk':'explainer','userresearch':'advice','civilservice':'opinion','services':'advice','designnotes':'opinion','technology':'explainer','naturalengland':'report','environmentagency':'report','ukhsa':'explainer','despatch':'advice','history':'explainer','openpolicy':'opinion','socialcare':'opinion','dataingovernment':'explainer','marinedevelopments':'report','educationinspection':'opinion','companieshouse':'advice','insidehmcts':'report','quarterly':'opinion','dwpdigital':'opinion','defradigital':'opinion','publicpolicydesign':'opinion','accessibility':'advice','movingon':'advice','gds':'opinion'}
def uk():
    for h,kind in UK.items(): wp('uk-'+h,'https://%s.blog.gov.uk'%h,OGL,kind,1.5,450)
def gv():
    t,_=get('https://globalvoices.org/wp-json/wp/v2/categories?per_page=100&_fields=id,name,slug,count&orderby=count&order=desc'); time.sleep(10); C=json.loads(t or '[]'); json.dump(C,open('state/gv-categories.json','w'),indent=1)
    ids={c['slug']:c['id'] for c in C}
    for s in ('travel','food'):
        if s in ids: wp('gv-'+s,'https://globalvoices.org','CC BY 3.0, Global Voices','travel' if s=='travel' else 'opinion',10,350,'&categories=%d'%ids[s])
    wp('gv-mixed','https://globalvoices.org','CC BY 3.0, Global Voices','report',10,350,'&after=2012-01-01T00:00:00',step=40)
def cc(): wp('cc','https://creativecommons.org','CC BY 4.0, Creative Commons','opinion',2,300,step=3)
def nara(): wp('nara','https://prologue.blogs.archives.gov',PD,'explainer',2,350)
def cfpb(): pages('cfpb',spread(sitemap('https://www.consumerfinance.gov/sitemap.xml',r'/about-us/blog/[^/]+/$'),900),PD,'advice',2,400)
def ftc(): pages('ftc',spread([u for i in (1,2,3) for u in sitemap('https://consumer.ftc.gov/sitemap.xml?page=%d'%i,r'/consumer-alerts/20(1\d|2[0-2])/',10)] or sitemap('https://consumer.ftc.gov/sitemap.xml',r'/consumer-alerts/20(1\d|2[0-2])/',10),700),PD,'advice',10,350)
def nps():
    L=[u for i in range(1,6) for u in sitemap('https://www.nps.gov/sitemap/sitemap%d.xml'%i,r'nps\.gov/(tripideas|articles)/',5)]; T=[u for u in L if '/tripideas/' in u]; log('nps addresses',len(L),'trip ideas',len(T))
    pages('nps',spread(T,700)+spread([u for u in L if '/articles/' in u],900),PD,'travel',5,500)
def eff():
    st='state/eff-list.json'; L=json.load(open(st)) if os.path.exists(st) else []
    for p in range(60,460,8):
        if len(L)>=450: break
        t,_=get('https://www.eff.org/updates?page=%d'%p); time.sleep(30); L+=['https://www.eff.org'+x for x in dict.fromkeys(re.findall(r'href="(/deeplinks/20(?:0\d|1\d|2[0-2])/\d\d/[^"#?]+)"',t or ''))]; L=list(dict.fromkeys(L)); json.dump(L,open(st,'w'))
    pages('eff',spread(L,450),'CC BY 4.0, Electronic Frontier Foundation','opinion',30,280,r'node__content|field--name-body')
JOBS=dict(uk=uk,gv=gv,cc=cc,nara=nara,cfpb=cfpb,ftc=ftc,nps=nps,eff=eff)
if __name__=='__main__':
    J=sys.argv[1:] or list(JOBS)
    def run(k):
        try: JOBS[k]()
        except Exception as e: log(k,'STOPPED',repr(e)[:200])
    with cf.ThreadPoolExecutor(len(J)) as ex: list(ex.map(run,J))
    log('DONE')
