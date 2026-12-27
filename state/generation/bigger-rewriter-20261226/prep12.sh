set -e
cd ~/claude-work/hip-test/run3; H=/mnt/hdd/home/joel/claude-train; mkdir -p job12/out/texts job12/q; cp job11/{gen7.py,det.py,notes7.py,merge10.py,cont14.py,mend12.py} job12/; ln -sfn $H/late10 job12late; cp mend-in.json job12/mend-in.json
python3 - <<'E'
import json, re, collections, random
# requests a user would type; six drafts come from Claude Haiku (test inputs only), six are written on the machine by gpt-oss-120b
R = {'F01': 'Write a blog post of about 700 words on how to start a vegetable garden on a balcony, for beginners in the city.', 'F02': 'Write an article of about 700 words on why sleep matters for students and how they can sleep better.', 'F03': 'Write an 800-word guide for small companies on how to onboard new employees who work remotely.', 'F04': 'Write a balanced article of about 700 words on the pros and cons of buying an electric car for a family.', 'F05': 'Write a blog post of about 700 words on how to prepare for a job interview.', 'F06': 'Write an article of about 700 words on how tea became the national drink of Britain, for a general audience.'}
json.dump(R, open('job12/requests.json', 'w'), indent=0)
# beginnings of the tries we already have, for the drafts that still have no Human version: about 200 words, whole paragraphs
hard = ('nb|B003', 'nb|N3', 'model|cc-9f7e9b65a1be6a', 'model|cc-1893da80266268', 'model|cc-69394d8774760a'); H = '/mnt/hdd/home/joel/claude-train/'; J = lambda f: json.load(open(f)); Q = {}
for f, tag in (('run10/out/texts/many10.json', 'many10'), ('run10/out/texts/half10.json', 'half10'), ('run11/out/texts/shapes11.json', 'shapes11')):
    for k, v in J(H + f).items():
        if not k.endswith(hard): continue
        for i, x in enumerate(v):
            t = x['t']; c = 0
            for m in re.finditer(r'\n+|$', t):
                n = len(t[:m.start()].split())
                if n >= 150: c = m.start(); break
            o = t[:c].rstrip()
            if 150 <= len(o.split()) <= 320 and x['ended']: Q['open|%s|%s#%d' % (tag, k, i)] = o
