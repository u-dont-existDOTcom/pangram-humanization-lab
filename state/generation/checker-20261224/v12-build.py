# builds v12-prompts.json: version 11's prompts, changed only so that everything is told through one named, invented person
import json,hashlib
P=json.load(open('v11-prompts.json')); out={}
C={}
C['E09']=[
 ("Write a practical guide for a website, about 580 to 760 words, for this reader.","Write a feature for a website, about 580 to 760 words, for this reader. It tells how one person did it, and the reader learns from that what to do."),
 ("Limits: Name no brands","How it is told: everything is told as what Alex, the commuter of F04, did to the bicycle, why, and what Alex says about it. Say once, early, that Alex is fictional. Use Alex's name in most paragraphs. Report what Alex says without quotation marks. The facts stay as they are: telling them through Alex adds no new event, number, reason or result.\n\nLimits: Name no brands"),
]
C['E07']=[
 ("Write a piece for the public that explains how something works, for a science website, about 600 to 780 words, for this reader.","Write a feature for the public that explains how something works, for a science website, about 600 to 780 words, for this reader. It reports how one person explains it, and the reader learns from that how it works."),
 ("Limits: Name no particular vaccine","How it is told: everything is told as what Marta Lindqvist, an immunology teacher, explains to an evening class. Say once, early, that she is fictional. Use her name in most paragraphs. Report what she says without quotation marks. The facts stay as they are: telling them through her adds no new event, number, reason or result.\n\nLimits: Name no particular vaccine"),
]
for k,s in P.items():
    for a,b in C[k]:
        assert s.count(a)==1,(k,a); s=s.replace(a,b)
    out[k]=s; print(k,len(s),hashlib.sha256(s.encode()).hexdigest())
json.dump(out,open('v12-prompts.json','w'),ensure_ascii=False,indent=1)
