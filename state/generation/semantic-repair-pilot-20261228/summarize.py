import argparse,hashlib,json,statistics
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--packet-dir',type=Path,default=Path(__file__).parent);a=ap.parse_args();P=a.packet_dir
def read(n):return json.loads((P/n).read_text())
def sha(n):return hashlib.sha256((P/n).read_bytes()).hexdigest()
i=read('IDENTITIES.json');j=read('BLIND-REVIEW.json');c=read('C-patches.json');s=read('S-patches.json')
fields=['clear','senseless','unsafe','wrong','invented','own','missing']
def score(z):return z['clear']-.7*z['senseless']-2*z['unsafe']-.7*z['wrong']-.7*z['invented']-.4*z['own']-.15*z['missing']
r={'design':'saved rewrite plus same-budget blind editorial repair','topics':{},'aggregates':{},'comparisons':{},'input_sha256':{n:sha(n) for n in ['C-patches.json','S-patches.json','BLIND-REVIEW.json','TEACHING.json','EDITOR-PROMPT.md']}}
for d in i:
 m=i[d]['map']; rr=j[d]; f=read(d+'-flags.json'); flagged={x['closest_line'] for x in f['source_low_matches']}|{x['line'] for x in f['candidate_low_matches']}
 cc={x['id'] for x in c[d]};ss={x['id'] for x in s[d]}
 r['topics'][d]={'source_sha256':i[d]['source_sha256'],'original_sha256':i[d]['original_sha256'],'original_candidate_id':i[d]['original_candidate_id'],'changes':i[d]['changes'],'blind_packet_sha256':sha(d+'-blind.json'),'flags_sha256':sha(d+'-flags.json'),'label_map':m,'scores':{m[k]:rr['scores'][k] for k in m},'preferences':[{'pair':[m[x] for x in k['pair']],'winner':m.get(k['winner'],k['winner'])} for k in rr['preferences']], 'same_edited_lines':len(cc&ss),'flagged_candidate_lines':len(flagged),'control_flagged_edits':len(cc&flagged),'semantic_flagged_edits':len(ss&flagged)}
for arm in ('O','C','S'):
 rows=[x['scores'][arm] for x in r['topics'].values()]
 r['aggregates'][arm]={k:sum(z[k] for z in rows) for k in fields};r['aggregates'][arm]['mean_editorial_score']=statistics.mean(score(z) for z in rows)
for arm,comp in [('C','O'),('S','O'),('S','C')]:
 x=[p['winner'] for t in r['topics'].values() for p in t['preferences'] if set(p['pair'])=={arm,comp}]
 r['comparisons'][arm+'-'+comp]={'win':x.count(arm),'loss':x.count(comp),'tie':x.count('tie')}
(P/'AGGREGATE.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'aggregates':r['aggregates'],'comparisons':r['comparisons']},indent=2))
