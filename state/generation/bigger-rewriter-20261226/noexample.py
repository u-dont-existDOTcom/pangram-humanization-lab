# the rewrites that stayed AI, with the invented example simply deleted (no word changed or added)
import hashlib, json, re
F='../repo/state/generation/bigger-rewriter-20261226/'; d={**json.load(open(F+'checks16.json')),**json.load(open(F+'checks17.json'))}; O={}
g=lambda k:[d[x]['text'] for x in d if x.startswith('once2|%s#'%k)][0]
def drop(t,a,b=None):   # from the words a up to the words b (or to the end of the paragraph)
    i=t.index(a); j=t.index(b,i) if b else (t.find('\n\n',i) if t.find('\n\n',i)>0 else len(t)); return re.sub(r'\n{3,}','\n\n',t[:i]+t[j:]).strip()
O['B003']=drop(g('B003'),'To illustrate my point','Today, employee burn-out')
O['B007']=drop(g('B007'),'To illustrate my point','Now to the actual')
O['B018']=drop(g('B018'),"Consider: Let's say you are a fictional")
O['B019']=drop(g('B019'),'Lets talk through a (totally fictitious)','Critics will also be concerned')
t=g('B031'); t=drop(t,'Imagine some fictitious','Storm surge (plus'); O['B031']=drop(t,'As coastal populations swell','Rather than depending')
O['B041']=drop(g('B041'),'So for a fiction example')
json.dump({'noex|'+k:dict(text=v,sha256=hashlib.sha256(v.encode()).hexdigest()) for k,v in O.items()},open(F+'checks18.json','w'),ensure_ascii=False,indent=1)
for k,v in O.items(): print(k,len(g(k).split()),'->',len(v.split()))
print(O['B031'][:200]); print(O['B031'][-300:])
