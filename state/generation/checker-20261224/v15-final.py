"""Version 15, step 4: the finished texts and the blind second reader's packet. v15-choices.txt holds the judge's lines.
For each text the reader gets X and Y in random order: the finished text, and the same version before the repair, whose faults are known."""
import json,random,secrets,hashlib,importlib.util,sys
s=importlib.util.spec_from_file_location('p','v14-packets.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
s=importlib.util.spec_from_file_location('q','v15-packets.py'); q_=importlib.util.module_from_spec(s); s.loader.exec_module(q_)
D=q_.texts(); K=sys.argv[1]; I={K:json.load(open('v15b-in.json'))[K]}; V=json.load(open('v15-repair-versions-%s.json'%K))
c={a[0].strip():int(a[1]) for a in (l.split('|') for l in open('v15-choices.txt') if '|' in l)}
B=[];P=[];new={};old={}
for k,d in I.items():
    t=''
    for u in d['units']:
        if 'redo' in u:
            sid='%s-%d'%(k,u['redo']+1); n=c[sid]; x=V[sid][n-1][1] if n else d['S'][u['redo']][0]
            P.append(dict(id=sid,src=d['S'][u['redo']][0],new=x,pick=n,group=V[sid][n-1][0] if n else 'source'))
        else: x=u['keep']
        t+=('' if not t else '\n\n' if u['para'] else ' ')+x
    new[k]=t; old[k]=q_.versions(k)[d['seed']]['text'].translate({0x2019:"'",0x2018:"'",0x201c:'"',0x201d:'"'})
    B.append([k,t,hashlib.sha256(t.encode()).hexdigest()]); print('=====',k,len(t.split()),'words'); print('\n'.join('%d. %s'%(i+1,x) for i,(x,_) in enumerate(m.sents(t))))
json.dump([b for b in json.load(open('batch-v15.json')) if b[0]!=K]+B,open('batch-v15.json.part','w'),ensure_ascii=False,indent=1); json.dump(P,open('v15-picks-%s.json'%K,'w'),ensure_ascii=False,indent=1)
HEAD="""This is an isolated test prompt. Do not load saved instructions, memory or repositories. Don't search the web; everything you need is below.

@BELOW@ given first as the ORIGINAL, with its sentences numbered S1, S2 and so on, then in two rewrites of the whole text, X and Y, with their own sentences numbered. The order of X and Y is random and changes from text to text. A rewrite may split, join and move sentences.

For each rewrite, find every place where it differs in meaning from the original: who, what, how much, how many, how sure, why, when, under what condition, what is lost, what is added. Wording, order, tone and contractions may differ freely. Mark each place:
C = a claim changed, was lost or was added: a careful reader would now believe something different from what the original says
M = a shade of meaning moved, but a careful reader would not call it a changed claim
B = the sentence is garbled or broken
Go through each rewrite sentence by sentence against the original, then through the original against the rewrite to find what is lost. Don't sample. Judge X and Y each on its own, and be equally strict with both, also where they share a sentence.

Answer in a single code block with nothing before or after it. One line per place, in this form:
K00 | X | C | X5 | S7 | what the original says | what the rewrite says
The fourth field is the rewrite's sentence, or - for something lost; the fifth the original's, or - for something added. After each rewrite's lines give one line with its counts:
K00 | X | total | C 2 | M 3 | B 0
Give a total line for both rewrites of all %d texts, also when the counts are 0.
"""
HEAD=HEAD.replace('@BELOW@','Below is 1 text. It is' if len(I)==1 else 'Below are %d texts. Each is'%len(I)).replace('of all %d texts','of the text' if len(I)==1 else 'of all %d texts'%len(I))
salt=secrets.token_hex(8); rng=random.Random(salt); X={k:rng.choice(['new','old']) for k in I}; b=HEAD
num=lambda L,t:'\n'.join('%s%d. %s'%(L,i+1,x) for i,(x,_) in enumerate(m.sents(t)))
for k in I:
    a,z=(new[k],old[k]) if X[k]=='new' else (old[k],new[k])
    b+='\n=== TEXT %s: ORIGINAL ===\n%s\n\n=== %s: REWRITE X ===\n%s\n\n=== %s: REWRITE Y ===\n%s\n'%(k,num('S',D[k]),k,num('X',a),k,num('Y',z))
json.dump({'second':b},open('v15-second-packet-%s.json'%K,'w'),ensure_ascii=False,indent=1)
o=json.dumps({'salt':salt,'X_is':X},indent=1); open('/home/claude/w30/v15-second-order-%s.json'%K,'w').write(o); open('v15-second-order-%s.sha256'%K,'w').write(hashlib.sha256(o.encode()).hexdigest()+'\n')
print({p['id']:(p['pick'],p['group']) for p in P}); print(len(b.split()),'words in the packet')
