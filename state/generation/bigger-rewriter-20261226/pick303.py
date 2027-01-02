# the readers with Joel's pairs: would he sooner let OUR version through, or the edited text it was made from?   python3 pick303.py checks303.json 'n23|'
import json,sys,random,collections
FILE,P=sys.argv[1:3]
sys.argv=[sys.argv[0],'x']; src=open('loopt.py').read(); exec(src[:src.index("if sys.argv[1] == 'serious'")])
import re
n=lambda t: re.sub(r'[ \t]+',' ',t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('–','-').replace('—','-')).strip()
C=J(FILE); O=J('plain297.json'); S={'N25a':O['ta5|N25'],'N25g':O['tg3|N25'],'N50g':O['tg3|N50'],'N50a':O['ta4|N50'],'N19g':O['tg0|N19'],'N13j':J('gc.json')['joel']}
ex0=n(examples(301)); tot=0
for k in S:
    if P+k not in C: continue
    ex=ex0.split('\n\n--- 10, a whole text')[0] if k=='N13j' else ex0
    b=better(ex,n(S[k]),n(C[P+k]['text'])); tot+=b if k!='N13j' else 0
    print(k,P,'is let through by %d of 6'%b,flush=True)
print('READY',FILE,P,tot,'of 30')
