# for texts whose last small changes didn't help: the places tried before are named, so that others are chosen.   python3 other150.py ASK.json KEPT(comma list) STATE...
import json, sys
Q = json.load(open(sys.argv[1])); K = set(sys.argv[2].split(',')); n = 0
for f in sys.argv[3:]:
    S = json.load(open(f))
    for j in Q:
        if j.split('|')[0] in K and j in S and S[j].get('notes'):
            L = '\n'.join('- "%s": %s' % (e['quote'], e['say']) for e in S[j]['notes']); Q[j] = Q[j].replace('\n\nPASSAGE\n', '\n\nThese places were already changed once in the way described and it didn\'t help, so choose other places, or something else that is wrong there:\n%s\n\nPASSAGE\n' % L, 1); n += 1
json.dump(Q, open(sys.argv[1], 'w'), ensure_ascii=False); print(n, 'passages with places already tried')
