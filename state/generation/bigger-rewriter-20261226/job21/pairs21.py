# from the rated tries: which of two tries for the same notes is the better one? No Pangram reading goes in.   python pairs21.py OUT.jsonl
import json, random, re, sys, statistics as st, collections
import judge21 as j
C = j.load(); A = json.load(open('out/texts/judged21.json')); T = j.T; g = random.Random(21); bad = lambda z: .7 * z['senseless'] + .7 * z['wrong'] + .6 * z['invented'] + .4 * z['twice'] + .15 * z['missing'] - z['clear']; O = []; n = collections.Counter(); chat = lambda t: len(re.findall(r"\b(?:folks|guys|gonna|wanna|kinda|yeah|yep|nope|lol|btw|first off|anyway|okay|ok)\b|!", t, re.I)) / j.w(t) * 100; me = lambda t: len(re.findall(r"\b(?:I|my|I'm|I’m|I've|I’ve)\b", t)) / j.w(t) * 100   # the rounds of 26 Dec bought passes with a forum voice: that must not pay again
if __name__ == '__main__':
    for k, c in C.items():
        c = [(s, q, A[q]) for s, q in c if q in A]; good = [x for x in c if x[2]['clear'] >= 7 and x[2]['senseless'] <= 1 and x[2]['wrong'] <= 1 and x[2]['invented'] <= 1 and x[2]['twice'] <= 1 and chat(T[x[1]]['t']) <= .4 and me(T[x[1]]['t']) <= max(.3, me(' '.join(j.NO[k])))]
        if not good: n['no clear and true try'] += 1; continue
        s, q, z = good[0]; L = j.w(T[q]['t']); near = lambda r: .7 <= j.w(T[r]['t']) / L <= 1.45
        lo = [x for x in c if x[0] <= s - 1.2 and near(x[1])]
        if lo: x = lo[-1]; O.append(dict(kind='person', k=k, prompt=j.Q[k], chosen=T[q]['t'], rejected=T[x[1]]['t'], a=q, b=x[1], gap=round(s - x[0], 2))); n['person'] += 1
        if len(good) > 1:   # the second best against the second last
            s2, q2, _ = good[1]; l2 = [x for x in c if x[0] <= s2 - 1.2 and .7 <= j.w(T[x[1]]['t']) / j.w(T[q2]['t']) <= 1.45]; l2 = [x for x in l2 if not lo or x[1] != lo[-1][1]]
            if l2: x = l2[-1]; O.append(dict(kind='person', k=k, prompt=j.Q[k], chosen=T[q2]['t'], rejected=T[x[1]]['t'], a=q2, b=x[1], gap=round(s2 - x[0], 2))); n['person'] += 1
        mud = [x for x in c if bad(x[2]) >= bad(z) + 2.5 and near(x[1]) and (not lo or x[1] != lo[-1][1])]
        if mud: x = max(mud, key=lambda x: bad(x[2])); O.append(dict(kind='clear', k=k, prompt=j.Q[k], chosen=T[q]['t'], rejected=T[x[1]]['t'], a=q, b=x[1], gap=round(s - x[0], 2))); n['clear'] += 1
    g.shuffle(O); open(sys.argv[1], 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in O)); f = lambda s: '%.0f words, %.2f rows a hundred words' % (st.mean(j.w(o[s]) for o in O), st.mean(j.rows(o[s]) for o in O)); print('PAIRS', len(O), dict(n), '| chosen', f('chosen'), '| rejected', f('rejected'), flush=True)
