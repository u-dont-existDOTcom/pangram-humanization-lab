# free: how much of the notes' wording stands in the text they were made from, in what the writers learned from, and in what they get now
import json,re,statistics as st
X='/mnt/hdd/home/joel/claude-train/'
g=lambda t:[tuple(x[i:i+3]) for x in [re.findall(r"[a-z']+",t.lower().replace('’',"'"))] for i in range(len(x)-2)]
def sh(t,s): G=g(t); n=set(g(s)); return sum(x in n for x in G)/max(1,len(G))
w=lambda t:len(t.split())
def show(name,P):
    P=[(n,t) for n,t in P if n and w(t)>150]; 
    A=[sh(' . '.join(n),t) for n,t in P]; B=[sh(t,' . '.join(n)) for n,t in P]; L=[st.mean(w(x) for x in n) for n,t in P]; R=[w(t)/len(n) for n,t in P]
    print('%-30s %5d texts | words a note %.1f | words of text a note %.1f | notes\' wording that stands in the text %.3f (middle %.3f) | text\'s wording that stands in the notes %.3f'%(name,len(P),st.mean(L),st.mean(R),st.mean(A),st.median(A),st.mean(B)))
def load(f):
    L=[json.loads(l) for l in open(f)]; return L
for f in ('run3/job100/notes80.jsonl',): pass
for name,f in (('n22 notes80','job100/notes80.jsonl'),('n23 notes100',X+'run100/out/texts/notes100.jsonl'),('n24 pairs110',X+'run110/out/texts/pairs110.jsonl')):
    L=load(f); k=L[0]; print(name,len(L),{a:(type(b).__name__,str(b)[:70]) for a,b in k.items()})
    tk=next((z for z in ('text','target','t','person','article') if z in k),None)
    if tk and 'notes' in k: show(name,[([str(x) for x in l['notes']],l[tk]) for l in L if l.get('notes')])
N=json.load(open('notes310.json')); M=json.load(open('notes301.json')); D1=json.load(open('checks310.json')); D3=json.load(open('checks303.json'))
show('in use, keywords (303)',[([str(x) for x in M[k.split('|')[1]]['notes']],v['text']) for k,v in D3.items()])
show('in use, fuller (310)',[([str(x) for x in N[k.split('|')[1]]['notes']],v['text']) for k,v in D1.items()])
