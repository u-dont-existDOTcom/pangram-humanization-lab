# Joel's rules for his articles (joel-articles, rules/TREE.md and clause_audit_brief.md) as an editor's reading. Blind test first: 26 texts of the crossing, the reader isn't told where they come from or how Pangram read them.
#   python3 rules116.py ask CHECKS.json OUT.json      then askplan.py       python3 rules116.py count CHECKS.json ANSWERS.json WINDOWS.json
import json, re, sys, collections, statistics as st
RULES = """1 payoff: the reader doesn't learn in time why he is reading this; the means, the details or a study come before the point they serve, or the sentence holds its point back to the end
2 link: a sentence or paragraph doesn't show how it follows from the one before (no answer to it, no "so", "because", "but if", nothing it picks up); the next fact stands beside the last one
3 march: the stretch hands out one instruction or fact after another like a condensed manual, each new, none stayed with
4 packed: three or more claims or actions in one sentence, or shorthand a reader has to unpack for himself ("keep your own exit")
5 doer: an action has no one doing it or no one it is done to (a passive, a noun standing for an action, an abstract thing acting: "a planned investment differs from a surrender")
6 category: people or things are filed under a category instead of named ("resources", "potential targets", "environmental practices")
7 label: advice or a verdict without a reason the reader can test for himself; a slogan, a label or an authority stands where the reason should be
8 anywhere: a line that could stand unchanged in any other article (stock reassurance, stock warning, neat closing line)
9 twice: an idea said again in other words, an explanation after it was already clear, a moral at the end
10 full: a list filled up to cover every hole, more items than the reader needs
11 person: it switches between "you", "I", "they" or "one" for the same reader"""
E = """You are an editor. Go through the ARTICLE sentence by sentence and note every place that breaks one of these rules. Reading it through and finding it fluent isn't the check: ask each rule of each sentence. Don't look for anything else (not facts, tone, grammar or style), and don't guess who wrote it. A place that is fine isn't listed; an article may have few places or many.

RULES
%s

Reply with JSON only, one entry per place, in order: [{"p": 2, "quote": "4 to 10 words exactly from the place", "rule": 3, "say": "what is missing or wrong, 3 to 12 words"}]

ARTICLE
%s"""
par = lambda t: [x.strip() for x in re.split(r'\n\s*\n', t.strip()) if x.strip()]; w = lambda t: len(t.split())
D = json.load(open(sys.argv[2])) if __name__ == '__main__' else {}
if __name__ != '__main__': pass
elif sys.argv[1] == 'ask':
    json.dump({k: E % (RULES, '\n\n'.join('[%d] %s' % (i, x) for i, x in enumerate(par(v['text']), 1))) for k, v in D.items()}, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(D))
else:
    A = json.load(open(sys.argv[3])); W = json.load(open(sys.argv[4])); T = collections.defaultdict(list); Z = collections.Counter(); R = collections.defaultdict(collections.Counter); lost = 0
    short = lambda k: k.split('|')[0] + '|' + k.split('|')[2].replace('#raw', ''); norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
    for k, v in D.items():
        t = v['text']; L = json.loads(re.search(r'\[.*\]', A[k][0], re.S)[0], strict=False); c = collections.Counter(int(x['rule']) for x in L); b = 0; Q = []
        for x in W[short(k)].split(): m = re.match(r'(\d+)([HA])', x); Q.append((b, int(m[1]), m[2])); b = int(m[1])
        ai = sum(w(t[a:e]) for a, e, l in Q if l == 'A') / w(t); T[k.split('|')[0], 'pass' if ai == 0 else 'caught'].append((len(L) / w(t) * 100, c, w(t))); print(short(k), 'AI %3.0f%%' % (100 * ai), 'faults %d, in 100 words %.1f' % (len(L), len(L) / w(t) * 100), dict(sorted(c.items())))
        for a, e, l in Q: Z[k[:2], l, 'w'] += w(t[a:e])
        idx = [i for i, ch in enumerate(t) if ch.isalnum()]; flat = norm(t)
        for x in L:
            i = flat.find(norm(x['quote']))
            if i < 0: lost += 1; continue
            i = idx[i] if len(idx) == len(flat) else int(i / len(flat) * len(t)); l = next((l for a, e, l in Q if a <= i < e), 'H'); Z[k[:2], l, 'n'] += 1; R[k[:2], l][int(x['rule'])] += 1
    print('quotes not found', lost)
    for g, L in sorted(T.items()): print(g, len(L), 'texts, faults in 100 words: %.2f' % st.mean(x[0] for x in L), {r: round(100 * sum(x[1][r] for x in L) / sum(x[2] for x in L), 2) for r in range(1, 12)})
    for g in sorted({(a, b) for a, b, _ in Z}): print('stretches', g, Z[g + ('w',)], 'words, faults in 100 words %.2f' % (100 * Z[g + ('n',)] / max(1, Z[g + ('w',)])), {r: round(100 * R[g][r] / max(1, Z[g + ('w',)]), 2) for r in range(1, 12)})
