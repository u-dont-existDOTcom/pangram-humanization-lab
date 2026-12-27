# can anything we may use tell the texts Pangram calls Human from the others?  Scores without any training: how likely each text is to a base model, to its chat version, to our own 14B, and the ratios between them.   python sig.py LABELS.json OUT.json
import json, math, sys, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
L = json.load(open(sys.argv[1])); K = list(L); S = {k: {} for k in K}
def lp(mod, name, keep=False, pre=''):
    tok = AutoTokenizer.from_pretrained(mod); m = AutoModelForCausalLM.from_pretrained(mod, torch_dtype=torch.bfloat16, device_map='cuda').eval(); R = {}
    for k in K:
        p = tok(pre, add_special_tokens=False)['input_ids'] if pre else [tok.eos_token_id or tok.pad_token_id]; x = tok(L[k]['text'], add_special_tokens=False)['input_ids'][:1500]; i = torch.tensor([p + x], device='cuda')
        with torch.no_grad(): z = m(i).logits[0, len(p) - 1:-1].float()
        q = torch.log_softmax(z, -1); y = i[0, len(p):]; l = q.gather(1, y[:, None])[:, 0]; e = (q.exp() * q).sum(-1); v = (q.exp() * q * q).sum(-1) - e * e; rk = (q > l[:, None]).sum(-1).float()
        S[k][name + ' nll'] = -l.mean().item(); S[k][name + ' curve'] = ((l - e).sum() / v.sum().sqrt()).item(); S[k][name + ' first'] = (rk == 0).float().mean().item(); S[k][name + ' beyond100'] = (rk >= 100).float().mean().item(); S[k][name + ' sd'] = l.std().item()
        w = l.unfold(0, min(60, len(l)), 30).mean(-1); S[k][name + ' easiest'] = -w.max().item(); S[k][name + ' hardest'] = -w.min().item()
        if keep: R[k] = q.half().cpu()
    print('SCORED', name, flush=True); del m; torch.cuda.empty_cache(); return R
A = lp('Qwen/Qwen3-4B-Base', '4B base', True)
tok = AutoTokenizer.from_pretrained('Qwen/Qwen3-4B'); m = AutoModelForCausalLM.from_pretrained('Qwen/Qwen3-4B', torch_dtype=torch.bfloat16, device_map='cuda').eval()
for k in K:   # Binoculars: how surprising the text is against how surprising one model's guesses are to the other
    x = tok(L[k]['text'], add_special_tokens=False)['input_ids'][:1500]; i = torch.tensor([[tok.eos_token_id] + x], device='cuda')
    with torch.no_grad(): q = torch.log_softmax(m(i).logits[0, :-1].float(), -1)
    b = A[k].cuda().float(); y = i[0, 1:]; ppl = -q.gather(1, y[:, None]).mean(); S[k]['binoculars base-chat'] = (ppl / -(b.exp() * q).sum(-1).mean()).item(); S[k]['binoculars chat-base'] = (-b.gather(1, y[:, None]).mean() / -(q.exp() * b).sum(-1).mean()).item(); S[k]['chat minus base'] = (q.gather(1, y[:, None]).mean() - b.gather(1, y[:, None]).mean()).item()
del m, A; torch.cuda.empty_cache(); print('SCORED binoculars', flush=True)
lp('Qwen/Qwen3-14B-Base', '14B base'); lp('/root/m14d', 'our 14B', pre='<target_text>\n')
for k in K: S[k]['our 14B minus base'] = S[k]['14B base nll'] - S[k]['our 14B nll']
json.dump(S, open(sys.argv[2], 'w')); print('SIGNALS WRITTEN', len(K), flush=True)
