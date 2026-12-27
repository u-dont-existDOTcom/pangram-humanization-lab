set -e
cd ~/claude-work/hip-test/run3
systemctl --user stop guard8d || true; cat guard8d.log
sed "s#ai8a.jsonl#ai9a.jsonl#" job8/aino8.py > job8/aino9.py
cat > job8/build9.py <<'E'
# prompts for the tries of the next round: models' notes on subjects that neither the writer's test nor the detectors have seen
import json, random
from build8h import head
JL = lambda f: [json.loads(l) for l in open(f)]; Q = {}; SET = [('none', 'none')] * 3 + [('some', 'none')] + [('some', 'some')] * 2 + [('many', 'some')] * 4
for x in JL('notes9.jsonl'):
    g = random.Random(x['id'] + '9'); ex, co = g.choice(SET); Q['%s|%s|%s' % (ex, co, x['id'][2:])] = head(x['request'], [s for _, s in x['notes']], ex, co, min(1000, x['words']) * (1 if ex == 'none' else 1.1 if ex == 'some' else 1.2))
json.dump(Q, open('gen9.json', 'w'), ensure_ascii=False); print('PROMPTS', len(Q), flush=True)
E
grep "^def head" job8/build8.py > job8/build8h.py
python3 - <<'E'
import json,random,collections
w=lambda s:len(s.split()); g=random.Random(99); JL=lambda f:[json.loads(l) for l in open(f)]
R7={x['id']:x for x in JL('/mnt/hdd/home/joel/claude-train/run7/out/texts/notes7.jsonl')}; S={x['id']:x['text'] for x in JL('job7/src7.jsonl')}; used={x['id'] for x in JL('job8/req8.jsonl')}; used2={x['id'][2:] for x in JL('job8/texts8.jsonl')}
ids=sorted(i for i in R7 if not i.startswith('joel') and i in S and i not in used); g.shuffle(ids); ids=ids[:500]
W=lambda o,f: open('job8/'+f,'w').write(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in o)); W([dict(id=i,request=R7[i]['request'],words=min(900,max(300,w(S[i])))) for i in ids],'req9.jsonl')
A=collections.defaultdict(list); P={x['id'] for x in JL('notes-pairs.jsonl')}
for f in ('aiside.jsonl','aiside-local.jsonl'):
    for x in JL(f):
        if x['way']=='n' and x['id'] not in used2 and 300<=w(x['t'])<=1000: A[x['id']].append(x)
k=sorted(A); g.shuffle(k); gp=[i for i in k if any('gpt-6' in x['writer'] for x in A[i])]; k=(gp+[i for i in k if i not in set(gp)])[:640]; c=collections.Counter(); T=[]
for i in k: q=[x for x in A[i] if 'gpt-6' in x['writer']] or A[i]; x=g.choice(q); c[x['writer']]+=1; T.append(dict(id='m|'+i,text=x['t']))
W(T,'texts9.jsonl'); print(len(ids),len(T),c)
E
cat > job8/extra3.sh <<'E'
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True DET_MODEL=Qwen/Qwen3-4B-Base; V=/root/v/bin/python
until [ -e out/texts/extra2.txt ]; do sleep 2; done
$V aino9.py req9.jsonl texts9.jsonl notes9.jsonl > n3.log 2>&1; grep -a "^NOTES\|^ART" n3.log || tail -4 n3.log; cp notes9.jsonl out/texts/; python build9.py; cp gen9.json out/texts/gen9-prompts.json
$V gen7.py /root/mn14 gen9.json out/texts/gen9.json 6 > g3.log 2>&1; grep -a ^WRITTEN g3.log || tail -4 g3.log
python -c "import json; O=json.load(open('out/texts/gen9.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('g9.json','w'))"
python det.py score /root/w8 g9.json out/texts/w8-gen9.json 2>&1 | grep ^SCORED
$V notes9.py gn.json out/texts/gen9.json > n4.log 2>&1; grep -a ^NOTES n4.log || tail -4 n4.log
python det.py score /root/w8n gn.json out/texts/w8n-gen9.json 2>&1 | grep ^SCORED; echo done > out/texts/extra3.txt
E
bash -n job8/extra3.sh
(cd /tmp && rm -rf d9 && mkdir d9 && cd d9 && cp ~/claude-work/hip-test/run3/job8/build9.py ~/claude-work/hip-test/run3/job8/build8h.py . && head -50 /mnt/hdd/home/joel/claude-train/run8b/out/texts/notes8.jsonl > notes9.jsonl && python3 build9.py && python3 -c "import json; Q=json.load(open('gen9.json')); k=list(Q)[3]; print(k, Q[k][:400])")
for f in aino9.py build9.py build8h.py req9.jsonl texts9.jsonl extra3.sh; do timeout 100 python3 look3.py run8b put job8/$f /root/job/$f 2>&1 | tail -1; done
timeout 40 python3 look3.py run8b 'cd /root/job; (setsid nohup bash extra3.sh > extra3.log 2>&1 < /dev/null &); sleep 1; pgrep -fa extra | head -4; cat extra2.log; ls out/texts | tr "\n" " "' 2>&1 | tail -6