json.dump(Q, open('job12/open12.json', 'w'), ensure_ascii=False); print('beginnings', len(Q), collections.Counter(re.sub('#.*', '', k).split('|')[-1] for k in Q))
E
cat > job12/first12.py <<'E'
# the big open model, loaded once: writes six drafts the way an assistant does, and repairs the texts that read Human, change by change
import json, os, re, sys
from mend12 import P, A, B, apply
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    m = LLM(sys.argv[1], gpu_memory_utilization=.92, max_model_len=16000, seed=5, max_num_seqs=64); R = json.load(open('requests.json')); K = list(R)
    X = m.chat([[dict(role='user', content=R[k])] for k in K], SamplingParams(temperature=1.0, top_p=1.0, max_tokens=5000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); json.dump({k: x.outputs[0].text.split('assistantfinal')[-1].strip() for k, x in zip(K, X)}, open('out/texts/drafts12.json', 'w'), ensure_ascii=False); print('DRAFTS', len(K), [len(x.outputs[0].text.split()) for x in X], flush=True)
    I = json.load(open('mend-in.json')); J = [(k, v) for k in I if I[k].get('lists') for v in 'ab']; li = lambda x: '\n'.join('- ' + str(z) for z in x or []) or '- nothing'; n = 4; O = {}; bad = 0
    M = [[dict(role='user', content=P % (A if v == 'a' else B, I[k]['draft'], I[k]['text'], li(I[k]['lists'].get('wrong')), li(I[k]['lists'].get('facts added')), '\nMISSING\n' + li(I[k]['lists'].get('missing')) if v == 'b' else ''))] for k, v in J]
    for (k, v), r in zip(J, m.chat(M, SamplingParams(n=n, temperature=.7, top_p=.95, max_tokens=9000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'})):
        for i, o in enumerate(r.outputs):
            s = re.search(r'\[.*\]', o.text.split('assistantfinal')[-1], re.S)
            try: E = json.loads(s.group(0)); assert isinstance(E, list)
            except Exception: bad += 1; continue
            new, log = apply(I[k]['text'], [e for e in E if isinstance(e, dict)]); O['mend%s|%s~%d' % (v, k, i)] = dict(text=new, log=log)
    json.dump(O, open('out/texts/mend12.json', 'w'), ensure_ascii=False); json.dump({k: x['text'] for k, x in O.items()}, open('d12.json', 'w'), ensure_ascii=False); print('MENDED', len(O), 'of', len(J) * n, 'unreadable', bad, 'changes', sum(len(x['log']) for x in O.values()), 'not found', sum(not e['applied'] for x in O.values() for e in x['log']), flush=True)
E
cat > job12/build12.py <<'E'
# notes of the fresh drafts become prompts: v0 as they come, v3 without the last general remarks, in another order, many asides
import json, re, random
D = json.load(open('drafts-all.json')); N = {x['id']: x for x in map(json.loads, open('notes12.jsonl'))}; g = random.Random(12); w = lambda t: len(t.split()); Q = {}
def mix(L):
    B = []; i = 0
    while i < len(L): k = g.randint(3, 6); B.append(L[i:i + k]); i += k
    g.shuffle(B); return [s for b in B for s in b]
def head(req, notes, co, n): return '<request>\n%s\n</request>\n<settings>explain: many; colour: %s; words: about %d</settings>\n<notes>\n%s\n</notes>\n\n<target_text>\n' % (req, co, n, '\n'.join('- ' + s for s in notes))
for k, t in D.items():
    if k not in N: print('NO NOTES', k); continue
    L = [s for _, s in N[k]['notes']]; n = max(300, round(w(t) / 50) * 50); Q['v0|fresh|' + k] = head(N[k]['request'], L, 'some', n); Q['v3|fresh|' + k] = head(N[k]['request'], mix(L[:-max(2, round(len(L) * .15))]), 'many', round(n * .9 / 50) * 50)
json.dump(Q, open('fresh12.json', 'w'), ensure_ascii=False); json.dump(Q, open('out/texts/fresh12-prompts.json', 'w'), ensure_ascii=False); print('PROMPTS', len(Q), flush=True)
E
cat > job12/job.sh <<'E'
# 28 Dec: twelve fresh drafts go the whole way: notes, tries, the best one is read, the Human beginning is kept and the writer goes on from there. Passing texts are repaired by a big open model, change by change.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts q; B=Qwen/Qwen3-14B-Base; V=${V:-/root/v/bin/python}; M=${M:-/root}; export MERGE_BASE=$B WHOLE=1
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; print(d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf']))" 2>/dev/null; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer 2>/dev/null || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
(get openai/gpt-oss-120b > l1; get openai/gpt-oss-20b > l2; get Qwen/Qwen3-4B-Base > l3) & get $B > l4; [ -s l4 ] || bad download; say "writer's base there"
else for i in 1 2 3 4; do echo ok > l$i; done; echo ok > vready; fi
is(){ until [ -s $1 ]; do sleep 3; done; }; at(){ until [ -s $1/adapter_model.safetensors ]; do sleep 3; done; }
(at n14; at zp1; at zp2; CUDA_VISIBLE_DEVICES= python merge10.py $M/half n14 zp1 zp2:0.4 > m2.log 2>&1; echo done > merged2) &
is vready; is l1; $V first12.py $(tail -1 l1) > f1.log 2>&1; grep -a "^DRAFTS\|^MENDED" f1.log || { tail -5 f1.log; bad first; }; say "MENDED"
python - <<'P'
import json
D = json.load(open('haiku12.json')); D.update(json.load(open('out/texts/drafts12.json'))); json.dump(D, open('drafts-all.json', 'w'), ensure_ascii=False); json.dump(D, open('out/texts/drafts-all.json', 'w'), ensure_ascii=False)
open('texts12.jsonl', 'w').write(''.join(json.dumps(dict(id=k, text=t), ensure_ascii=False) + '\n' for k, t in D.items())); print('FRESH', len(D))
P
is l2; NMOD=$(tail -1 l2) $V notes7.py texts12.jsonl notes12.jsonl > n1.log 2>&1; [ -s notes12.jsonl ] || { tail -4 n1.log; bad notes; }; cp notes12.jsonl out/texts/; python build12.py || bad build
is merged2; grep -a "^MERGED" m2.log || { tail -3 m2.log; bad merge; }
at w8; is l3; export DET_MODEL=Qwen/Qwen3-4B-Base; for f in d12:w8-mend12 open12:w8-open12; do python det.py score w8 ${f%:*}.json out/texts/${f#*:}.json 2>&1 | grep ^SCORED || bad score; done; say "REPAIRS SCORED"
$V gen7.py $M/half fresh12.json out/texts/fresh12.json ${N:-40} > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad gen; }
flat(){ python -c "import json; O=json.load(open('out/texts/$1.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))"; python det.py score w8 flat.json out/texts/w8-$1.json 2>&1 | grep ^SCORED || echo "NOT SCORED $1"; }
flat fresh12; echo "JOB READY"
# then it waits for beginnings to go on from (q/NAME.json), one after the other
until [ -e q/STOP ]; do for f in q/*.json; do [ -e "$f" ] || continue; n=$(basename $f .json); [ -e q/$n.done ] && continue; $V cont14.py $M/half $f out/texts/$n.json 96 > c-$n.log 2>&1; grep -a "^WENT ON" c-$n.log || tail -4 c-$n.log; flat $n; echo done > q/$n.done; say "QUEUE $n done"; done; sleep 3; done
E
bash -n job12/job.sh; ls -la job12 | awk '{print $5,$9}'
