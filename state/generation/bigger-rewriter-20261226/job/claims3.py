# claim check in two steps, for an open model: the source's claims are listed once, then every rewrite is held against that list, claim by claim.   EFFORT=low python claims3.py PAIRS.json OUT.json [MODEL]      OUT {key:[claims different, broken places] or null}
import json, os, re, sys
LIST = """List every claim the text makes, one short line each: every fact, number, name, date, condition, reason, opinion, example, piece of advice and degree of certainty ("may", "often"). Split sentences that make several claims. Don't list how the text is built. Reply with JSON only: {{"claims":["..."]}}

{a}"""
HOLD = """Below are the claims of a text A, numbered, and a text B that is meant to say the same in other words.
For every claim say whether B makes it: "k" kept (the same thing in any words), "c" changed (B says something different, stronger, weaker or vaguer about it), "m" missing.
Then list what B claims that is in none of A's claims (facts, examples, experiences, advice, opinions; not introductions or filler), and B's broken places: ungrammatical, garbled or cut-off sentences, words that don't exist, statements that make no sense, spelling mistakes. Plain, casual or loose wording is not broken.
Reply with JSON only: {{"claims":{{"1":"k","2":"c",...}},"added":["..."],"broken":["..."]}}

Claims of A
{l}

Text B
{b}"""
def js(t):
    t = t.split('assistantfinal', 1)[1] if 'assistantfinal' in t else t; m = re.search(r'\{.*\}', t, re.S)
    try: return json.loads(m.group(0))
    except Exception: return None
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    P = json.load(open(sys.argv[1])); mod = sys.argv[3] if len(sys.argv) > 3 else 'openai/gpt-oss-20b'; eff = os.environ.get('EFFORT', 'low'); kw = {'chat_template_kwargs': {'reasoning_effort': eff}} if 'oss' in mod else {'chat_template_kwargs': {'enable_thinking': False}} if 'Qwen3' in mod else {}
    m = LLM(mod, gpu_memory_utilization=.9, max_model_len=9000, seed=1, enable_prefix_caching=True); ask = lambda Q, n: [js(x.outputs[0].text) for x in m.chat([[dict(role='user', content=q)] for q in Q], SamplingParams(temperature=0, max_tokens=n), use_tqdm=False, **kw)]
    A = sorted({v[0] for v in P.values()}); C = {a: [str(c) for c in (j or {}).get('claims') or []] for a, j in zip(A, ask([LIST.format(a=a) for a in A], 4000))}; print('LISTED', sum(bool(c) for c in C.values()), 'of', len(A), 'claims a source %.1f' % (sum(map(len, C.values())) / len(A)), flush=True)
    K = [k for k in P if C[P[k][0]]]; J = ask([HOLD.format(l='\n'.join('%d. %s' % (i, c) for i, c in enumerate(C[P[k][0]], 1)), b=P[k][1]) for k in K], 5000); R = {k: None for k in P}
    for k, j in zip(K, J):
        try: s = j['claims']; n = len(C[P[k][0]]); R[k] = [sum(str(s.get(str(i), 'm')).lower()[:1] != 'k' for i in range(1, n + 1)) + len(j.get('added') or []), len(j.get('broken') or [])]
        except Exception: pass
    json.dump(R, open(sys.argv[2], 'w')); ok = [v for v in R.values() if v]; print('CHECKED', len(ok), 'of', len(P), 'claims different %.1f broken %.1f' % (sum(v[0] for v in ok) / max(1, len(ok)), sum(v[1] for v in ok) / max(1, len(ok))), flush=True)
