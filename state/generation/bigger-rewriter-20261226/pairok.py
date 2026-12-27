# which AI versions keep the facts. A model's padding (vague general sentences) may be added, because the person's side lacks it anyway; a number, a name or an example that the person's text doesn't have may not.
import json, os, re
D = '/mnt/hdd/home/joel/claude-train/run3b/out/direct/'
def concrete(s, h):
    s = re.sub(r'^\s*(B|A)( says)?:?\s', '', s); h = h.lower(); return bool(re.search(r'\d', s)) or any(w.lower() not in h for w in re.findall(r'(?<=\s)[A-Z][a-z]{2,}', s)) or bool(re.search(r'example|for instance|such as', s, re.I))
def ok(j, human): return not j['missing'] and len(j['changed']) <= 1 and len(j['added']) <= 6 and not any(concrete(a, human) for a in j['added'])
def load(f): return [json.loads(l) for l in open(D + f + '.jsonl')] if os.path.exists(D + f + '.jsonl') else [], json.load(open(D + 'j-%s.json' % f)) if os.path.exists(D + 'j-%s.json' % f) else {}
