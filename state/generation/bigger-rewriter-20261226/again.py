# Joel, 21:59: keeping facts must not mean keeping redundancy. 1) how much does each kind of text repeat itself, 2) the drafts a model made up with every point said once (test inputs only, never training)
import concurrent.futures as cf, json, re, sys
import ccheck as c
nb = json.load(open('job/tests-nb.json')); g = json.load(open('tests-gpt.json')); h = json.load(open('tests-hum.json')); I = json.load(open('tests-gpt-info.json'))
T = {'made up|' + k: v for k, v in nb.items()}; T.update({'gpt from notes|' + k: v for k, v in g.items()}); T.update({'person reworded|' + k: v for k, v in h.items()}); T.update({'person|%d' % i: x['human'] for i, x in enumerate(I)})
S = lambda t: [s.strip() for s in re.split(r'(?<=[.!?]["”\')])\s+|(?<=[.!?])\s+', t) if s.strip()]
COUNT = """Below is a text with its sentences numbered. Find the sentences (or halves of sentences) that only repeat a point the text has already made: the same claim in other words, a summing-up, an example-free restatement, a closing line that says the message again. A sentence that adds a reason, number, example, condition or consequence of its own is not a repeat. Reply with JSON only: {"repeats":[[number of the repeating sentence, number of the sentence it repeats], ...]}

"""
CUT = """Below is a text. It makes some points more than once. Write it again so that every point is made once, in the place where it does the most good: merge paragraphs that say the same thing, drop summings-up, restatements and sentences that announce or round off. Every distinct claim, number, name, condition, reason, example and opinion must stay, with the same certainty; add nothing. Keep the wording otherwise as it is. Reply with the text only.

"""
def one(k):
    s = S(T[k]); t = ''.join('%d. %s\n' % (i + 1, x) for i, x in enumerate(s))
    for _ in range(3):
        try: return k, len({a for a, b in json.loads(re.search(r'\{.*\}', c.ask('claude-sonnet-5-6', COUNT + t), re.S).group(0))['repeats']}), len(s)
        except Exception as e: err = e
    return k, None, len(s)
def cut(k):
    return k, c.ask('claude-sonnet-5-6', CUT + nb[k]).strip()
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(12) as ex: R = list(ex.map(one, T)); C = dict(ex.map(cut, nb))
    json.dump(R, open('again.json', 'w')); json.dump(C, open('tests-once.json', 'w'), ensure_ascii=False, indent=1)
    for q in ('made up', 'gpt from notes', 'person reworded', 'person'):
        X = [(a, n) for k, a, n in R if k.split('|')[0] == q and a is not None]; print('%-16s texts %d, sentences that only repeat: %d of %d (%.0f%%), by text %s' % (q, len(X), sum(a for a, n in X), sum(n for a, n in X), 100 * sum(a for a, n in X) / sum(n for a, n in X), [round(100 * a / n) for a, n in X]))
    print('words', {k: (len(nb[k].split()), len(C[k].split())) for k in C}); print('plan use worth', round(sum(u[2] or 0 for u in c.USE), 2)); print(C['N4'])
