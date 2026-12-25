"""How much of each text is the source's own wording: share of its words inside runs of 3+ (and 6+) words shared with the source, per text and per sentence.
usage: v14-copy.py"""
import json,re,difflib,importlib.util
s=importlib.util.spec_from_file_location('p','v14-packets.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
w=lambda t:re.findall(r"[\w'€$£.,%-]*\w",t.lower().replace('\u2019',"'"))
def share(a,b,n):
    A,B=w(a),w(b); g={tuple(A[i:i+n]) for i in range(len(A)-n+1)}; c=[0]*len(B)
    for i in range(len(B)-n+1):
        if tuple(B[i:i+n]) in g: c[i:i+n]=[1]*n
    return sum(c)/len(B)
D=json.load(open('long13.json')); W13=json.load(open('v13-real.json')); W14=json.load(open('v14-real.json')); I=json.load(open('v14b-in.json')); F={k:t for k,t,_ in json.load(open('batch-v14.json'))}
if __name__=='__main__':
    print('all versions: share of words in runs of 3+ / 6+ taken from the source')
    for k in D:
        for n,x in sorted(list(W13.items())+list(W14.items())):
            if n.endswith('-'+k):
                t=x['text'] if isinstance(x,dict) else x; print(' ',n,'%.2f %.2f'%(share(D[k],t,3),share(D[k],t,6)),'<- chosen' if k in I and n=='W%d-%s'%(I[k]['seed'],k) else '')
        if k in F: print('  FINAL',k,'%.2f %.2f'%(share(D[k],F[k],3),share(D[k],F[k],6)), 'sentences >=.75 copied: %d of %d'%(sum(share(D[k],x,3)>=.75 for x,_ in m.sents(F[k])),len(m.sents(F[k]))))
