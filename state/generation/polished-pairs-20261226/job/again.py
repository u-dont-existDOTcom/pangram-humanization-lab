# the candidates of an earlier round once more, all eight of each text, for a stricter choice.   python again.py FROM AS
import json, sys
J = lambda f: json.load(open(f)); a, n = sys.argv[1:3]; S = J('msrc-%s.json' % a); C = J('/tmp/mc%s.json' % a); Z = J('/tmp/ms%s.json' % a); Z0 = J('/tmp/m0-%s.json' % a); out = {}; al = []
for q, L in C.items():
    w = len(S[q].split()); X = []
    for i, c in enumerate(L):
        k = '%s#%d' % (q, i); z = (sum(Z[k]) + sum(Z0[k])) / 4; r = len(c['t'].split()) / w; al.append(z); X.append(dict(t=c['t'], z=round(z, 3), r=round(r, 2), ok=bool(c['ended'] and .82 <= r <= 1.2)))
    if sum(x['ok'] for x in X) >= 2: out[q] = dict(source=S[q], c=X)
m = sum(al) / len(al); sd = (sum((x - m) ** 2 for x in al) / len(al)) ** .5
json.dump(dict(mean=m, sd=sd, items=out), open('out/mcands-%s.json' % n, 'w'), ensure_ascii=False); print('texts', len(S), 'usable', len(out), 'middle score %.2f' % sorted(al)[len(al) // 2], 'spread %.2f' % sd)
