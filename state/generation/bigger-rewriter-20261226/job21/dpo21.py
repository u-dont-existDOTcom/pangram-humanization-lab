# the writer learns from pairs of its own tries which one is better (direct preference optimization, Rafailov and others 2023), held to the wording it already has.   python dpo21.py MERGED_WRITER pairs21.jsonl OUT [--lr 5e-5 --beta .1 --keep .15 --accum 8 --rank 32]
import argparse, json, math, os, random, time, torch
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer, get_cosine_schedule_with_warmup
p = argparse.ArgumentParser(); A = p.add_argument; A('model'); A('data'); A('out'); A('--lr', type=float, default=5e-5); A('--beta', type=float, default=.1); A('--keep', type=float, default=.15); A('--accum', type=int, default=8); A('--rank', type=int, default=32); A('--epochs', type=int, default=1); A('--longest', type=int, default=3000); a = p.parse_args()
torch.manual_seed(21); g = torch.cuda.is_available(); dev = 'cuda' if g else 'cpu'; tok = AutoTokenizer.from_pretrained(a.model); END = '\n</target_text>'
def ids(x, s): q = tok(x['prompt'])['input_ids']; t = tok(x[s].strip() + END, add_special_tokens=False)['input_ids']; return q + t, len(q)
R = [json.loads(l) for l in open(a.data)]; D = [(ids(x, 'chosen'), ids(x, 'rejected')) for x in R]; D = [d for d in D if max(len(d[0][0]), len(d[1][0])) <= a.longest]; held = D[:max(2, min(48, len(D) // 12))]; D = D[len(held):]; print('pairs', len(R), 'train', len(D), 'held out', len(held), 'mean tokens', sum(len(d[0][0]) + len(d[1][0]) for d in D) // (2 * len(D)), flush=True)
m = AutoModelForCausalLM.from_pretrained(a.model, torch_dtype=torch.bfloat16 if g else torch.float32, attn_implementation='sdpa').to(dev); m.config.use_cache = False
m = get_peft_model(m, LoraConfig(r=a.rank, lora_alpha=a.rank, lora_dropout=0., bias='none', task_type='CAUSAL_LM', target_modules=['q_proj', 'k_proj', 'v_proj', 'o_proj', 'gate_proj', 'up_proj', 'down_proj'])); m.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant': False}); m.enable_input_require_grads()
P = [x for x in m.parameters() if x.requires_grad]
for x in P: x.data = x.data.float()
def lp(s):   # log-likelihood of the article after the notes, and its length
    x, q = s; t = torch.tensor([x], device=dev)
    with torch.autocast(dev, dtype=torch.bfloat16, enabled=g): z = m(input_ids=t, logits_to_keep=len(x) - q + 1).logits[:, :-1]
    return -torch.nn.functional.cross_entropy(z.float().reshape(-1, z.shape[-1]), t[0, q:], reduction='sum'), len(x) - q
def ref(s):
    with torch.no_grad(), m.disable_adapter(): return lp(s)[0]
def test():
    m.eval(); r = []
    with torch.no_grad():
        for c, x in held: a1, n = lp(c); b1, k = lp(x); a0, b0 = ref(c), ref(x); r.append((float((a1 - b1) - (a0 - b0)), float(a1 - a0) / n, float(b1 - b0) / k))
    m.train(); return dict(right=round(sum(x[0] > 0 for x in r) / len(r), 2), margin=round(sum(x[0] for x in r) / len(r), 1), better_a_word=round(sum(x[1] for x in r) / len(r), 3), worse_a_word=round(sum(x[2] for x in r) / len(r), 3))
def save(n):
    from safetensors.torch import load_file, save_file
    os.makedirs(n, exist_ok=True); m.save_pretrained(n); f = n + '/adapter_model.safetensors'; save_file({k: v.to(torch.bfloat16).contiguous() for k, v in load_file(f).items()}, f, metadata={'format': 'pt'}); json.dump(dict(args=vars(a), log=L), open(n + '/training.json', 'w'), indent=1)
steps = math.ceil(len(D) * a.epochs / a.accum); O = torch.optim.AdamW(P, lr=a.lr, weight_decay=0.); H = get_cosine_schedule_with_warmup(O, max(2, steps // 15), int(steps * 1.1)); L = []; t0 = time.time(); m.train(); i = 0; rng = random.Random(21); cur = []; order = [k for _ in range(a.epochs) for k in rng.sample(range(len(D)), len(D))]
for e, k in enumerate(order, 1):
    c, x = D[k]; r0, x0 = ref(c), ref(x); r1, n = lp(c); x1, _ = lp(x); d = (r1 - x1) - (r0 - x0); dpo = -torch.nn.functional.logsigmoid(a.beta * d); loss = dpo - a.keep * r1 / n; (loss / a.accum).backward(); cur.append((float(dpo), float(d) > 0, float(d), float(r1 - r0) / n))
    if e % a.accum == 0 or e == len(order):
        gn = float(torch.nn.utils.clip_grad_norm_(P, 1.)); O.step(); H.step(); O.zero_grad(set_to_none=True); i += 1
        if i % 5 == 0 or e == len(order): b = [sum(z[q] for z in cur) / len(cur) for q in range(4)]; L.append(dict(step=i, loss=round(b[0], 3), right=round(b[1], 2), margin=round(b[2], 1), better_a_word=round(b[3], 3), grad=round(gn, 2), s=round(time.time() - t0))); print('step', i, 'of', steps, L[-1], flush=True); cur = []
        if i in (steps // 2, steps) or e == len(order): z = test(); L.append(dict(step=i, held=z)); print('HELD OUT step', i, z, flush=True); save(a.out + ('-half' if i == steps // 2 and e != len(order) else ''))
print('LEARNED', a.out, round(time.time() - t0), 's', flush=True)
