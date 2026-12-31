import csv,json,statistics as st,collections
W = dict(readability=25, meaning=20, structure=15, factual_consistency=10, completeness=10, grammar_syntax=10, hallucination_free=5, stance_preservation=5); q=lambda x:sum(float(x[z])*W[z] for z in W)/100
I=['N02','N08','N13','N14','N19','N22','N25','N27','N33','N39','N44','N50']; S={'sample_0'+k[1:]:k for k in I}; P=collections.defaultdict(dict)
for r in csv.DictReader(open('/home/joel/claude-work/hip-test/evalread/scores-nov.csv')):
    if r['sample_id'] in S: P[r['humanizer']][S[r['sample_id']]]=q(r)
for h in ('phrasly','stealth','gpthuman','writehuman','grammarly-pro'): print(h,len(P[h]),'%.1f'%st.mean(P[h].values()),{k:round(v) for k,v in sorted(P[h].items())})
J=json.load(open('eval260b.json')); print('ours',{k.split('|')[1]:round(st.mean(q(v[m]) for m in v)) for k,v in J.items()})
D=[k.split('|')[1] for k in J]; print('same texts: ours %.1f phrasly %.1f'%(st.mean(st.mean(q(v[m]) for m in v) for v in J.values()),st.mean(P['phrasly'][k] for k in D)))
