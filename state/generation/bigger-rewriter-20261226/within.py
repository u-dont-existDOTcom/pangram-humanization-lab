# inside one and the same text: how do the stretches Pangram calls Human differ from those it calls AI?   python3 within.py
import json, re, statistics as st, collections
S = '''47 random|ms|nb|B041#10 923H 5770A
47 random|ms|nb|B036#8 1279H 6703A
47 random|ms|model|cc-d2d8f8ad471284#9 1311H 4437A
47 random|ms|model|cc-7e10fb51fc8c46#6 2377H 4554A
47 random|ms|model|cc-cb2d8e5b4a40cf#1 2162H 3550A
47 pick|ms|model|cc-69394d8774760a#7 1101H 6479A
47 pick|ms|nb|B003#5 1743H 7112A
47 pick|ms|nb|N1#2 1183H 5093A
47 pick|ms|nb|B007#9 2555A 5845H
47 pick|ms|model|cc-d2d8f8ad471284#5 3066H 4620A
47 pick|ms|model|cc-b757dfb00d3ec2#10 2367A 3666H
47 pick|ms|model|cc-7e10fb51fc8c46#11 1362H 3960A
48 mm|nb|N4#9 3296H 6067A
48 mm|nb|B036#11 5657A 6088H
48 ms|nb|B014#14 2617H 8778A
48 ms|model|cc-d2d8f8ad471284#10 769A 1229H 3725A
48 ms|model|cc-63854e4a2ef0c4#8 3514A 6636H
50 m1|model|cc-87151ca71690ce#75 603A 4453H
50 ms|model|cc-7e10fb51fc8c46#49 1245H 3887A
50 m1|model|cc-2048fe1b5d58a8#99 163A 1734H 3806A
50 ms|model|cc-1893da80266268#70 2448A 2593H 3081A 3674H
50 ms|nb|N3#36 2628A 3757H
50 m1|nb|B045#23 119H 712A 1234H 6695A
50 m1|nb|B041#61 736H 6072A
50 ms|nb|B036#18 4140A 4905H
50 m1|nb|B036#68 504A 1452H 5186A 5579H
50 m1|nb|B019#42 4420H 5880A
50 ms|nb|B018#60 2746H 5250A 5649H
50 ms|model|cc-d2d8f8ad471284#121 2170H 4033A
50 ms|model|cc-b6845469d93f7e#114 1302H 3615A
51 half|nb|B045#43 4657H 7749A
51 half|nb|B036#20 2465H 6560A
51 half|nb|B019#45 2164H 5230A
51 half|nb|B018#39 5293H 6007A
51 half|model|cc-b6845469d93f7e#6 1852H 3444A 4193H
51 half|model|cc-87151ca71690ce#35 3780A 4066H
51 half|model|cc-7e10fb51fc8c46#21 690H 933A 2829H 3268A
51 half|model|cc-63854e4a2ef0c4#27 323A 1088H 5304A
52 half10|h1|model|cc-7e10fb51fc8c46#22 2492H 3691A
52 half10|h1|model|cc-7e10fb51fc8c46#46 1342H 4049A
52 many10|ms|model|cc-63854e4a2ef0c4#109 1190H 5653A
52 half10|h1|model|cc-5f435296af3a4e#5 2845H 3393A
52 many10|ms|model|cc-2048fe1b5d58a8#38 992H 1146A 5479H
52 many10|m1|nb|B007#95 3883A 6658H
52 half10|h1|model|cc-d2d8f8ad471284#30 1135A 4270H
52 many10|m1|model|cc-b757dfb00d3ec2#52 1989H 3568A
52 half10|h1|nb|B041#42 805H 4407A
52 half10|h1|nb|B036#46 1305H 6508A'''.split('\n')
F = '../repo/state/generation/bigger-rewriter-20261226/'; three = re.compile(r"[\w’'()-]+(?: [\w’'()-]+){0,6}, [\w’'()-]+(?: [\w’'()-]+){0,6},? (?:and|or) [\w’'-]+"); w = lambda t: max(1, len(t.split()))
IM = r"(make|use|try|keep|check|put|set|start|take|choose|consider|ask|think|look|write|get|avoid|don.t|do|remember|be|find|give|plan|go|add|include|create|ensure)\b"
def f(t):
    s = [x for x in re.split(r'(?<=[.!?])\s+', t) if x.strip()]; L = [w(x) for x in s]; c = lambda r: len(re.findall(r, t, re.I)) / w(t) * 100
    return dict(commas=c(','), lists=len(three.findall(t)) / w(t) * 100, you=c(r'\byou(r|rs|rself)?\b'), I=c(r"\b(I|me|my|I.m|I.ve)\b"), we=c(r'\b(we|us|our)\b'), instructions=sum(bool(re.match(IM, x, re.I)) for x in s) / len(s) * 100, questions=c(r'\?'), sentence=st.mean(L), spread=st.pstdev(L) / st.mean(L), short=sum(x <= 7 for x in L) / len(L) * 100, but=c(r'\b(but|however|although|though|yet)\b'), because=c(r'\b(because|since|so that|that.s why|therefore|as a result|which means)\b'), should=c(r'\b(should|must|need to|have to)\b'), can=c(r'\b(can|could|may|might)\b'), will=c(r'\bwill\b'), past=c(r'\b(was|were|had|did|went|said|came|found|made|took)\b'), negation=c(r"\b(not|no|never|nothing|without)\b|n.t\b"), quant=c(r'\b(many|few|some|most|only|more|less|all|every|any)\b'), nums=c(r'\d'), also=c(r'\b(also|additionally|moreover|furthermore|finally)\b'), contractions=c(r"\w[’'](t|re|s|ve|ll|d|m)\b"), abstract=c(r'\w+(tion|ment|ness|ity|ance|ence)s?\b'), wordlen=st.mean(len(x) for x in re.findall(r"[a-zA-Z]+", t)), paragraph=w(t) / max(1, len([p for p in t.split('\n') if p.strip()])), quotes=c('[“”"]'), paren=c(r'\('))
