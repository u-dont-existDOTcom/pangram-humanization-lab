import re,json,hashlib
def un(s): 
    s=re.sub(r'\s*\n\s*',' ',s.strip()); return re.sub(r' {2,}',' ',s)
f=open('faa.txt',encoding='utf-8').read()
i=f.index('1-6. PREPARATION OF WOOD SURFACES FOR BONDING. It is recommended')
j=f.index('1-5. BONDING PRECAUTIONS',i); main=f[i:j]
a=f.index('a. Roughening smooth',j); k=f.index('Par 1-4',a); a1=f[a:k]
s=f.index('surfaces. Sanding should never',k); e=f.index('1-7. APPLYING THE ADHESIVE',s); rest=f[s:e]
b=rest.index('b. Wetting tests')
C4='\n\n'.join([un(main),un(a1)+' '+un(rest[:b]),un(rest[b:])])
m=open('mail.txt',encoding='utf-8').read()
i=m.index('8. Special Handling. Special instructions'); j=m.index('9. Routing. In order to speed',i); t=m[i:j].replace(chr(12),'\n')
t=t.replace('\f','\n')
t=re.sub(r'\n\s*MMS\s*\n','\n',t); t=t.replace('U.S. Department of the Interior\nMinerals Management Service','').replace('2-2\n','\n')
parts=re.split(r'\n(?=(?:[a-f]\. [A-Z]|i{1,3}\. [A-Z]|[1-5]\. [A-Z]))',t)
C5='\n\n'.join(un(p) for p in parts if p.strip())
C3=json.load(open('loc.json'))['C3']
T={'C3':C3,'C4':C4,'C5':C5}
json.dump(T,open('inputs-c3-c5.json','w'),ensure_ascii=False,indent=1)
S='lab/state/generation/manual-controls-wave7-20261223/'
json.dump([[k,v,hashlib.sha256(v.encode()).hexdigest()] for k,v in T.items()],open(S+'web-batch-1.json','w'),ensure_ascii=False,indent=1)
for k in ('C4','C5'): print(k,len(T[k].split()),hashlib.sha256(T[k].encode()).hexdigest()); print(T[k]); print('---')
