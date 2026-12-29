# Joel, 29 Dec 19:14: "My rules still pass pangram 4.2. gpt just forgot how to execute them." GPT writes with the rules in front of it (R) and with the same rules carried out in writing first (C).   python3 chain135.py OUT.json
import concurrent.futures as cf, hashlib, json, os, random, re, subprocess, sys, tempfile
D = tempfile.mkdtemp(prefix='ch-', dir='/home/joel/claude-work/hip-test/cli'); w = lambda t: len(t.split())
GPT = """How unusual is it to dream about somebody you haven't spoken to in ten years and get a call from them the next morning?

To get some idea of how often this could happen by chance, you'd need to know how many times you've dreamt about people you haven't spoken to in a long time and haven't heard from them the following day. Unfortunately, you've probably forgotten most of those dreams. Had you received no phone call this morning, you might have forgotten last night's dream by now too."""
JOEL = """A question many people are curious about is synchronicities and how meaningful they really are. How unusual is it to dream about somebody you haven't spoken to in ten years and then get a call from them the next morning out of the blue?

To get some idea of how often this could happen by chance, you'd need to know how many times you've dreamt about people you haven't spoken to in a long time whom you also haven't heard from the following day. Unfortunately, that type of uneventful result means you probably forgot most of those dreams."""
RULES = """- Curious reader: sentence by sentence ask what a genuinely curious reader wants to know next. The next sentence must answer, complicate or naturally redirect that live curiosity. Touch base with what an ordinary person would feel, do, fear or hope for.
- Payoff first: at each sentence and paragraph the reader knows in time why he is reading this. Being able to follow the information isn't enough.
- Connect: the reader sees how each sentence follows from the one before, in words, and why a thing is so where it is said.
- Doer: every action has its doer and its object; no sentence carries three or more claims.
- Say it once: no second explanation of something already explained, no aftercare, no moral at the end. Stop where the thought stops.
- Keep every fact and the degree of certainty. Invent nothing."""
R = "These are my rules for my articles:\n\n%s\n\nRewrite the passage so that it follows them. Reply with the passage only.\n\nPASSAGE\n%s"
C = """These are my rules for my articles:

%s

You know these rules and you forget to carry them out, because a passage like the one below reads well to you. So carry them out in writing before you write a sentence:

1. BEFORE: what is on the reader's mind when he arrives, and does the passage say why he should want this? If it doesn't, say in his words what makes people care about it.
2. CHAIN: after every sentence write the question a curious reader has at that moment, in his own words, and whether the next sentence answers it. Where it doesn't, write what would.
3. REASONS: for every claim, where does its reason stand? If it comes a sentence later as an explanation afterwards, or not at all, it belongs into the claim.
4. PARSE: which place must be read twice, and which few words would settle it?
5. END: which last sentences only explain what is already understood? The passage ends before them.

Then write the passage from these answers. Change only what they showed; leave the words alone that are fine. Say it the way you would say it to somebody across the table.

Reply with the five steps, then a line with only PASSAGE:, then the passage.

PASSAGE
%s"""
def ask(p):
    env = {k: v for k, v in os.environ.items() if 'KEY' not in k}; out = tempfile.mktemp(dir=D)
    subprocess.run(['codex', 'exec', '-m', 'gpt-6.2-sol', '-c', 'model_reasoning_effort="high"', '--skip-git-repo-check', '--sandbox', 'read-only', '--ephemeral', '-o', out, '-'], input=p, capture_output=True, text=True, timeout=280, cwd=D, env=env); return open(out).read()
d = json.load(open('drafts126.json')); g = random.Random(135); P = {'dream': GPT}
for k in g.sample(sorted(d), 13):
    L = [x for x in re.split(r'\n\s*\n', d[k]['text']) if 75 <= w(x) <= 98 and not re.match(r'[#\-*\d]', x) and '**' not in x]
    if L and len(P) < 5: P[k.split('|')[2]] = g.choice(L)
J = [(a, k, n) for k in P for a in 'CR' for n in range(2 if k == 'dream' else 1)]
def one(j):
    a, k, n = j; o = ask((C if a == 'C' else R) % (RULES, P[k])); return j, o, re.sub(r'^\W*(PASSAGE:?)\W*\n', '', re.split(r'\n\W*PASSAGE:?\W*\n', '\n' + o)[-1].strip()).strip()
with cf.ThreadPoolExecutor(12) as e: Q = list(e.map(one, J))
O = {'dream|gpt': GPT, 'dream|joel': JOEL}; O.update({k + '|draft': t for k, t in P.items() if k != 'dream'}); O.update({'%s|%s%d' % (k, a, n + 1): t for (a, k, n), _, t in Q})
json.dump({k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in O.items()}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0); json.dump({'%s|%s%d' % (k, a, n + 1): o for (a, k, n), o, _ in Q}, open(sys.argv[1].replace('.json', '-log.json'), 'w'), ensure_ascii=False, indent=1)
for k, t in O.items(): print('\n##', k, w(t)); print(t)
