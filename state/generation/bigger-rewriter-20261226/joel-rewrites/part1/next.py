# builds the NEXT-UPDATE.md files (nos. 1 to 124) from merged.json, checks*.json and readings.json {sha: [headline,value,words,windows,uuid]}
import json,re,os,hashlib
from merge import OTHER,OV,CUT,BITS,TYPO,seen,O,P,M as _
L=json.load(open('live.json')); M=json.load(open('merged.json')); C=json.load(open('checks.json')); POS=json.load(open('checks-pos.json')); R=json.load(open('readings.json')); A='/home/claude/joel-articles/articles/'
F={'romance':('romance/humanize','the Romance guide','romance-advice-i-wish-my-parents'),'healing-the-gut':('healing-the-gut/humanize','the gut article','healing-the-gut-naturally'),'inner-signal':('inner-signal/humanize','the Self-Hypnosis guide','guide-to-self-hypnosis-and-app-including'),'inner-child-therapy':('inner-child-therapy','the inner child guide','inner-child-self-love-tips-and-guided'),'somatic-therapies':('somatic-therapies/humanize','the somatic guide','somatic-modalities-strategic-sequencing'),'neuro-de-armoring':('neuro-de-armoring/humanize','the neuro de-armoring article','trauma-and-addiction-why-neurological'),'bad-trips':('bad-trips/humanize','the bad trips guide','shadow-work-and-tripsitting-yourself'),'intentional-communities':('intentional-communities','the communities article','wheres-utopia-click-read-more-my')}
where={}
for k,v in POS.items():
    r=R.get(C[k]['sha256']); 
    for x in v['pos']: where[(k.split('|')[0],x[1])]=(v['head'],r,k)
lane=lambda n:'inner-child-therapy' if n==112 else O[n]['lane']
def overlap(k,r):
    p=0; out=[]
    for z in r[3].split():
        m=re.match(r'(\d+)([HA])',z); e=int(m[1])
        if m[2]=='A': out+=[x[0] for x in POS[k]['pos'] if x[2]!='live' and min(e,x[4])-max(p,x[3])>25]
        p=e
    return out
for k in C:
    r=R.get(C[k]['sha256'])
    if r and r[1]!=100: print('BELOW 100',k,r[1],'his text in an AI window:',overlap(k,r))
