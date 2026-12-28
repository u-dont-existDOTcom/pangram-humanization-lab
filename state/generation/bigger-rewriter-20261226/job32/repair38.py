# repair of the read texts by the open model: it finds the sentences itself, changes as few words as it can, and every change is logged with its reason.
#   python3 repair38.py ask IN.json (prompts for ask32.py)    |    python3 repair38.py put ANSWERS.json CHECKS.json LOG.json
import json, re, sys, random, hashlib
sys.path.insert(0, 'job32'); from mend13 import split, apply
P = """An article was written from the NOTES below. It was asked for like this: %s

It reads well because of the way this writer writes, so it must stay his: short, plain, informal and uneven spots included. But he is careless. Read it as a sharp editor would, sentence by sentence, and find only what is really wrong:
a) a sentence that makes no sense, or whose words don't fit together;
b) a sentence that says the opposite of the notes or of a sentence nearby, or gives a reason that isn't one;
c) a claim that is false, or advice that could harm somebody;
d) a figure, name, study, quote, term or event that the notes don't have and that isn't common knowledge;
e) a word such as "this", "they" or "however" that points at nothing, or a sentence that says again what was just said.

Repair each with as few words as you can:
- If one word or half a sentence is wrong, change only that and leave the rest of the sentence exactly as it is.
- If the notes say what was meant, say that, in plain words like those of the sentences around it, not in the wording of the notes.
- If nothing of value is lost, cut the sentence. Never cut a condition, a warning, a step, a figure or a name that the notes have.
- A quotation or a name of a person that the notes don't have goes out whole, with everything that hangs on it; what was said in it may stay as a plain sentence without quotation marks if it is true.
- Headings stay unless they are wrong.
- Read every repaired sentence once more: it must make sense by itself and fit its neighbours.
- Reasons, examples and remarks of the writer that are true and sensible stay. So does everything that is merely plain, abrupt or informal. Don't smooth, don't join sentences, don't add linking words, don't summarize.
Most sentences are fine. Don't list those.

Reply with JSON only: a list of changes, [{"s": number of the sentence, "new": "the whole sentence after the change, or an empty string to cut it", "why": "what was wrong, in at most ten words"}].

NOTES
%s

ARTICLE
%s"""
num = lambda t: '\n'.join('[%d] %s' % (i, s[0]) for i, s in enumerate(split(t), 1))
if __name__ == '__main__':
    CH, MI, GE, ARM = (sys.argv[3:7] if sys.argv[1] == 'ask' and len(sys.argv) > 6 else ('checks89.json', 'mix36.json', 'job32/gen36.json', 'b2')); G = json.load(open(GE)); C = json.load(open(CH)); M = json.load(open(MI))
    if sys.argv[1] == 'ask':
        O = {}
        for k, x in C.items():
            if ':%s|' % ARM not in k: continue
            i = k.split('|', 1)[1].split('#')[0]; req = re.search(r'<request>\n(.*?)\n</request>', G[ARM + '|' + i], re.S)[1]; i = i if i in M else ARM + '|' + i; O[k] = P % (req, '\n'.join('- ' + n for n in M[i]['notes']), num(x['text']))
        json.dump(O, open(sys.argv[2], 'w'), ensure_ascii=False); print(len(O), max(len(x) for x in O.values()))
    else:
        A = json.load(open(sys.argv[2])); N = {}; L = {}; g = random.Random(38)
        for k, v in A.items():
            t = C[k]['text']; R = []
            for s in v:
                try: E = json.loads(re.search(r'\[\s*(\{.*\})?\s*\]', s, re.S).group(0), strict=False); R.append(apply(t, [e for e in E if isinstance(e, dict)]))
                except Exception: pass
            if not R: print('unreadable', k); continue
            new, log = g.choice(R); q = k.replace('random:', 'mended:'); N[q] = dict(text=new, sha256=hashlib.sha256(new.encode()).hexdigest()); L[q] = log; print(q, len(R), 'tries', len(t.split()), '->', len(new.split()), 'changed', sum(e['kind'] == 'changed' for e in log), 'cut', sum(e['kind'] == 'cut' for e in log), 'of', len(split(t)))
        json.dump(N, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); json.dump(L, open(sys.argv[4], 'w'), ensure_ascii=False, indent=1)
        for q in list(L)[:3]: print('\n' + q); [print('  -', e['old'][:230], '\n  +', e['new'][:230], '\n    ', e['why']) for e in L[q]]
