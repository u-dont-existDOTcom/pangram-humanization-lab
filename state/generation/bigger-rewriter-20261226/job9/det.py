# a detector of our own: people's texts against ChatGPT's and against our own rewriter's. No Pangram reading goes in.
#   python det.py train DATA.jsonl OUT [--start ADAPTER] [--steps N]     DATA: {"t":text,"y":1 person / 0 model,"g":group,"id":...}
#   python det.py score ADAPTER IN.json OUT.json                         IN: {key:text}  OUT: {key:[whole, lowest stretch of about 90 words]}
import collections, json, os, random, re, sys, torch
from torch.nn.functional import binary_cross_entropy_with_logits as bce
from transformers import AutoModelForSequenceClassification, AutoTokenizer, get_cosine_schedule_with_warmup
from peft import LoraConfig, PeftModel, get_peft_model
M = os.environ.get('DET_MODEL', 'Qwen/Qwen3-1.7B-Base'); g = torch.cuda.is_available(); dt = torch.bfloat16 if g else torch.float32; dev = 'cuda' if g else 'cpu'
def norm(t):
    t = re.sub('[\u2018\u2019]', "'", re.sub('[\u201c\u201d]', '"', t)); t = re.sub(r'\s*[\u2014\u2013]\s*', ' - ', t).replace('\u2026', '...')
    t = re.sub(r'https?://\S+|www\.\S+', '', t); t = re.sub(r'[ \t\u00a0]+', ' ', t); return '\n\n'.join(p.strip() for p in t.split('\n') if p.strip())
def run(t, rng):   # a stretch of whole paragraphs, from a short one to the whole text
    P = norm(t).split('\n\n'); want = rng.choice([80, 150, 250, 400, 9999, 9999]); out = []; n = 0
    if want == 9999: return '\n\n'.join(P)
    i = rng.randrange(len(P))
    for p in P[i:]:
        out.append(p); n += len(p.split())
        if n >= want: break
    while n < min(60, want) and i > 0: i -= 1; out.insert(0, P[i]); n += len(P[i].split())
    return '\n\n'.join(out)
tok = AutoTokenizer.from_pretrained(M); tok.pad_token = tok.pad_token or tok.eos_token; tok.padding_side = 'right'
amp = lambda: torch.autocast(dev, dtype=torch.bfloat16, enabled=g)
def load(ad=None, train=False):
    m = AutoModelForSequenceClassification.from_pretrained(M, num_labels=1, torch_dtype=dt, attn_implementation='sdpa'); m.config.pad_token_id = tok.pad_token_id; m.config.use_cache = False
    if ad: m = PeftModel.from_pretrained(m, ad, is_trainable=train)
    else: m = get_peft_model(m, LoraConfig(r=32, lora_alpha=32, lora_dropout=.05, task_type='SEQ_CLS', target_modules=['q_proj', 'k_proj', 'v_proj', 'o_proj', 'gate_proj', 'up_proj', 'down_proj'], modules_to_save=['score']))
    return m.to(dev)
def batches(L, size): I = sorted(range(len(L)), key=lambda i: len(L[i])); return [I[i:i + size] for i in range(0, len(I), size)]
@torch.no_grad()
def score(m, T, bs=16):
    m.eval(); S = [0.0] * len(T)
    for B in batches(T, bs):
        x = tok([T[i] for i in B], return_tensors='pt', padding=True, truncation=True, max_length=1400).to(dev)
        with amp(): v = m(**x).logits.float().squeeze(-1).tolist()
        for i, z in zip(B, v): S[i] = z
    return S
def auc(p, n):
    if not p or not n: return None
    a = sorted([(v, 1) for v in p] + [(v, 0) for v in n]); s = sum(k * y for k, (v, y) in enumerate(a, 1)); return round((s - len(p) * (len(p) + 1) / 2) / (len(p) * len(n)), 3)
if __name__ == '__main__':
    A = sys.argv
    if A[1] == 'score':
        m = load(A[2]); D = json.load(open(A[3])); K = list(D); T = [norm(D[k]) or '.' for k in K]; W = score(m, T); parts = []; own = []
        if os.environ.get('WHOLE'): json.dump({k: [round(v, 3)] for k, v in zip(K, W)}, open(A[4], 'w')); print('SCORED', len(K), flush=True); raise SystemExit
        for i, t in enumerate(T):
            q = []; c = []
            for p in t.split('\n\n'):
                c.append(p)
                if sum(len(x.split()) for x in c) >= 90: q.append('\n\n'.join(c)); c = []
            for x in q or [t]: parts.append(x); own.append(i)
        lo = {}
        for i, v in zip(own, score(m, parts)): lo[i] = min(lo.get(i, 99), v)
        json.dump({k: [round(W[i], 3), round(lo[i], 3)] for i, k in enumerate(K)}, open(A[4], 'w')); print('SCORED', len(K), flush=True); raise SystemExit
    data, out = A[2:4]; st = A[A.index('--start') + 1] if '--start' in A else None; steps = int(A[A.index('--steps') + 1]) if '--steps' in A else 0
    R = [json.loads(l) for l in open(data)]; rng = random.Random(7); ids = sorted({r['id'] for r in R}); rng.shuffle(ids); held = set(ids[:max(8, len(ids) // 25)])
    tr = [r for r in R if r['id'] not in held]; te = [r for r in R if r['id'] in held]; pos = [r for r in tr if r['y']]; neg = [r for r in tr if not r['y']]; rng.shuffle(pos); rng.shuffle(neg); n = min(len(pos), len(neg))
    S = [(run(r['t'], rng), r['y']) for r in pos[:n] + neg[:n]]; S = [s for s in S if len(s[0].split()) >= 25]; print('train', len(S), 'held-out texts', len(te), dict(collections.Counter(r['g'] for r in R)), flush=True)
    m = load(st, True); m.train()
    if g: m.base_model.model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant': False}); m.enable_input_require_grads()
    par = [p for p in m.parameters() if p.requires_grad]
    for p in par: p.data = p.data.float()
    B = batches([s[0] for s in S], 16); rng.shuffle(B); B = B[:steps] if steps else B
    o = torch.optim.AdamW(par, lr=5e-5 if st else 1e-4, weight_decay=.01); sch = get_cosine_schedule_with_warmup(o, max(1, len(B) // 20), len(B)); z = []
    for k, b in enumerate(B, 1):
        x = tok([S[i][0] for i in b], return_tensors='pt', padding=True, truncation=True, max_length=1400).to(dev); y = torch.tensor([float(S[i][1]) for i in b], device=dev)
        with amp(): l = bce(m(**x).logits.float().squeeze(-1), y * .96 + .02)
        l.backward(); torch.nn.utils.clip_grad_norm_(par, 1.0); o.step(); sch.step(); o.zero_grad(); z.append(l.item())
        if k % 50 == 0 or k == len(B): print('step', k, '/', len(B), 'loss %.3f' % (sum(z[-50:]) / len(z[-50:])), flush=True)
    m.save_pretrained(out); s = score(m, [norm(r['t']) for r in te]); p = [v for v, r in zip(s, te) if r['y']]
    rep = {q: auc(p, [v for v, r in zip(s, te) if r['g'] == q]) for q in sorted({r['g'] for r in te if not r['y']})}
    print('HELD OUT, person against', rep, 'middle score of people %.2f' % sorted(p)[len(p) // 2], flush=True); json.dump(rep, open(out + '/heldout.json', 'w'))
