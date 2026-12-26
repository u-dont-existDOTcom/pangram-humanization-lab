# AI texts in many dresses by five open models of five makers, on the rented machine: no API needed, and an AI side that isn't one maker's.   python genlocal.py STAGE MODELNUMBER      stages: req (requests for the web texts), n (a text from nothing), s (an AI text said again the way people ask for)
import json, os, random, re, sys
M = ['Qwen/Qwen3-14B', 'openai/gpt-oss-20b', 'microsoft/phi-4', 'mistralai/Mistral-Small-24B-Instruct-2501', 'unsloth/gemma-3-12b-it']
ST = ["Rewrite this so that it sounds like a person wrote it. Keep what it says.", "Say this again in plain, everyday words, the way you'd explain it to a friend. Keep all the points.", "Rewrite this like a forum post by somebody who knows the subject. Keep every point.",
      "Humanize this text so that it doesn't read as AI-written. Same content.", "Rewrite this the way a college student would write it, simple and a bit loose, same content.", "Make this more casual and conversational. Don't leave anything out.",
      "Rewrite this with varied sentence length, contractions and a few informal phrases. Keep the facts.", "Paraphrase this completely: different words, different sentence structure, same meaning.", "Rewrite this as somebody typing quickly would: short words, some run-on sentences, a small slip here and there. Same content.",
      "Rewrite this in simple English for a general reader. Keep the order and the points.", "Rewrite this in the first person where it fits, like a blog post by an ordinary person. Don't invent facts.", "Rewrite this so it sounds less polished and less formal. No lists, no headings. Same content.",
      "Rewrite this as an old blog post from around 2010 would put it. Same points.", "Rewrite this for a small local website, in the voice of someone who isn't a professional writer. Keep all the facts.", "Change this so an AI detector would take it for a human text. Keep the meaning and don't add anything.", "Tell me the same thing in your own words, a bit rambling, as if you were writing an email to a colleague."]
stage, mi = sys.argv[1], int(sys.argv[2]); mod = M[mi]; O = 'out/texts/'; os.makedirs(O, exist_ok=True); w = lambda s: len(s.split()); JL = lambda f: [json.loads(l) for l in open(f)]
def tidy(t):
    if 'gpt-oss' in mod: t = t.split('assistantfinal', 1)[1] if 'assistantfinal' in t else ''
    t = re.sub(r'<think>.*?</think>', '', t, flags=re.S).strip(); t = re.sub(r'\*\*|^#+ .*$|^---+$', '', t, flags=re.M).strip(); P = [p for p in t.split('\n\n') if p.strip()]
    if P and re.match(r"(sure|here|okay|ok\b|certainly|absolutely|of course|got it|alright)", P[0], re.I) and w(P[0]) < 30: P = P[1:]
    if P and re.search(r"(let me know|hope this helps|would you like|feel free to|\bnote:)", P[-1], re.I) and w(P[-1]) < 45: P = P[:-1]
    return '\n\n'.join(P).strip().strip('"')
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    if stage == 'req':
        R = [(r['id'], w(r['human']), "Below is a text somebody published. Write what a user would type to an AI assistant to get a text like it: one or two everyday sentences with the kind of text, the subject and for whom, none of its particular facts, no mention that a text exists. Reply with that request only.\n\n" + r['human'][:5000]) for r in JL('web.jsonl')]
    else:
        Q = JL(O + 'requests.jsonl'); Q = [q for i, q in enumerate(Q) if i % 5 == mi]
        if stage == 'n': g = random.Random(mi); R = [(q['id'], 0, '%s About %d words%s' % (q['request'], max(100, round(q['words'] / 50) * 50), g.choice(['.', '.', ', plain paragraphs, no headings.', ' of running text without lists.']))) for q in Q]
        else:   # what another model wrote, or ChatGPT's article from notes
            T = [(x['id'], x['t']) for x in JL(O + 'n%d.jsonl' % ((mi + 1) % 5))]; g = random.Random(mi + 50); N = [(r['id'], r['ai']) for r in JL('notes-ai.jsonl')]; T = g.sample(T, min(len(T), 1600)) + g.sample(N, 800)
            R = [(i, k, ST[k] + '\n\n' + t) for i, t in T for k in [g.randrange(len(ST))]]
    kw = {'enable_thinking': False} if 'Qwen3' in mod else {'reasoning_effort': 'low'} if 'gpt-oss' in mod else None
    m = LLM(mod, gpu_memory_utilization=.9, max_model_len=8192, seed=5, **({'limit_mm_per_prompt': {'image': 0}} if 'gemma' in mod else {})); S = SamplingParams(temperature=.9, top_p=.95, max_tokens=120 if stage == 'req' else 2600, seed=5)
    X = m.chat([[dict(role='user', content=p)] for _, _, p in R], S, use_tqdm=False, **({'chat_template_kwargs': kw} if kw else {})); n = 0
    with open(O + ('requests-web.jsonl' if stage == 'req' else '%s%d.jsonl' % (stage, mi)), 'w') as f:
        for (i, k, _), x in zip(R, X):
            t = tidy(x.outputs[0].text)
            if x.outputs[0].finish_reason != 'stop' or w(t) < (6 if stage == 'req' else 60): continue
            n += 1; f.write(json.dumps(dict(id=i, request=t, words=k) if stage == 'req' else dict(id=i, way='n' if stage == 'n' else 's%d' % k, writer=mod, t=t), ensure_ascii=False) + '\n')
    print('WROTE', stage, mod, n, 'of', len(R), flush=True)
