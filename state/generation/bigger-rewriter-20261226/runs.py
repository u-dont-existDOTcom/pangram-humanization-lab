import re
w=lambda s:re.findall(r"[a-z0-9']+",s.lower())
def runs(a,b,n=6):   # share of a's words that stand in runs of n or more words which b has too
    a=w(a); b=w(b); G={tuple(b[i:i+n]) for i in range(len(b)-n+1)}; m=[0]*len(a)
    for i in range(len(a)-n+1):
        if tuple(a[i:i+n]) in G: m[i:i+n]=[1]*n
    return sum(m)/max(1,len(a))
