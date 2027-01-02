# PLAN-TASTE.md, after part 12 (free): how the finished texts stand. Places where a first reader stumbles per 1,000 words (two looks): the AI draft, GPT's edited text, the writer's text, the finished one, people's articles; and the readers with Joel's pairs: finished text or GPT's edited one?   python3 final390.py
import concurrent.futures as cf, json, re, statistics as st, sys
sys.argv = ['x', 'x']; src = open('loopt.py').read(); exec(src[:src.index("if sys.argv[1] == 'serious'")]); READ = re.search(r'Q = """(.*?)"""', open('reader170.py').read(), re.S)[1]
n = lambda t: re.sub(r'[ \t]+', ' ', t.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('–', '-').replace('—', '-')).strip()
I = J('ids350.json'); P = J('plain350.json'); H = [json.loads(l) for l in open('/mnt/hdd/home/joel/claude-train/run320/out/texts/pairs320.jsonl')]; random.Random(9).shuffle(H); H = [x for x in H if 600 <= w(x['text']) <= 1000][:10]
S = {'the AI draft': {d: F[d]['text'] for d in I}, 'edited by GPT': P, 'the writer alone': J('plain350f.json'), 'serious ones right': J('plain360f.json'), 'finished': J('plain361f.json'), 'people\'s articles (his training texts)': {x['id']: x['text'] for x in H}}
def stumbles(t):
    for _ in range(3):
        try: return len([e for e in json.loads(re.search(r'\[.*\]', cc.ask(SON, READ % t), re.S)[0], strict=False) if e.get('quote')])
        except Exception: pass
    return None
Q = [(a, d, t) for a, X in S.items() for d, t in X.items() for _ in range(2)]
with cf.ThreadPoolExecutor(8) as e: R = list(zip(Q, e.map(lambda q: stumbles(q[2]), Q)))
for a in S:
    L = [(x, w(q[2])) for q, x in R if q[0] == a and x is not None]; print('%-42s %.1f places a text, %.1f per 1,000 words' % (a, st.mean(x for x, _ in L), 1000 * sum(x for x, _ in L) / sum(y for _, y in L)), flush=True)
tot = {}
for nm in ('the writer alone', 'finished'):
    b = [better(n(examples('390' + d)), n(P[d]), n(S[nm][d])) for d in I]; print(nm, 'let through against GPT\'s edited text', sum(b), 'of 60', b, flush=True)
print('READY 390')
