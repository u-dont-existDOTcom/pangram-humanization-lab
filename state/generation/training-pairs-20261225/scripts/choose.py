# picks the human texts for the pairs: whole posts, no doubles, none near the four test texts, first the ones that speak to a reader or in the first person
import collections, glob, hashlib, json, random, re, sys
WANT=int(sys.argv[1]) if len(sys.argv)>1 else 7000
R=[json.loads(l) for f in sorted(glob.glob('texts/*.jsonl')) for l in open(f)]; st=collections.Counter(read=len(R))
Y=re.compile(r"\b(you|your|yours|you're|you'll|you've|you'd|yourself)\b",re.I); I=re.compile(r"\b(I|I'm|I've|I'd|I'll|my|me|myself)\b"); W=re.compile(r"\b(we|our|us|we're|we've|we'll)\b",re.I)
NEAR=re.compile(r"(?i)headphone|earbud|\bporto\b|lisbon|portugal|(electric(ity)?|energy|utility) bills?\b|(too many|fewer|pointless|back-to-back|cancel(led)?) meetings")
JUNK=re.compile(r"(?i)(^|\n)(register (now|here)|book (now|your place)|apply (now|here)|this blog post is (a|the) (transcript|copy)|\[?transcript)|cookies? (policy|settings)|javascript|lorem ipsum|£\d+k? (salary|per annum)|closing date")
def straight(t): return re.sub(r'[\u2018\u2019\u02bc]',"'",re.sub(r'[\u201c\u201d]','"',t)).replace('\u00a0',' ').replace('\u2026','...').replace('\u200b','')
seen=set(); K=[]
for r in R:
    t=straight(r['text']).strip()
    if r['kind']=='travel':   # photo captions between the paragraphs go
        t='\n\n'.join(p for p in t.split('\n\n') if p[-1:] in '.!?"\'):' or len(p.split())>=25)
    n=len(t.split())
    if n<280: st['too short without captions']+=1; continue
    key=re.sub(r'\W+',' ',t.lower())[:200]
    if key in seen: st['double']+=1; continue
    seen.add(key)
    if NEAR.search(t) or NEAR.search(r['title']): st['near a test text']+=1; continue
    if JUNK.search(t): st['notice or advert']+=1; continue
    if sum(c.isdigit() for c in t)/len(t)>.03: st['mostly figures']+=1; continue
    if len(re.findall(r'https?://|www\.|@\w',t))>2: st['links']+=1; continue
    P=t.split('\n\n')
    if sum(p[-1:] in '.!?"\')' for p in P)/len(P)<.6: st['not running text']+=1; continue
    if sum(p[-1:] not in '.!?"\'):' or len(p.split())<6 for p in P)>2: st['bullet fragments']+=1; continue
    y,i,w=len(Y.findall(t))/n,len(I.findall(t))/n,len(W.findall(t))/n
    r.update(text=t,words=n,you=round(y,4),i=round(i,4),we=round(w,4),id=hashlib.sha256(r['url'].encode()).hexdigest()[:12]); K.append(r)
r0=random.Random(20261225); r0.shuffle(K)
rank=lambda r:0 if r['kind']=='travel' or r['you']>=.012 or r['i']>=.01 else 1 if r['kind'] in ('advice','opinion') else 2
K.sort(key=rank); cap=collections.Counter(); out=[]
for r in K:
    if len(out)>=WANT: break
    if cap[r['source']]>=700: st['source full']+=1; continue
    cap[r['source']]+=1; out.append(r)
open('chosen.jsonl','w').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in out))
print(dict(st)); print('chosen',len(out),'words',sum(r['words'] for r in out),dict(collections.Counter(r['kind'] for r in out)),'speaks to a reader or as I',sum(rank(r)==0 for r in out)); print(cap.most_common())
