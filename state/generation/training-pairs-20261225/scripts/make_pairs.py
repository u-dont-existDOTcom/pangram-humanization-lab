# the AI side of the pairs and the claim check.  python3 make_pairs.py OUT.jsonl N METHOD WRITER CHECKER [threads]
#   METHOD direct = rewrite in one step; facts = list the claims, then write from the list only. It goes on where it stopped.
import concurrent.futures as cf, json, os, re, sys, threading, ai
R="""Keep every fact, number, name, date, condition, reason, opinion and piece of advice, each with its own degree of certainty. Keep who is speaking (I, we) and who is addressed (you). Add nothing of your own: no fact, example, advice, comment or closing summary; when the content is used up, stop. Use {sp} spelling. About {n} words, in paragraphs separated by an empty line. No title, headings, lists or comments. Reply with the text only."""
DIRECT="""Write the text below anew in your own words, the way you normally write for a reader. Don't reuse its phrases or follow its sentences one by one. """+R+"""

TEXT
{t}"""
FACTS="""List every claim in the text below: facts, numbers, names, dates, conditions, reasons, opinions, advice, requests. One short line each, starting with "- ", in plain neutral words, not the text's own phrases. Split sentences that hold several claims. Keep exact names, numbers and quoted words. Keep how certain each claim is. Say who speaks (I, we) and who is addressed (you) where the text does. Leave nothing out and add nothing. Reply with the list only.

TEXT
{t}"""
WRITE="""Write a text for a reader from the list below, the way you normally write. """+R+"""

LIST
{t}"""
CHECK="""Compare two texts, A and B, claim by claim. A claim is any fact, number, name, date, condition, reason, opinion, advice or degree of certainty. Wording, order, tone and style don't matter, and neither do greetings, links or photo mentions.
Reply with JSON only: {{"missing":[claims in A that B lacks],"added":[claims in B that A lacks],"changed":[claims both have but that say something different, with both versions]}}. Short lines; empty lists where there is nothing. List only real differences in what is said.

A
{a}

B
{b}"""
def british(t): return len(re.findall(r'(?i)\b\w+(?:isation|ise|ised|ising|our|oured|ours|tre)\b|\bwhilst\b|\bprogramme',t))>len(re.findall(r'(?i)\b\w+(?:ization|ize|ized|izing|or|ored)\b',t))*.25
def copied(a,h,n=6):
    x,y=a.lower().split(),h.lower().split(); g={tuple(y[i:i+n]) for i in range(len(y)-n+1)}; m=[0]*len(x)
    for i in range(len(x)-n+1):
        if tuple(x[i:i+n]) in g: m[i:i+n]=[1]*n
    return round(sum(m)/max(1,len(x)),3)
def straight(t): return re.sub('[\u2018\u2019]',"'",re.sub('[\u201c\u201d]','"',t))
def check(c,a,b):
    t,f,_=ai.ask(c,CHECK.format(a=a,b=b),'low',4000,True)
    try: j=json.loads(t); return {k:[str(x) if not isinstance(x,dict) else ' / '.join(map(str,x.values())) for x in j.get(k,[])] for k in ('missing','added','changed')}
    except Exception: return None
def make(r,method,writer,checker):
    h=r['text']; k=dict(n=r['words'],sp='British' if british(h) else 'American')
    if method=='facts':
        f,_,_=ai.ask(writer,FACTS.format(t=h),'none',3000); a,fin,_=ai.ask(writer,WRITE.format(t=f,**k),'none',2500)
    else: f=''; a,fin,_=ai.ask(writer,DIRECT.format(t=h,**k),'none',2500)
    return dict(id=r['id'],kind=r['kind'],source=r['source'],words=r['words'],method=method,writer=writer,facts=f,ai=a,finish=fin,ratio=round(len(a.split())/r['words'],2),copied=copied(straight(a),h),check=check(checker,h,a) if checker!='-' else None)
if __name__=='__main__':
    out,n,method,writer,checker=sys.argv[1],int(sys.argv[2]),*sys.argv[3:6]; th=int(sys.argv[6]) if len(sys.argv)>6 else 8
    T=[json.loads(l) for l in open(os.environ.get('TEXTS','chosen.jsonl'))][:n]; done={json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set(); L=threading.Lock(); bad=[0]
    def one(r):
        if r['id'] in done or bad[0]>=8: return
        try: p=make(r,method,writer,checker)
        except SystemExit: bad[0]=99; return
        except Exception as e: bad[0]+=1; print('failed',repr(e)[:300],flush=True); return
        with L: open(out,'a').write(json.dumps(p,ensure_ascii=False)+'\n')
    with cf.ThreadPoolExecutor(th) as ex: list(ex.map(one,T))
    P=[json.loads(l) for l in open(out)]; c=[p for p in P if p['check']]; z=lambda p:sum(map(len,p['check'].values()))
    print(out,len(P),'spent so far $%.3f'%ai.spent(),'length',sorted(p['ratio'] for p in P)[len(P)//10::max(1,len(P)//5)],'copied',sorted(p['copied'] for p in P)[len(P)//10::max(1,len(P)//5)])
    if c: print('  no difference',sum(z(p)==0 for p in c),'one',sum(z(p)==1 for p in c),'two',sum(z(p)==2 for p in c),'more',sum(z(p)>2 for p in c),'| missing',sum(len(p['check']['missing']) for p in c),'added',sum(len(p['check']['added']) for p in c),'changed',sum(len(p['check']['changed']) for p in c))
