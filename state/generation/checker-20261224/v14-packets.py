"""Version 14, step 2: one packet a text for the judge: the source and eight whole-text versions in random order, all with numbered sentences.
usage: v14-packets.py   (reads v13-real.json and v14-real.json, the laptop's v13-h.json and v14-h.json)"""
import json,re,random,hashlib
AB=r'(?<!\bal)(?<!\bvs)(?<!\bDr)(?<!\bSt)(?<!\be\.g)(?<!\bi\.e)(?<!\bNo)(?<!\bapprox)'
def sents(text):
    out=[]
    for p in [x.strip() for x in text.strip().split('\n') if x.strip()]:
        pos=0; seg=[]
        for m in re.finditer(AB+r'[.?!]["”\')]*\s+(?=["“\'(]?[A-Z0-9])',p): seg.append(p[pos:m.end()].strip()); pos=m.end()
        seg.append(p[pos:].strip())
        out+=[(s,j==0) for j,s in enumerate(x for x in seg if x)]
    return out
KEYS=('K2b','K5a','K7b','K10b')
HEAD="""This is an isolated test prompt. Do not load saved instructions, memory or repositories. Don't search the web; everything you need is below.

You are a careful, strict judge of meaning. Below is one text, the ORIGINAL, with its sentences numbered S1, S2 and so on. After it come eight rewrites of the whole text, A to H, each with its own sentences numbered. A rewrite may split, join and move sentences. Wording, order, tone and contractions may differ freely. Meaning may not.

For each rewrite, find every place where a careful reader would come away believing something other than what the original says. There are four kinds:
- changed: a claim of the original that says something else now: who, what, how much, how many, how sure, why, when, under what condition, what belongs to what. Small words count: "most" isn't "every", "may" isn't "will", "can" isn't "must", and "only", "even", "also", "still" or "at first" can carry a claim.
- lost: a claim of the original that is nowhere in the rewrite.
- added: a claim the original doesn't make, however likely it is.
- broken: a sentence that is garbled, or can't be understood as it stands.
A name or noun put in place of a pronoun isn't added if the original makes clear what it stands for. Saying the same thing twice isn't a problem.

Work through each rewrite sentence by sentence against the original, then through the original sentence by sentence against the rewrite to find what is lost. Do this fully for all eight; don't sample, and don't stop early for a rewrite that looks good or bad. Be as strict with the last as with the first.

Answer in a single code block with nothing before or after it. One line per problem, in this form:
A | changed | A5 | S7 | what the original says | what the rewrite says
The third field is the rewrite's sentence, or - for something lost; the fourth is the original's sentence, or - for something added. Keep the last two fields to a few words each. After each rewrite's problems give one line with their number:
A | total | 6
Give a total line for all eight, also when it is 0.
"""
if __name__=='__main__':
    D=json.load(open('long13.json')); V=dict(json.load(open('v13-real.json'))); V.update(json.load(open('v14-real.json')))
    order={}; P={}
    for k in KEYS:
        seeds=list(range(1,9)); random.SystemRandom().shuffle(seeds); order[k]=dict(zip('ABCDEFGH',seeds))
        b=HEAD+'\n=== ORIGINAL ===\n'+'\n'.join('S%d. %s'%(i+1,s) for i,(s,_) in enumerate(sents(D[k])))+'\n'
        for L,n in order[k].items():
            v=V['W%d-%s'%(n,k)]; assert v['stop']=='word',(k,n)
            b+='\n=== REWRITE %s ===\n'%L+'\n'.join('%s%d. %s'%(L,i+1,s) for i,(s,_) in enumerate(sents(v['text'])))+'\n'
        P['v14-'+k]=b
    json.dump(P,open('v14-judge-packets.json','w'),ensure_ascii=False,indent=1); o=json.dumps(order); open('v14-order.json','w').write(o)
    open('v14-order.sha256','w').write(hashlib.sha256(o.encode()).hexdigest()+'\n'); print({k:len(v.split()) for k,v in P.items()})
