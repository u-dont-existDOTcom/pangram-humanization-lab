# rules, no model: is a person's text well written, and is it an article and not a reply? Marks per 100 words, lower is better.   python3 wellwritten.py test
import collections, json, re, subprocess, sys
CAS = re.compile(r"\b(first off|you guys|gonna|wanna|gotta|kinda|sorta|lol|btw|imo|imho|fwiw|iirc|afaik|hope (?:this|that) helps|good luck|welcome to|OP|your (?:question|post)|you asked|you (?:mention|said|say)|as others|other answers?|the other answer|yeah|yep|nope|ok so|stuff|tons of|insanely|awesome|sucks?|folks|dude|crap|damn|hell|heck|etc etc|edit:|update:|p\.?s\.?:)\b|\.\.\.|…|!|:\)|;\)|:-\)|\?\?|->|\*\w", re.I)
BAD = re.compile(r"(?<![\w'])i(?=[ ',])|\b(dont|doesnt|cant|wont|isnt|didnt|wasnt|arent|couldnt|wouldnt|shouldnt|im|ive|youre|thats|theres|alot|publically|seperate|definately|it's own|its a|your welcome|should of|could of|would of)\b|[a-z][.?!] +[a-z]|\b(\w+) \2\b|\w ,|,\w|\s[;:]\s|\[\d+\]|\(\s|\s\)|https?://", 0)
W = lambda s: max(1, len(s.split()))
def spell(T):   # words aspell doesn't know, in American or British spelling; words with a capital or a digit are left out
    ws = [re.findall(r"(?<![\w@#/.-])[a-z][a-z']{2,}[a-z](?![\w/@-])", t) for t in T]; al = sorted({w for x in ws for w in x}); bad = set(al)
    for d in ('en_US', 'en_GB'): bad &= set(subprocess.run(['aspell', 'list', '--lang=' + d, '--encoding=utf-8'], input='\n'.join(al), capture_output=True, text=True).stdout.split())
    return [[w for w in x if w in bad] for x in ws]
def marks(T):
    S = spell(T); df = collections.Counter(w for x in S for w in set(x)); out = []
    for t, x in zip(T, S):
        x = [w for w in x if x.count(w) < 3 and df[w] < 6]   # a word used again and again is a term, not a slip
        ps = [p for p in t.split('\n\n') if p.strip()]; long = sum(len(s.split()) > 55 for s in re.split(r'(?<=[.?!])\s+', t)); n = W(t) / 100
        out.append(dict(spell=len(x) / n, bad=len(BAD.findall(t)) / n, casual=len(CAS.findall(t)) / n, long=long / n, lists=sum(bool(re.match(r'\s*([-*•]|\d+[.)])\s', p)) for p in ps) / n, cut=int(not re.search(r'[.?!")\]”’]\s*$', t)) ))
    return out
def total(m): return m['spell'] + m['bad'] + m['casual'] + m['long'] + .5 * m['lists'] + 1.0 * m['cut']
if __name__ == '__main__':
    V = json.load(open('voice2.json')); rd = lambda f: [json.loads(l) for l in open(f)]; H = {x['id']: x['human'] for x in rd('job/train3.jsonl')}; K = [k for k in V if k.startswith('pairs ') and k.split('|', 1)[1] in H and 'usable' in V[k]]
    M = marks([H[k.split('|', 1)[1]] for k in K]); u = [V[k]['usable'] for k in K]; kind = [V[k]['kind'] for k in K]
    auc = lambda s, y: (lambda a, b: sum((p < q) + .5 * (p == q) for p in a for q in b) / len(a) / len(b))([s[i] for i in range(len(s)) if y[i]], [s[i] for i in range(len(s)) if not y[i]])
    for f in ('spell', 'bad', 'casual', 'long', 'lists', 'cut'): print(f, 'mean %.2f' % (sum(m[f] for m in M) / len(M)), 'tells usable apart %.2f' % auc([m[f] for m in M], u), 'tells other kind apart %.2f' % auc([m[f] for m in M], [z != 'other' for z in kind]))
    T = [total(m) for m in M]; print('together: usable %.2f, other kind %.2f' % (auc(T, u), auc(T, [z != 'other' for z in kind])))
    for c in (.2, .5, 1, 1.5, 2, 9e9):
        I = [i for i in range(len(K)) if T[i] <= c]; print('marks <= %.1f: %d of %d, usable %.0f%%, same kind or looser %.0f%%' % (c, len(I), len(K), 100 * sum(u[i] for i in I) / max(1, len(I)), 100 * sum(kind[i] != 'other' for i in I) / max(1, len(I))))
    A = rd('job/train3.jsonl'); MA = marks([x['human'] for x in A]); TA = [total(m) for m in MA]; print('all pairs', len(A), {c: sum(t <= c for t in TA) for c in (.2, .5, 1, 1.5, 2)})
