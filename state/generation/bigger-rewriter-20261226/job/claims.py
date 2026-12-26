# the strict claim check by an open model on the rented machine (same words as before, with GPT-6 Luna).   python claims.py PAIRS.json OUT.json [MODEL]      PAIRS {key:[source, rewrite]}   OUT {key:[claims different, broken places] or null}
import json, re, sys
CHECK = """Compare two texts, A and B, claim by claim. B is meant to say what A says in other words. A claim is any fact, number, name, date, condition, reason, opinion, advice or degree of certainty. Wording, order, tone and style don't matter. An invented speaker or experience ("as an electrician myself"), a made-up example or an answer to a question nobody asked counts as added.
Then read B by itself and list its broken places: sentences that are ungrammatical, garbled or cut off, words that don't exist, statements that make no sense, and spelling mistakes. Plain, casual or loose wording is not broken.
Reply with JSON only: {{"missing":[claims in A that B lacks],"added":[claims in B that A lacks],"changed":[claims both have but that say something different],"broken":[short quotes]}}. Short lines; empty lists where there is nothing.

A
{a}

B
{b}"""
def parse(t):
    t = t.split('assistantfinal', 1)[1] if 'assistantfinal' in t else t; m = re.search(r'\{.*\}', t, re.S)
    try: j = json.loads(m.group(0)); return [sum(len(j.get(k) or []) for k in ('missing', 'added', 'changed')), len(j.get('broken') or [])]
    except Exception: return None
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    P = json.load(open(sys.argv[1])); mod = sys.argv[3] if len(sys.argv) > 3 else 'openai/gpt-oss-20b'; K = list(P); m = LLM(mod, gpu_memory_utilization=.9, max_model_len=8192, seed=1, enable_prefix_caching=True)
    X = m.chat([[dict(role='user', content=CHECK.format(a=P[k][0], b=P[k][1]))] for k in K], SamplingParams(temperature=0, max_tokens=3000), use_tqdm=False, **({'chat_template_kwargs': {'reasoning_effort': 'low'}} if 'oss' in mod else {'chat_template_kwargs': {'enable_thinking': False}} if 'Qwen3' in mod else {}))
    R = {k: parse(x.outputs[0].text) for k, x in zip(K, X)}; json.dump(R, open(sys.argv[2], 'w')); ok = [v for v in R.values() if v]; print('CHECKED', len(ok), 'of', len(K), 'claims different %.1f broken %.1f' % (sum(v[0] for v in ok) / max(1, len(ok)), sum(v[1] for v in ok) / max(1, len(ok))), flush=True)
