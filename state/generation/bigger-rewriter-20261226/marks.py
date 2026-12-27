# shows the mixed texts with the stretches Pangram calls Human [H] or AI marked humanized [z] / plain [A]
import json, hashlib, sys
F = '../repo/state/generation/bigger-rewriter-20261226/'; M = '''e5c1f24799 2497z 3565H 4648z
e00d8c82e3 3584H 5866z
360fc6c387 976H 3489z
d46ed5411b 2221H 2828z
f648b5ff63 2165H 4363z
ae2b138aa2 3724H 4192z
81714e4130 185z 4020H 4377z
ad14e2b498 3877H 4574z
573fdcd08c 1995H 2326A 4426z
5336b439e5 1326H 5332A
3ca7d0e5dd 594H 977z 2365H 3186z
3a48c9c916 841z 3661H
e889a66e77 1696H 3072z
41abe39c3c 1207H 4994z
b0668568ca 2163H 3049z'''.split('\n')
T = {}
for n in range(33, 42):
    for k, v in json.load(open(F + 'checks%d.json' % n)).items(): T[hashlib.sha256(v['text'].encode()).hexdigest()[:10]] = ('c%d|%s' % (n, k), v['text'])
out = {}
for l in M:
    h, *s = l.split(); k, t = T.get(h, ('?', '')); p = 0; o = []
    for x in s: e = int(x[:-1]); o.append([x[-1], t[p:e]]); p = e
    out[k] = o
json.dump(out, open('marks.json', 'w'), ensure_ascii=False)
for k, o in out.items():
    if len(sys.argv) > 1 and not any(a in k for a in sys.argv[1:]): continue
    print('#####', k); [print('[%s] %s' % (a, b.strip())) for a, b in o]
