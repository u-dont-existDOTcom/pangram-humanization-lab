# pairs from well-written published texts, all on the rented machine, no API: the person's text -> bare notes -> an article one of five open models writes from a request and the notes -> claim check both ways -> one repair -> second check.
#   python notesl.py notes | write M | check | fix M | check2 | pairs        (GPU=share of the card for vLLM)
import collections, json, os, random, re, sys
M = ['Qwen/Qwen3-14B', 'openai/gpt-oss-20b', 'microsoft/phi-4', 'mistralai/Mistral-Small-24B-Instruct-2501', 'unsloth/gemma-3-12b-it']; J = 'openai/gpt-oss-20b'
NOTES = """Take notes on the text below so that somebody who never sees it could write a different text with exactly the same content.
"notes": every claim, fact, number, name, date, condition, reason, opinion, example, piece of advice and degree of certainty, one per line, in telegram style: a few key words, no full sentences, none of the text's phrasings (use other words wherever a word isn't a name, number or technical term). Leave out nothing and add nothing. Quotations stay word for word, marked as quotes. If the writer speaks about themselves or to somebody, note who.
"request": what a user would type to an AI assistant to get such a text, in one or two everyday sentences (kind of text, subject, for whom), without any of the facts.
Reply with JSON only: {{"request":"...","notes":["..."]}}

{t}"""
WRITE = ["{r}\n\nPlease work all of these points in and don't add any facts, examples or claims of your own. About {w} words, plain paragraphs, no headings or lists.\n\n{n}",
         "Here are my notes:\n\n{n}\n\n{r} Use everything in the notes, nothing that isn't in them. Put it in whatever order reads best. Around {w} words of running text without headings or bullet points.",
         "{r}\n\nIt has to be about {w} words, in paragraphs, no headings, no bullets. The content is fixed: every point below must be in it, and no other facts.\n\n{n}"]
CHECK = """Compare two texts, A and B, claim by claim. A claim is any fact, number, name, date, condition, reason, opinion, example, advice or degree of certainty. Wording, order, tone, style, introductions, transitions and summaries of what the text itself says don't matter.
Reply with JSON only: {{"missing":[claims in A that B lacks],"added":[claims in B that A lacks],"changed":[claims both have but that say something different; give both versions]}}. Short lines; empty lists where there is nothing.

A
{a}

B
{b}"""
FIX = """Below is an article and a list of things to put right in it. Change only what the list asks for, in the article's own manner, and keep everything else as it is. Reply with the whole article and nothing else.

To put right
{l}

Article
{b}"""
_a = sys.argv; sys.argv = ['x', 'none', '0']; import genlocal; from genlocal import tidy as tidy0; sys.argv = _a
w = lambda s: len(s.split()); JL = lambda f: [json.loads(l) for l in open(f)]; O = 'out/pairs/'; os.makedirs(O, exist_ok=True); st = sys.argv[1]
def js(t):
    t = t.split('assistantfinal', 1)[1] if 'assistantfinal' in t else t; m = re.search(r'\{.*\}', t, re.S)
    try: return json.loads(m.group(0))
    except Exception: return None
def run(mod, P, mx, eff='low', temp=0.0):
    from vllm import LLM, SamplingParams
    genlocal.mod = mod; kw = {'enable_thinking': False} if 'Qwen3' in mod else {'reasoning_effort': eff} if 'gpt-oss' in mod else None
    m = LLM(mod, gpu_memory_utilization=float(os.environ.get('GPU', '.9')), max_model_len=8192, seed=5, **({'limit_mm_per_prompt': {'image': 0}} if 'gemma' in mod else {}))
    return [x.outputs[0].text if x.outputs[0].finish_reason == 'stop' else '' for x in m.chat([[dict(role='user', content=p)] for p in P], SamplingParams(temperature=temp, top_p=.95, max_tokens=mx, seed=5), use_tqdm=False, **({'chat_template_kwargs': kw} if kw else {}))]
