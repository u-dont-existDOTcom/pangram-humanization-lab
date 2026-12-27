# runs a whole job.sh on the laptop with stand-ins for the GPU parts, so that a missing file or a wrong name shows before a machine is rented.   bash dry8.sh
D=/tmp/dry8; rm -rf $D; mkdir -p $D/fake/vllm $D/bin $D/n14; cd ~/claude-work/hip-test/run3; cp -r job8/. $D/; rm -rf $D/out; echo x > $D/n14/adapter_model.safetensors
cat > $D/fake/vllm/__init__.py <<'E'
import types
class SamplingParams:
    def __init__(s, **k): s.__dict__.update(k)
def C(t): return types.SimpleNamespace(text=t, finish_reason='stop')
class LLM:
    def __init__(s, *a, **k): pass
    def chat(s, X, sp, **k):
        return [types.SimpleNamespace(outputs=[C('request: Write about it.\n' + '\n'.join('point: thing %d' % i for i in range(9)) if x[0]['content'].startswith('Take notes') else 'word ' * 300)]) for x in X]
    def generate(s, X, sp, **k): return [types.SimpleNamespace(outputs=[C('text words here ' * 60) for _ in range(getattr(sp, 'n', 1))]) for x in X]
E
cat > $D/det.py <<'E'
import sys, json, os
A = sys.argv
if A[1] == 'score': D = json.load(open(A[3])); assert all(isinstance(v, str) for v in D.values()); json.dump({k: [0, 0] for k in D}, open(A[4], 'w')); print('SCORED', len(D))
else:
    R = [json.loads(l) for l in open(A[2])]; assert all(set(r) >= {'t', 'y', 'g', 'id'} for r in R); os.makedirs(A[3]); open(A[3] + '/adapter_model.safetensors', 'w').write('x'); open(A[3] + '/heldout.json', 'w').write('{}'); print('train', len(R), sum(r['y'] for r in R)); print('HELD OUT ok')
E
echo "print('MERGED ok')" > $D/merge.py; ln -s $(which python3) $D/bin/python; sed "s#cd /root/job;#cd $D;#" job8/job.sh > $D/job.sh; grep -c "/root/job" $D/job.sh
cd $D && DRY=1 V=python3 W8=$D/w8 PYTHONPATH=$D/fake PATH=$D/bin:$PATH timeout 100 bash job.sh; ls -la out/texts out/w8 out/w8n | awk '{print $5,$9}'
python3 -c "
import json; Q=json.load(open('gen8.json')); print(len(Q)); k=[k for k in Q if k[0]=='p'][0]; print(Q[k][:700]); print(len(json.load(open('labnotes8.json'))))"
