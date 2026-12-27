# runs a whole job.sh on the laptop with stand-ins for the GPU parts, so that a missing file or a wrong name shows before a machine is rented.   bash dry8.sh JOBDIR
J=${1:-job8}; D=/tmp/dry-$J; rm -rf $D; mkdir -p $D/fake/vllm $D/bin $D/n14; cd ~/claude-work/hip-test/run3; cp -r $J/. $D/; rm -rf $D/out; echo x > $D/n14/adapter_model.safetensors
cat > $D/fake/vllm/__init__.py <<'E'
import types
class SamplingParams:
    def __init__(s, **k): s.__dict__.update(k)
def C(t): return types.SimpleNamespace(text=t, finish_reason='stop')
class LLM:
    def __init__(s, *a, **k): pass
    def chat(s, X, sp, **k):
        return [types.SimpleNamespace(outputs=[C('request: Write about it.\n' + '\n'.join('point: thing %d' % i for i in range(9)) if x[0]['content'].startswith('Take notes') else 'LEFT OUT\n- 1\nWRONG\n- none\nMADE UP\n- a study\nSENSELESS\n- none\nEND' if 'strict fact checker' in x[0]['content'] else 'left out: 1, 2\nwrong: 1\nmade up: 0\nsenseless: none' if x[0]['content'].startswith('An article') else 'word ' * 300)]) for x in X]
    def generate(s, X, sp, **k): return [types.SimpleNamespace(outputs=[C('text words here ' * 60) for _ in range(getattr(sp, 'n', 1))]) for x in X]
E
cat > $D/det.py <<'E'
import sys, json, os
A = sys.argv
if A[1] == 'score': D = json.load(open(A[3])); assert all(isinstance(v, str) for v in D.values()); import random; json.dump({k: [random.uniform(-6, 4)] * 2 for k in D}, open(A[4], 'w')); print('SCORED', len(D))
else:
    R = [json.loads(l) for l in open(A[2])]; assert all(set(r) >= {'t', 'y', 'g', 'id'} for r in R); os.makedirs(A[3]); open(A[3] + '/adapter_model.safetensors', 'w').write('x'); open(A[3] + '/heldout.json', 'w').write('{}'); print('train', len(R), sum(r['y'] for r in R)); print('HELD OUT ok')
E
echo "print('MERGED ok')" > $D/merge.py; echo "import sys, os; assert all(os.path.exists(a.split(':')[0] + '/adapter_model.safetensors') for a in sys.argv[2:]); print('MERGED', sys.argv[1:])" > $D/merge10.py; for a in w8 zp1 zp2; do mkdir -p $D/$a; echo x > $D/$a/adapter_model.safetensors; done; ln -s $(which python3) $D/bin/python; sed "s#cd /root/job;#cd $D;#" $J/job.sh > $D/job.sh; grep -c "/root/job" $D/job.sh
mkdir -p $D/w8n $D/w8; echo x > $D/w8n/adapter_model.safetensors; [ -e $D/dpo9.py ] && cat > $D/dpo9.py <<'E'
import sys, json, os
R = [json.loads(l) for l in open(sys.argv[2])]; assert all(set(r) >= {'prompt', 'chosen', 'rejected'} for r in R); os.makedirs(sys.argv[4]); [open(sys.argv[4] + '/' + f, 'w').write('{}') for f in ('adapter_model.safetensors', 'adapter_config.json')]; print('pairs', len(R)); print('ROUND TRAINED ok')
E
if [ $J = job8 ]; then rm -r $D/w8 $D/w8n; fi
cd $D && DRY=1 M=$D V=python3 W8=$D/w8 PYTHONPATH=$D/fake PATH=$D/bin:$PATH timeout 100 bash job.sh; ls -la out/* | awk '{print $5,$9}'
