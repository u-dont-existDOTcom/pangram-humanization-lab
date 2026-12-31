# {id: text} -> checks file.   python3 tochecks.py IN.json PREFIX OUT.json [ID ...]
import hashlib, json, sys
D = json.load(open(sys.argv[1])); ids = sys.argv[4:] or list(D); json.dump({'%s|%s' % (sys.argv[2], d): dict(text=D[d], sha256=hashlib.sha256(D[d].encode()).hexdigest()) for d in ids}, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(len(ids), sum(-(-len(D[d].split()) // 100) for d in ids), 'credits')
