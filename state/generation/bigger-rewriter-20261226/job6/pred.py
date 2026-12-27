# how guessable is what a text says? the untrained 14B reads the request, then the text: how likely each word, with the request and without it   python pred.py IN.json OUT.json
import json, sys, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
M = 'Qwen/Qwen3-14B-Base'; D = json.load(open(sys.argv[1])); tok = AutoTokenizer.from_pretrained(M); m = AutoModelForCausalLM.from_pretrained(M, torch_dtype=torch.bfloat16, device_map='cuda').eval(); O = {}
def nll(pre, t):
    p = tok(pre, add_special_tokens=False)['input_ids'] if pre else [tok.eos_token_id or tok.pad_token_id]; x = tok(t, add_special_tokens=False)['input_ids'][:1600]; i = torch.tensor([p + x], device='cuda')
    with torch.no_grad(): z = torch.log_softmax(m(i).logits[0, len(p) - 1:-1].float(), -1)
    return -z.gather(1, i[0, len(p):][:, None])[:, 0]
for k, v in D.items():
    a = nll('', v['text']); b = nll('Request: ' + v['pre'] + '\n\nArticle:\n\n', v['text']); h = b[len(b) // 5:]; O[k] = dict(alone=a.mean().item(), asked=b.mean().item(), asked_rest=h.mean().item(), words=len(v['text'].split()), hard=(b > 6).float().mean().item(), total=b.sum().item())
json.dump(O, open(sys.argv[2], 'w')); print('PREDICTED', len(O), flush=True)
