#!/usr/bin/env python3
"""Rebuilds the two GNU controls (C1 uniq, C2 wc) as a reader sees them, from the coreutils 8.32 manual source (March 2020):
https://raw.githubusercontent.com/coreutils/coreutils/v8.32/doc/coreutils.texi  (GNU Free Documentation License 1.3+).
Usage: render_gnu_controls.py coreutils.texi OUT.json . The texts stay out of this repository; their hashes are in controls.json."""
import sys
import re,hashlib,json
src=open(sys.argv[1],encoding='utf-8').read().split('\n')
def sect(start,end_pat):
    i=next(k for k,l in enumerate(src) if l.startswith('@node '+start))
    out=[]
    for l in src[i+1:]:
        if l.startswith('@node '): break
        out.append(l)
    return out
def inline(s):
    s=re.sub(r'@xref\{([^}]*)\}\.',lambda m:'See '+m.group(1)+'.',s)
    s=re.sub(r'@pxref\{([^}]*)\}',lambda m:'see '+m.group(1),s)
    s=re.sub(r'@ref\{([^}]*)\}',r'\1',s)
    s=re.sub(r'@dots\{\}','...',s)
    for _ in range(3):
        s=re.sub(r'@(command|code|file|var|env|option|samp|asis)\{([^{}]*)\}',r'\2',s)
    return s.replace('@@','@').replace("\\\\n","\\n")
def render(lines,stop=None):
    paras=[];cur=[];pend=[]
    def flush():
        nonlocal cur
        if cur: paras.append(re.sub(r' {2,}',' ',inline(' '.join(x.strip() for x in cur)))); cur=[]
    ex=False
    for l in lines:
        if stop and l.startswith(stop): break
        if re.match(r'@(pindex|cindex|opindex|vindex|c |noindent|node|menu|table|end table|macro|end macro|nulOutputNote)',l): 
            continue
        if l.startswith('@section'): flush(); paras.append(inline(l[9:])); continue
        if l.startswith('@example'): flush(); ex=True; continue
        if l.startswith('@end example'): flush(); ex=False; continue
        if l.startswith('@itemx'): paras[-1]+=', '+inline(l[7:]); continue
        if l.startswith('@item'): flush(); paras.append(inline(l[6:])); continue
        if not l.strip(): flush(); continue
        cur.append(l)
    flush(); return paras
u=render(sect('uniq invocation',None),stop='@item -D')
w=render(sect('wc invocation',None),stop='@macro filesZero')
C={'C1':'\n\n'.join(u),'C2':'\n\n'.join(w)}
json.dump(C,open(sys.argv[2],'w'),indent=1,ensure_ascii=False)
for k,v in C.items(): print(k,len(v.split()),hashlib.sha256(v.encode()).hexdigest())
