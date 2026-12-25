# person's content with as little as possible of the person's wording: Luna's version reworded twice more by Luna
import json,sys,concurrent.futures as cf; sys.path.insert(0,'.'); import ai; from make_pairs import copied,straight,check
C=json.load(open('../wide/checks.json')); ids=['ed8a9e086248','905056cc574c','6f36bb29ecfb','ea93146e1d9a','83f6cc6a73dd','13b6b6af551b']
P="""Write the text below anew. Use other words and other sentence shapes everywhere: no run of four words may stay the same, apart from names, numbers and fixed terms. Split, join and reorder sentences freely inside a paragraph. Keep every claim with its exact degree of certainty, keep who speaks and who is addressed, and add nothing. About {n} words, same paragraphs. Reply with the text only.

TEXT
{t}"""
def one(i):
    t=C['luna|'+i]['text']; h=C['person|'+i]['text']
    for _ in range(2): t,f,_u=ai.ask('gpt-6-luna',P.format(t=t,n=len(t.split())),'none',2000)
    return i,t
R=dict(cf.ThreadPoolExecutor(6).map(one,ids)); X={}
import hashlib
for i,t in R.items(): h=C['person|'+i]['text']; c=check('gpt-6-luna',h,t); print(i,'copied',copied(straight(t),straight(h)),'before',copied(straight(C['luna|'+i]['text']),straight(h)),'runs of 4:',copied(straight(t),straight(h),4),'differences',sum(map(len,c.values())) if c else None,len(t.split())); X['further|'+i]=dict(text=t.strip(),sha256=hashlib.sha256(t.strip().encode()).hexdigest())
json.dump(X,open('../wide/checks3.json','w'),ensure_ascii=False,indent=1); print('spent $%.4f'%ai.spent()); print(R['6f36bb29ecfb'][:700])
