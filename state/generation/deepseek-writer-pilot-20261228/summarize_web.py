import pathlib,json,hashlib,collections,statistics,re
from decimal import Decimal
p=pathlib.Path(__file__).resolve().parent
load=lambda fn:json.loads((p/fn).read_text())
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
I=load('INPUTS.json');Q=load('REQUESTS.json');M=load('web/IDENTITIES.json'); grades=load('blind/BLIND-REVIEW.json')
assert set(grades)==set(I)==set(M)
metrics=['clear','senseless','unsafe','wrong','invented','own','missing']
arms=['M','D','H']
cases={}
for k,g in grades.items():
 assert set(g['scores'])==set('ABC')
 assert set(g['publication_ready'])==set('ABC')
 s={}
 src=I[k]['source']
 for l,a in M[k].items():
  score=g['scores'][l]
  assert set(score)==set(metrics)
  assert all(type(v)==int and v>=0 for v in score.values()) and 1<=score['clear']<=10
  y=I[k]['mistral'] if a=='M' else load(f'web/{k}-{a}.json')['text']
  s[a]={'scores':score,'words':len(y.split()),'sha256':sha(y),'publication_ready':g['publication_ready'][l]}
 pairs=[]
 for v in g['preferences']:
  pair=[M[k][l] for l in v['pair']]
  w='tie' if v['winner']=='tie' else M[k][v['winner']]
  assert w=='tie' or w in pair
  pairs.append({'pair':pair,'winner':w})
 assert len(pairs)==3 and {frozenset(v['pair']) for v in pairs}=={frozenset(x) for x in [('M','D'),('M','H'),('D','H')]}
 cases[k]={'source_words':len(src.split()),'source_sha256':sha(src),'prompt_sha256':I[k]['sha256']['prompt'],'mistral_ended':I[k]['mistral_ended'],'arms':s,'pairs':pairs}
def aggregate(keys):
 out={'n':len(keys),'arms':{},'comparisons':{}}
 for a in arms:
  vals=[cases[k]['arms'][a] for k in keys]
  out['arms'][a]={'mean_clear':statistics.mean(x['scores']['clear'] for x in vals),'sum':{f:sum(x['scores'][f] for x in vals) for f in metrics if f!='clear'},'mean_words':statistics.mean(x['words'] for x in vals),'mean_length_ratio':statistics.mean(x['words']/cases[k]['source_words'] for x,k in zip(vals,keys)),'ready':sum(x['publication_ready'] for x in vals)}
 for a,b in [('M','D'),('M','H'),('D','H')]:
  w=[v['winner'] for k in keys for v in cases[k]['pairs'] if set(v['pair'])=={a,b}]
  out['comparisons'][a+'-'+b]={a:w.count(a),b:w.count(b),'tie':w.count('tie')}
 return out
usage={};sum_cost=Decimal('0')
for q in Q:
 k=q['topic']+'-'+q['arm'];r=load(f'web/{k}.json');rece=r['receipt']
 assert 'Free' in rece
 cost=Decimal(re.search(r'\$([\d.]+)',rece).group(1));sum_cost+=cost
 tokens=[int(x.replace(',','')) for x in re.findall(r'([\d,]+) tokens',rece)]
 assert len(tokens)==2
 usage[k]={'prompt_sha256':q['prompt_sha256'],'observed_input_tokens':tokens[0],'observed_output_tokens':tokens[1],'displayed_calculated_usd':str(cost),'quota':'Free','text_sha256':r['text_sha256']}
result={'status':'browser_trial_complete','cases':cases,'overall':aggregate(list(I)),'complete_baseline_sensitivity':aggregate([k for k in I if I[k]['mistral_ended']]),'web_usage':usage,'calculated_equivalent_cost_usd':str(sum_cost),'web_outputs':12,'web_quota_receipts_free':12,'request_inputs_sha256':hashlib.sha256((p/'REQUESTS.json').read_bytes()).hexdigest(),'blind_grading_file_sha256':hashlib.sha256((p/'blind/BLIND-REVIEW.json').read_bytes()).hexdigest()}
(p/'web/SUMMARY.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:result[k] for k in ['overall','complete_baseline_sensitivity','calculated_equivalent_cost_usd']},indent=2))
