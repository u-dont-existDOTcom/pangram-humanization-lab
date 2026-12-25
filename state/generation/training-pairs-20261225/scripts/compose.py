# the AI side composed by the AI itself: only the bare points of the human post, in mixed order, and Luna decides on order, framing, opening and ending
import json, random, re, sys, ai, make_pairs as m
M='gpt-6-luna'
P="""Write a {kind} for general readers. Its subject and everything it has to say are in the points below, which are in no particular order. Decide on the opening, the order, the grouping, the emphasis, the transitions and the ending yourself, the way you normally do. Say every point with its numbers, names and conditions. Don't bring in new facts, figures or advice. Use {sp} spelling. About {n} words. Paragraphs only: no title, headings or lists. Reply with the text only.

POINTS
{t}"""
KIND=dict(advice='blog post with advice',opinion='blog post',explainer='blog post that explains something',travel='blog post',report='blog post')
def compose(r,seed=1):
    f,_,_=ai.ask(M,m.FACTS.format(t=r['human']),'none',3000); L=[l.strip() for l in f.split('\n') if l.strip().startswith('-')]; random.Random(seed).shuffle(L)
    a,fin,_=ai.ask(M,P.format(t='\n'.join(L),n=len(r['human'].split()),kind=KIND[r['kind']],sp='British' if m.british(r['human']) else 'American'),'none',2500); return '\n'.join(L),a,fin
if __name__=='__main__':
    C={}
    for f in ('chosen-1.jsonl','chosen.jsonl'):
        for l in open(f): r=json.loads(l); C[r['id']]=r
    K=[dict(json.loads(l)) for l in open('kept-apart.jsonl')]; K=[dict(k,kind=C[k['id']]['kind'],title=C[k['id']]['title']) for k in K]; K=[k for k in K if k['kind'] in ('advice','explainer') and 330<=len(k['human'].split())<=520][:8]; out=[]
    for k in K:
        L,a,fin=compose(k); out.append(dict(id=k['id'],kind=k['kind'],title=k['title'],human=k['human'],points=L,ai=a,finish=fin)); print(k['id'],k['kind'],k['title'][:60],len(k['human'].split()),len(a.split()),'copied',m.copied(m.straight(a),k['human']),fin,flush=True)
    json.dump(out,open('composed.json','w'),ensure_ascii=False,indent=1); print('spent $%.3f'%ai.spent())
