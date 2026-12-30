# the small changes of small147/148 (GPT names three places a marked passage and changes each by one sentence) put into the whole text at once; nothing is read alone.
#   python3 small150.py BASE_CHECKS.json OUT_CHECKS.json        after: small147.py ask BASE WIN Q, askplan, small147.py write, small148.py none ask Q2, askplan, small148.py none take
import hashlib, json, re, sys
S = json.load(open('c90/small148-state.json')); B = json.load(open(sys.argv[1])); R = {}; w = lambda t: len(t.split())
import difflib
for d in sorted({j.split('|')[0] for j in S}):
    k = next(x for x in B if x.split('#')[0].split('|')[2] == d); t = t0 = B[k]['text']; c = miss = 0
    for j, s in S.items():
        if j.split('|')[0] != d: continue
        now = list(s['paras'])   # the paragraphs as they stand in the text after earlier changes of this passage
        for N in s['notes']:
            new = N.get('gpt'); old = s['paras'][N['p'] - 1]; cur = now[N['p'] - 1]
            if not new or new == old: continue
            if cur != old:   # a second change in the same paragraph: only its changed stretch
                a, b = old.split(' '), new.split(' '); o = [z for z in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if z[0] != 'equal']
                if not o: continue
                seg = ' '.join(a[o[0][1]:o[-1][2]]); rep = ' '.join(b[o[0][3]:o[-1][4]])
                if not seg or cur.count(seg) != 1: miss += 1; continue
                new = cur.replace(seg, rep)
            if t.count(cur) == 1: t = t.replace(cur, new); now[N['p'] - 1] = new; c += 1
            else: miss += 1
    R['hb|fresh|%s#s' % d + str(len(re.findall('s', k.split('#')[-1])) + 1)] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()); print(d, w(t0), '->', w(t), 'changed', c, 'not put in', miss, 'same words %.0f%%' % (100 * difflib.SequenceMatcher(None, t0.split(), t.split(), autojunk=False).ratio()))
json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
