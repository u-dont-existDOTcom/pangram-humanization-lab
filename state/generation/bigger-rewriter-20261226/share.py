# share of a text that reads Human, out of window strings.   python3 share.py WIN.json
import json,re,sys
for f in sys.argv[1:]:
    W=json.load(open(f)); n=0; T=[]
    for k,s in W.items():
        b=h=0
        for x in s.split(): m=re.match(r'(\d+)([HA])',x); e=int(m[1]); h+=(e-b)*(m[2]=='H'); b=e
        T.append(h/b); n+=h==b; print('%s %.0f%%'%(k,100*h/b),end='  ')
    print('\n%s: %d of %d fully Human, mean %.0f%%'%(f,n,len(W),100*sum(T)/len(T)))