def save(f, L): open(O + f, 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in L)); print('WROTE', f, len(L), flush=True)
d = lambda c: sum(len(c.get(q) or []) for q in ('missing', 'added', 'changed')); grams = lambda t: (lambda z: [' '.join(z[i:i + 6]) for i in range(len(z) - 5)])(re.findall(r"[a-z0-9']+", t.lower()))
wr = lambda i: random.Random('w' + i).randrange(5)
if st == 'notes':
    H = JL('people2.jsonl'); X = run(J, [NOTES.format(t=x['human']) for x in H], 4000); L = []
    for x, t in zip(H, X):
        n = js(t); k = [str(z).strip() for z in (n or {}).get('notes') or []] if isinstance(n, dict) else []
        if len(k) >= 4: L.append(dict(id=x['id'], human=x['human'], request=str(n.get('request') or 'Write a text from these notes.'), notes=k))
    save('notes.jsonl', L)
elif st == 'write':
    mi = int(sys.argv[2]); L = [x for x in JL(O + 'notes.jsonl') if wr(x['id']) == mi]
    P = [random.Random(x['id']).choice(WRITE).format(r=x['request'], n='\n'.join('- ' + z for z in x['notes']), w=round(w(x['human']) / 10) * 10) for x in L]; X = run(M[mi], P, 3000, temp=.8); save('w%d.jsonl' % mi, [dict(x, ai=a, writer=M[mi]) for x, t in zip(L, X) for a in [tidy0(t)] if w(a) >= 60])
elif st == 'check':
    L = [x for i in range(5) for x in JL(O + 'w%d.jsonl' % i)]; X = run(J, [CHECK.format(a=x['human'], b=x['ai']) for x in L], 4000, 'medium'); save('c1.jsonl', [dict(x, check=c) for x, t in zip(L, X) for c in [js(t)] if isinstance(c, dict)])
elif st == 'fix':
    mi = int(sys.argv[2]); f = O + 'c1-%d.jsonl' % mi; L = [x for x in JL(f if os.path.exists(f) else O + 'c1.jsonl') if x['writer'] == M[mi] and d(x['check'])]
    P = [FIX.format(l='\n'.join('- ' + z for z in ['Missing, put it in: ' + str(z) for z in x['check'].get('missing') or []] + ['Not in the facts, take it out: ' + str(z) for z in x['check'].get('added') or []] + ['Said differently (A is right): ' + str(z) for z in x['check'].get('changed') or []]), b=x['ai']) for x in L]
    X = run(M[mi], P, 3000, temp=.3); save('f%d.jsonl' % mi, [dict(id=x['id'], ai=a) for x, t in zip(L, X) for a in [tidy0(t)] if w(a) >= 60])
elif st == 'check2':
    H = {x['id']: x for x in JL(O + 'c1.jsonl')}; L = [x for i in range(5) for x in JL(O + 'f%d.jsonl' % i)]; X = run(J, [CHECK.format(a=H[x['id']]['human'], b=x['ai']) for x in L], 4000, 'medium'); save('c2.jsonl', [dict(x, check=c) for x, t in zip(L, X) for c in [js(t)] if isinstance(c, dict)])
elif st == 'pairs':
    F = {x['id']: x for x in JL(O + 'c2.jsonl')}; L = []; c = collections.Counter()
    for x in ([y for i in range(5) for y in JL(O + 'c1-%d.jsonl' % i)] if os.path.exists(O + 'c1-0.jsonl') else JL(O + 'c1.jsonl')):
        f = F.get(x['id']); first = d(x['check'])
        if f and d(f['check']) < first: x.update(ai=f['ai'], check=f['check'])
        G = set(grams(x['human'])); q = grams(x['ai']); x.update(first=first, differ=d(x['check']), ratio=round(w(x['ai']) / w(x['human']), 2), copied=round(sum(z in G for z in q) / max(1, len(q)), 3)); c['differ %d' % min(6, x['differ'])] += 1; L.append(x)
    save('pairs2.jsonl', L); print(dict(c), 'writers', collections.Counter(x['writer'] for x in L if x['differ'] <= 2), 'kept if at most 2 differ, 0.75 to 1.3 as long, under 8% copied:', sum(x['differ'] <= 2 and .75 <= x['ratio'] <= 1.3 and x['copied'] < .08 for x in L), flush=True)
