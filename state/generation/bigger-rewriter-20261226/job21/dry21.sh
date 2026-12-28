# trial of the learning step on the laptop: a tiny model with random weights, twenty invented ratings, all three scripts one after the other
H=/mnt/hdd/home/joel/claude-train; D=/tmp/dry21; rm -rf $D; mkdir -p $D/out/texts; cp ~/claude-work/hip-test/run3/job21/* $D/; cd $D; export HF_HOME=$H/hf HF_HUB_OFFLINE=1; PY=$H/env/bin/python
$PY - <<'E'
import json, random, torch, glob
from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer
s = glob.glob('/mnt/hdd/home/joel/claude-train/hf/hub/models--Qwen--Qwen3-0.6B-Base/snapshots/*')[0]; c = AutoConfig.from_pretrained(s); c.num_hidden_layers = 2; c.hidden_size = 64; c.intermediate_size = 128; c.num_attention_heads = 4; c.num_key_value_heads = 2; c.head_dim = 16; c.layer_types = c.layer_types[:2] if getattr(c, 'layer_types', None) else None
AutoModelForCausalLM.from_config(c).save_pretrained('tiny'); AutoTokenizer.from_pretrained(s).save_pretrained('tiny')
O = json.load(open('/mnt/hdd/home/joel/claude-train/run18/out/texts/n16x.json')); Q = json.load(open('gen21.json')); g = random.Random(1); F = open('out/texts/tries21.jsonl', 'w'); a = {}; src = list(O.values())
import re
N = {}
for k, v in list(zip(Q, src))[:30]:
    n = sum(len(x['t'].split()) for x in v[:10]) // 10; N[k] = re.sub(r'words: about \d+', 'words: about %d' % n, Q[k]); F.write(json.dumps(dict(k=k, tries=v[:10])) + '\n'); a.update({'%s#%d' % (k, i): [g.gauss(0, 2)] for i in range(10)})
F.close(); json.dump({**Q, **N}, open('gen21.json', 'w')); json.dump(a, open('out/texts/w16-tries21.json', 'w')); json.dump({k: [g.gauss(0, 2)] for k in a}, open('out/texts/w8-tries21.json', 'w'))
E
mkdir -p fake/vllm; cat > fake/vllm/__init__.py <<'E'
import types, random
class SamplingParams:
    def __init__(s, **k): s.__dict__.update(k)
class LLM:
    def __init__(s, *a, **k): pass
    def chat(s, X, sp, **k): return [types.SimpleNamespace(outputs=[types.SimpleNamespace(text='analysis...assistantfinalclear: %d\nsenseless: %d\nwrong: 0\ninvented: %d\nmissing: 2\ntwice: 0' % (random.choice([5, 7, 8, 9]), random.choice([0, 1, 4]), random.choice([0, 0, 1, 5])))]) for x in X]
E
PYTHONPATH=fake $PY judge21.py x && PYTHONPATH=. $PY pairs21.py pairs21.jsonl && head -c 300 pairs21.jsonl && echo && $PY dpo21.py tiny pairs21.jsonl out/n21 --lr 1e-3 --accum 4 --rank 4 && ls out/n21 out/n21-half