summary={}; done=set(); NOTE={11:'"To heal the gut lining" is Joel\'s own phrase (his note in the file: "again, NOT Claude to say “to heal the gut lining”"); it had been marked as Claude\'s by mistake and stays.',10:'"Their helicoptering solution" is Joel\'s own (his note in the file); it had been marked as Claude\'s by mistake and stays (keep-as-is list, K-171-helicoptering).',114:'His words, half a sentence moved: "To get a sense of what the agmatine does for you" stood in front, and in the list it read AI Low there.',5:'Only this first sentence is new; he left the five items below it as they are. Read with the whole section from "Swallowed Too Much?" on, because the short list alone (67 words) read AI.',43:'The excerpt read 87% because of the live fish paragraph before no. 3 ("Food instead of capsules …"), which read AI Low there, with the first words of no. 3 after it.',41:'The excerpt read 74% because of the live paragraph before this one ("The Target: Aim for 4,700mg …"), which read AI there. His own is Human.',38:'The excerpt read 95% because of the live paragraph right before this one ("You’ll also be eating a lot more potassium …"), which read AI Low there. His own paragraphs are Human.',112:'His paragraph is Human (High). The excerpt read 59% because of the two live paragraphs before it ("But what if the attacks come almost every day? …", "I’d ask for a chronic pain specialist …"), which read AI, mostly Low, there; they are not his rewrites, and his check of the whole post decides about them. The hypnosis guide has nearly the same paragraph as the one he rewrote (under "What It\'s For, and Not For"); his wording could go in there too.',87:'Too short for a check of its own (48 words, Pangram wants 50); it is Human in his own check of the whole file.',7:'The live paragraphs already had later wording than the version he rewrote. His new wording goes in, and what only the live post has stays: the joke about the hand dropping, and that they probably aren\'t reading an exact script.',119:'No. 22 has the same paragraph in another version, kept below.',36:'The version he marked "this one 100% high conf human".'}
for l,(d,name,slug) in F.items():
    ns=sorted(n for n in O if lane(n)==l); B=[]; c=[0,0]; last=None; low=[]
    items=sorted((int(i),v) for i,v in M.get(l,{}).items()) if l!='intentional-communities' else []
    for i,v in items:
        hd,r,k=where[(l,i)]
        if hd!=last: B+=['### Under "%s"'%hd,'']; last=hd
        for n,how,t in v:
            if how=='live': continue
            c[how=='combined']+=1
            B+=['**%d.** *%s*, %s'%(n,'as he wrote it' if how=='his' else 'combined','[check](https://www.pangram.com/history%s)'%r[4] if r else 'too short for a check of its own' if len(t.split())<50 else 'NO CHECK'),'',t,'']
            if n in NOTE and (n,'n') not in done: B[-1:-1]=['','Note: '+NOTE[n]]; done.add((n,'n'))
            if r and r[1]!=100 and k not in [z[0] for z in low]: low.append((k,r))
        K=[a for a in L[l][i]['links'] if a[0]]
        if K: B+=['Links to carry over: '+'; '.join('[%s](%s)'%(a,b) for a,b in K),'']
    if l=='intentional-communities':
        for (q,i),(hd,r,k) in sorted((a,b) for a,b in where.items() if a[0]==l):
            n=next(x[0] for x in POS[k]['pos'] if x[1]==i); c[0]+=1
            B+=['### Under "%s"'%hd,'','**%d.** *as he wrote it*, %s'%(n,'[check](https://www.pangram.com/history%s)'%r[4] if r else 'too short for a check of its own' if len(t.split())<50 else 'NO CHECK'),'',P(n).replace('escuelita*','*escuelita*'),'']
            if n==64: B+=['Links to carry over: [Escuelita](https://schoolsforchiapas.org/advances/schools/la-escuelita/)','']
    X=[]
    o=[n for n in ns if n in OTHER]
    if o:
        X+=['## Second versions of a place','','Two of his rewrites were for the same place; one goes in above, the other is kept here.','']
        for n in o:
            X+=['**%d.** %s.'%(n,OTHER[n][0].upper()+OTHER[n][1:]),'']+[z for k in OV[n] for z in (P(n,k) if n!=44 else P(n),'')]
    o=[n for n in ns if n in CUT]
    if o:
        X+=['## Not in the live post any more','']
        for n in o: X+=['**%d.** %s.'%(n,CUT[n][1][0].upper()+CUT[n][1][1:]),'']+[z for k in CUT[n][0] for z in (P(n,k),'')]
    o=[n for n in ns if n in BITS]
    if o: X+=['## Sentences left out of the ones above','']+['- %d: %s'%(n,BITS[n]) for n in o]+['']
    ty=[(n,a,b) for n in ns for a,b in TYPO.get(n,[]) if (n,a) in seen or n==37]
    if ty: X+=['## Typos fixed in his text','']+['- %d: "%s" is "%s"'%(n,a.strip(),b.strip()) for n,a,b in ty if a.replace('  ',' ')!=b]+['']
    if any(n in (2,5,6,9,14,23,24,33,35,37,42,70,87,108,123) for n in ns): X+=['The headings in his passages (nos. %s) are the old ones; the live headings stay, they were cut to fit Substack\'s table of contents.'%', '.join(str(n) for n in ns if n in (5,6,9,23,33,37,70,87,123,2)),'']
    top=['# Saved for the next whole update of '+name,'']
    intro=['Joel\'s own rewrites of passages that still had Claude\'s wording, numbers 1 to 124 of his Word file of 27 December (his message of 31 December 2026, 02:36 UTC, with the corrected file: "here\'s the right link and the correct version"; [his own check of all of it](https://www.pangram.com/feed/f266c107-f22a-4109-94d9-21aa99f222d8): 0% AI). In this file: '+', '.join(map(str,ns))+'. Nothing here is in the live post.','','**The live text (https://ibogaqueen.substack.com/p/'+slug+') holds the facts, his rewrites the wording** (his words of 30 December, 13:50 UTC: "live guide is accurate i was just humanzing text here"). *Combined* means the live post had been changed after the version he rewrote, so his wording has been put together with what the live post says now. '+('Each place was read on Pangram 4.2 on 31 December among its neighbours in the live post; '+('all of them read 100% Human' if not low else 'his text reads Human in all of them, and all but %s 100%% Human: there a live paragraph beside his read AI, mostly Low (see the note at no. %s)'%('one read' if len(low)==1 else '%d read'%len(low),' and '.join({'112':'112','38+19+118+34+75+66':'38','43+3':'43','41':'41'}.get(z[0].split('|')[2],z[0].split('|')[2]) for z in low)))+', the link is the check. ' if l!='intentional-communities' else 'The live post is for paying readers, so these two were placed and checked by the copy in `master.md` (100% Human among their neighbours there); compare with the live post before they go in. ')+'Before the update: compare once more with the live post, then his free check of the whole post.','','%d paragraphs as he wrote them, %d combined.'%tuple(c),'']
    f=A+d+'/NEXT-UPDATE.md'; mark='# Numbers 1 to 124 (31 December 2026)'
    if os.path.exists(f):
        s=open(f).read(); s=s.split('\n'+mark)[0].rstrip()+'\n'; body=s+'\n'+mark+'\n\n'+'\n'.join(intro+B+X).rstrip()+'\n'
    else: body='\n'.join(top+intro+B+X).rstrip()+'\n'
    open(f,'w').write(body); res={k:[v[0],v[1],v[2],v[3],v[4],C[k]['sha256']] for k in C if k.split('|')[0]==l for v in [R.get(C[k]['sha256'])] if v}
    json.dump(res,open(A+d+'/RESULTS-NEXT-UPDATE-20261231.json','w'),ensure_ascii=False,indent=1); open(A+d+'/RESULTS-NEXT-UPDATE-20261231.json','a').write('\n')
    summary[l]=dict(n=ns,his=c[0],combined=c[1],low=[x[0] for x in low],nocheck=body.count('too short for a check of its own' if len(t.split())<50 else 'NO CHECK')); print(l,summary[l]['his'],c[1],'low',summary[l]['low'],'no check',body.count('NO CHECK'),len(body.split()))
json.dump(summary,open('summary.json','w'))
