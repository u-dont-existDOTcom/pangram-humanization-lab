# back and reworded versions into one checks file.   python3 two.py BACK.json REWORDED.json OUT.json [DELIVERED.json]
import hashlib, json, sys
h = lambda t: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()); B, N = (json.load(open(f)) for f in sys.argv[1:3]); known = set(json.load(open(sys.argv[4])).values()) if len(sys.argv) > 4 else set(); O = {}
for d in B:
    if B[d] not in known: O['bk|' + d] = h(B[d])
    if N[d] != B[d]: O['rw|' + d] = h(N[d])
json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(list(O), sum(-(-len(v['text'].split()) // 100) for v in O.values()), 'credits')