Q = {}
def text(n, k):
    Q.setdefault(n, json.load(open(F + 'checks%s.json' % n))); return Q[n][k]['text']
X = []; pos = []
for l in S:
    n, rest = l.split(' ', 1); m = re.match(r'(.*?#\d+) (.*)$', rest); t = text(n, m[1]); H = []; A = []; p = 0
    for s in m[2].split():
        e = int(s[:-1]); (H if s[-1] == 'H' else A).append(t[p:e]); p = e
    h, a = ' '.join(H), ' '.join(A)
    if w(h) >= 60 and w(a) >= 60: X.append((f(h), f(a), m[2].split()[0][-1]))
if __name__ == '__main__':
    print(len(X), 'texts with both kinds; begins Human:', sum(x[2] == 'H' for x in X)); R = []
    for k in X[0][0]:
        d = [x[0][k] - x[1][k] for x in X if x[0][k] != x[1][k]]; up = sum(v > 0 for v in d); hs = [x[0][k] - x[1][k] for x in X if x[2] == 'H' and x[0][k] != x[1][k]]; as_ = [x[0][k] - x[1][k] for x in X if x[2] == 'A' and x[0][k] != x[1][k]]
        R.append((abs(up - len(d) / 2) / max(1, len(d)) ** .5 * 2, k, st.mean(x[0][k] for x in X), st.mean(x[1][k] for x in X), up, len(d), sum(v > 0 for v in hs), len(hs), sum(v > 0 for v in as_), len(as_)))
    for z, k, a, b, up, n, u1, n1, u2, n2 in sorted(R, reverse=True): print('%-13s Human stretch %.2f, AI stretch %.2f | higher in the Human one in %d of %d (z %.1f) | text begins Human %d/%d, begins AI %d/%d' % (k, a, b, up, n, z, u1, n1, u2, n2))
