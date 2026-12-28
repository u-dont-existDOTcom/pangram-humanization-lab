# long drafts: where do the person's points stand in the notes, and where does Pangram turn?   python3 where31.py
import json
M = json.load(open('mix26.json')); W = {('F01', '.95'): '2140H 2264H 7679A', ('F01', '1.0'): '2315H 6326A', ('F02', '.95'): '2750H 7182A 8584H', ('F03', '.95'): '6221H 10107A', ('F10', '.95'): '418A 2068H 5859A', ('F10', '1.0'): '1160H 5916A', ('F04', '1.0'): '7021A 8610H'}
for d in ('F01', 'F02', 'F03', 'F04', 'F10', 'F11'):
    x = M['fresh|' + d]; cut = {int(k) for k in x['cut']}; O = []
    for i in range(len(x['A']) + 1):
        if i and i not in cut: O.append('.')
        O += ['P' for t, k in x['use'] if max(0, min(len(x['A']), int(k))) == i]
    s = ''.join(O); q = [s[int(j * len(s) / 5):int((j + 1) * len(s) / 5)] for j in range(5)]; print(d, s, '| share of a person\'s points by fifths:', ' '.join('%.0f%%' % (100 * p.count('P') / len(p)) for p in q))
    for (e, a), v in W.items():
        if e == d:
            n = int(v.split()[-1][:-1]); p = 0; t = ''
            for w in v.split(): t += w[-1] * round(40 * (int(w[:-1]) - p) / n); p = int(w[:-1])
            print('   ', a, t)
