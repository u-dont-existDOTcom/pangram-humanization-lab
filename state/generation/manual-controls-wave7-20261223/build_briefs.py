#!/usr/bin/env python3
"""Builds the four writer briefs. Arm 1 and arm 2 differ only in the real manual passages. build_briefs.py CORPUS.json GNU.json WEB-BATCH-1.json OUTDIR
Arm 2's subject A brief quotes the GNU manual (FDL), so the built briefs stay on the laptop; their hashes are in briefs.json."""
import json,sys,hashlib,pathlib
corpus,gnu,web,out=sys.argv[1:5]; here=pathlib.Path(__file__).parent
T=json.loads((here/'targets.json').read_text('utf-8')); C=json.load(open(corpus)); C=C.get('episodes',C)
R={k:t for k,t,h in json.load(open(web))}; R.update(json.load(open(gnu)))
ep={e['id']:e for e in C if e.get('id') in ('genre-owner-norwick-20261222','genre-owner-abstract-20261221')}
def brief(s,arm):
    t=T[s]; L=[]
    L.append("This is an isolated test prompt. Do not load saved instructions, memory or repositories, and do not search the web. Everything you need is here.\n")
    L.append("Write a section of a working manual, about 300 to 350 words, for this reader. It will be labelled as written by a model.\n")
    L.append("Subject: "+t['scope']); L.append("Reader: "+t['reader']+"\n")
    L.append("Facts. Use every one, with its conditions and numbers, and add none:"); L += ["%s. %s"%kv for kv in t['facts'].items()]
    L.append("\nLimits: "+t['limits']+"\n")
    L.append("You decide the order, the headings if any, and what belongs in a list, a step or a paragraph. The reader has to be able to do the job from it. The facts above are notes; write the section in your own sentences.\n")
    L.append("Two corrections an editor made to earlier drafts on other subjects. In each, compare the draft with his version and see how his sentences carry the connections. Don't reuse his words.\n")
    for i,k in enumerate(('genre-owner-norwick-20261222','genre-owner-abstract-20261221'),1):
        L.append("Correction %d, draft:\n%s\n\nCorrection %d, his version:\n%s\n"%(i,ep[k]['model_before'],i,ep[k]['owner_aligned_after']))
    if arm==2:
        L.append("Two passages from real manuals on other subjects, written by people who knew the work. Read them for how such manuals are actually written: what the writer stops to explain and what he leaves plain, what he warns about and where, how he goes from one thing to the next, how long his sentences run. Don't reuse their words or facts, and don't imitate their mistakes.\n")
        for i,k in enumerate({'A':('C1','C3'),'B':('C4','C3')}[s],1): L.append("Real manual passage %d:\n%s\n"%(i,R[k]))
    L.append("Draft it, then read it once as the reader would, fix what would stop them, and give me the final section only, as plain text. After it, on a line of its own, write FACTS and list each fact number with the first few words of the sentence that carries it.")
    return '\n'.join(L)
o=pathlib.Path(out); o.mkdir(parents=True,exist_ok=True); idx={}
for s in 'AB':
    for arm in (1,2):
        b=brief(s,arm); (o/f'{s}{arm}.txt').write_text(b,'utf-8'); idx[f'{s}{arm}']={'sha256':hashlib.sha256(b.encode()).hexdigest(),'chars':len(b),'words':len(b.split())}
(here/'briefs.json').write_text(json.dumps(idx,indent=1)); print(json.dumps(idx,indent=1))
