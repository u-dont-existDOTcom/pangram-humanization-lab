import difflib, glob, json, pathlib, re, collections
REPO=pathlib.Path('/home/claude/joel-articles')
words=lambda t: re.findall(r"[A-Za-z0-9'’]+", t.lower())
strip=lambda t: re.sub(r'\s+\n','\n',re.sub(r'<[^>]+>','',t)).strip()
P=[];why=collections.Counter()
for f in sorted(glob.glob(str(REPO/'articles/**/*.json'),recursive=True)):
    if not re.search('ANSWERS|answers|decisions|DECISIONS',f): continue
    try: d=json.loads(pathlib.Path(f).read_text(encoding='utf-8'))
    except Exception: continue
    its=d.get('items') if isinstance(d,dict) else d if isinstance(d,list) else None
    if not isinstance(its,list): why['no items']+=1; continue
    for it in its:
        if not isinstance(it,dict): continue
        his=(it.get('your_version') or '').strip(); before=(it.get('my_version') or it.get('before') or it.get('text') or '').strip()
        if not his or his==before: continue
        a,b=words(before),words(his); sim=difflib.SequenceMatcher(None,a,b,autojunk=False).ratio() if a and b else 0
        if len(b)<20 or not a: why['short or nothing before']+=1; continue
        if sim<.05: why['shares too little']+=1; continue
        rel=str(pathlib.Path(f).relative_to(REPO)); P.append(dict(lane=rel.split('/')[1],file=rel,id=it.get('id'),type=it.get('type'),before=strip(before),his=strip(his),comment=(it.get('comment') or '').strip(),wb=len(a),wh=len(b),sim=round(sim,2)))
json.dump(P,open('answers-pairs.json','w'),ensure_ascii=False,indent=1)
print(len(P),dict(collections.Counter(p['lane'] for p in P)),dict(why)); import statistics as st
print('words his: quartiles',st.quantiles([p['wh'] for p in P],n=4),'over 100:',sum(p['wh']>=100 for p in P),'over 200:',sum(p['wh']>=200 for p in P)); print('with a Pangram link',sum('pangram.com/history' in p['comment'] for p in P), 'type',collections.Counter(p['type'] for p in P).most_common(8)); print('last files',[p['file'][-60:] for p in P][-5:])
