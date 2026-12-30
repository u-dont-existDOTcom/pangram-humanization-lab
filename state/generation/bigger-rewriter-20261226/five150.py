# Can a general model do what Joel did, when it sees four of his fixes of our writer's passages with his reasons and does the fifth? Leave one out.   python3 five150.py OUT.json        (runs on the laptop, next to ccheck.py)
import concurrent.futures as cf, hashlib, json, re, sys
import ccheck as c
O = json.load(open('joel-five-30.json')); h = lambda t: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()); w = lambda t: len(t.split()); fig = lambda t: set(re.findall(r'\d+', t))
P = """Joel goes over passages that our writer has written. They read like a machine's, and after him they read like a person's. Four of his, each with what he says about it:

%s

Now the fifth. Do what he does: find what bothers a curious reader, change that, and leave the words alone that are fine (he keeps between half and nine tenths of them). Keep the facts, figures, conditions and warnings; nothing made up. Reply with the passage only, inside square brackets.

PASSAGE (%s)
%s"""
def one(j):
    i, m, n = j; ex = '\n\n---\n\n'.join('OUR WRITER\n%s\n\nJOEL\n%s\n\nWHY\n%s' % (o['before'], o['his'], o['why']) for k, o in enumerate(O) if k != i)
    for _ in range(3):
        try:
            t = c.ask(m, P % (ex, O[i]['title'], O[i]['before'])); t = t[t.index('[') + 1:t.rindex(']')].strip()
            if w(t) > 80: return j, t
        except Exception as e: err = e
    return j, None
J = [(i, m, n) for i in range(5) for m in ('codex:gpt-6.2-sol', 'claude-opus-5-6') for n in (1, 2)]; R = {'%d|base' % (i + 1): h(O[i]['before']) for i in (2, 3, 4)}
with cf.ThreadPoolExecutor(7) as e:
    for (i, m, n), t in e.map(one, J):
        if t: R['%d|%s%d' % (i + 1, 'gpt' if 'gpt' in m else 'opus', n)] = h(t)
        print(i + 1, m, n, w(t) if t else None, 'figures lost' if t and fig(O[i]['before']) - fig(t) else '', flush=True)
json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0); print(len(R), 'credits about', sum(-(-w(x['text']) * 1.04 // 100) for x in R.values()))
