# from texts Pangram has read to the next beginnings: keeps the Human part up to a full paragraph (or sentence) and writes the queue file for cont14.py.
#   python3 gonext.py LIST.json ENDS.json OUT.json     ENDS: {key: characters that read Human from the start, or null for all of it}
import json, re, sys
L = json.load(open(sys.argv[1])); E = json.load(open(sys.argv[2])); G = json.load(open('job8/gen7ms.json')); V = json.load(open('job11/shapes11.json')); H = '/mnt/hdd/home/joel/claude-train/run12/out/texts/'; F = json.load(open(H + 'fresh12-prompts.json')); Q = json.load(open('q-prompts.json')) if __import__('os').path.exists('q-prompts.json') else {}
def prompt(k):
    if k in Q: return Q[k]                                       # a text that was itself gone on from
    b = re.split('[#~]', k)[0].split('|'); d = '|'.join(b[-2:]); v = [x for x in b if re.fullmatch(r'v\d', x)]
    return F['%s|%s' % (v[0], d)] if d.startswith('fresh') else V['%s|%s' % (v[0], d)] if v else G['ms|' + d]
O = {}
for k, e in E.items():
    t = L[k]['text']; e = len(t) if e is None else e
    if e >= len(t) - 2: c = len(t)
    else:
        ends = [m.end() for m in re.finditer(r'[.!?][”"’)]*(?=\s)', t) if m.end() <= e + 3]; para = [m.start() for m in re.finditer(r'\n+', t[:e])]; q = [p for p in para if p >= .75 * e]; c = max(q) if q else max(ends or [0])
    pre = t[:c].rstrip()
    if len(pre.split()) < 40: print('too short', k, len(pre.split())); continue
    O[k] = dict(prompt=prompt(k), prefix=pre); print('%-60s %d -> %d of %d chars, %d words | %s' % (k, e, len(pre), len(t), len(pre.split()), pre[-60:].replace('\n', ' / ')))
json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False); Q.update({}); print(len(O))
