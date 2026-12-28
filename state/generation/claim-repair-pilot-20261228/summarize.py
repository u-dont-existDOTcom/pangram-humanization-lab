import argparse, hashlib, json, statistics
from pathlib import Path
ap=argparse.ArgumentParser(); ap.add_argument('--packet-dir',type=Path,default=Path(__file__).parent); a=ap.parse_args(); P=a.packet_dir
def read(n):return json.loads((P/n).read_text())
def sha(n):return hashlib.sha256((P/n).read_bytes()).hexdigest()
i=read('IDENTITIES.json');j=read('BLIND-REVIEW.json');c=read('C-patches.json');l=read('L-patches.json');claims=read('SOURCE-LEDGER.json'); alignment=read('ALIGNMENT.json')
fields=['clear','senseless','unsafe','wrong','invented','own','missing']
def score(z):return z['clear']-.7*z['senseless']-2*z['unsafe']-.7*z['wrong']-.7*z['invented']-.4*z['own']-.15*z['missing']
r={'design':'selected saved rewrite, ordinary vs atomic claim repair, matched line budget, blind review','topics':{},'aggregates':{},'comparisons':{},'input_sha256':{n:sha(n) for n in ['C-patches.json','L-patches.json','SOURCE-LEDGER.json','ALIGNMENT.json','BLIND-REVIEW.json','TEACHING.json','EDITOR-PROMPT.md','JUDGE-PROMPT.md']}}
for d in i:
 m=i[d]['map']; rr=j[d]
 cc={x['id'] for x in c[d]}; ll={x['id'] for x in l[d]}
 al=alignment[d]; assert len(al['claims'])==len(claims[d]) and {x['id'] for x in al['claims']}=={x['id'] for x in claims[d]}
 ids={x['id'] for x in read(d+'-base.json')['candidate_lines']}; assert all(set(x['candidate_lines'])<=ids for x in al['claims']+al['unsupported'])
 assert set(rr['scores'])==set(m)
 for z in rr['scores'].values():
  assert set(z)==set(fields) and all(isinstance(z[f],int) and z[f]>=0 for f in fields) and 1<=z['clear']<=10
 assert {frozenset(p['pair']) for p in rr['preferences']}=={frozenset(x) for x in [('A','B'),('A','C'),('B','C')]} and len(rr['preferences'])==3
 assert all(p['winner'] in (*p['pair'],'tie') for p in rr['preferences'])
 r['topics'][d]={'source_sha256':i[d]['source_sha256'],'original_sha256':i[d]['original_sha256'],'original_candidate_id':i[d]['original_candidate_id'],'changes':i[d]['changes'],'blind_packet_sha256':sha(d+'-blind.json'),'label_map':m,'scores':{m[k]:rr['scores'][k] for k in m},'publication_ready':{m[k]:v for k,v in rr['publication_ready'].items()},'preferences':[{'pair':[m[x] for x in k['pair']],'winner':m.get(k['winner'],k['winner'])} for k in rr['preferences']], 'same_edited_lines':len(cc&ll),'source_claims':len(claims[d]),'alignment_status_counts':{s:sum(x['status']==s for x in al['claims']) for s in ('faithful','missing','changed','unclear')},'identified_unsupported_candidate_specifics':len(al['unsupported'])}
for arm in ('O','C','L'):
 rows=[x['scores'][arm] for x in r['topics'].values()]
 r['aggregates'][arm]={k:sum(z[k] for z in rows) for k in fields};r['aggregates'][arm]['mean_clear']=statistics.mean(z['clear'] for z in rows);r['aggregates'][arm]['mean_editorial_score']=statistics.mean(score(z) for z in rows);r['aggregates'][arm]['publication_ready']=sum(x['publication_ready'][arm] for x in r['topics'].values())
for arm,comp in [('C','O'),('L','O'),('L','C')]:
 x=[p['winner'] for t in r['topics'].values() for p in t['preferences'] if set(p['pair'])=={arm,comp}]
 r['comparisons'][arm+'-'+comp]={'win':x.count(arm),'loss':x.count(comp),'tie':x.count('tie')}
(P/'AGGREGATE.json').write_text(json.dumps(r,indent=2)+'\n'); print(json.dumps({'aggregates':r['aggregates'],'comparisons':r['comparisons']},indent=2))
