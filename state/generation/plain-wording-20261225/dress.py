# Does a text read fully AI once ChatGPT has dressed it up, though everything it says is a person's?
# Six posts kept apart from training. GPT-6 Luna writes each up as a finished article from the post as rough notes.
import json, hashlib, sys
sys.path.insert(0, '.')
import ai, make_pairs as m
P = """These are my rough notes. Turn them into a polished, engaging blog post for general readers, about {n} words. Write it the way you normally would, with your own opening, transitions, imagery and ending, and don't reuse my sentences. Everything in the notes should be covered. Don't add new facts, names or figures. Paragraphs only: no title, headings or lists. Reply with the text only.

{t}"""
K = [json.loads(l) for l in open('kept-apart.jsonl')]
K = [k for k in K if 300 <= len(k['human'].split()) <= 480][:6]
O = {}
for k in K:
    n = int(len(k['human'].split()) * 1.25)
    t, fin, u = ai.ask('gpt-6-luna', P.format(n=n, t=k['human']), 'none', 2500)
    t = m.straight(t).strip()
    O['dressed|' + k['id']] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest())
    print(k['id'], len(k['human'].split()), len(t.split()), 'copied', m.copied(t, k['human']), fin, flush=True)
json.dump(O, open('../plain/dressed.json', 'w'), ensure_ascii=False, indent=1)
print('spent $%.4f' % ai.spent())
t = list(O.values())[0]['text']
print(t[:900])
print('--- the person:')
print(K[0]['human'][:700])
