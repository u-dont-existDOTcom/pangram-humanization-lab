# the article written section by section: each section gets only its own notes (about nine) and, in mode "c", the last paragraph before it; in mode "f" it starts afresh.   python sect8.py MODEL gen7.json OUT.json CHAINS
# why: in 41 of 47 half-passing texts the beginning reads Human and the rest AI, and the ends alone read AI too. Is it the length already written, or the points themselves?
import json, re, sys
def parts(p):
    req = re.search(r'<request>\n(.*?)\n</request>', p, re.S)[1]; sett = re.search(r'<settings>(.*?); words: about (\d+)</settings>', p); N = [l for l in re.search(r'<notes>\n(.*?)\n</notes>', p, re.S)[1].split('\n') if l.strip()]
    k = max(2, round(len(N) / 9)); C = [N[len(N) * i // k:len(N) * (i + 1) // k] for i in range(k)]; W = int(sett[2])
    return req, sett[1], [(c, max(100, round(W * len(c) / len(N) / 50) * 50)) for c in C]
def head(req, sett, c, w): return '<request>\n%s\n</request>\n<settings>%s; words: about %d</settings>\n<notes>\n%s\n</notes>\n\n<target_text>\n' % (req, sett, w, '\n'.join(c))
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    G = json.load(open(sys.argv[2])); n = int(sys.argv[4]); J = []
    for k, p in G.items():
        if k.startswith('ms|') and '|person|' not in k:
            q = parts(p); J += [dict(k=k[3:], mode=m, i=i, q=q, out=[], ended=True) for m in 'cf' for i in range(n)]
    m = LLM(sys.argv[1], dtype='bfloat16', gpu_memory_utilization=.88, max_model_len=5000, seed=7); last = lambda t: [x for x in t.split('\n') if x.strip()][-1].strip()
    for s in range(max(len(j['q'][2]) for j in J)):
        L = [j for j in J if s < len(j['q'][2])]; P = []
        for j in L: req, sett, C = j['q']; P.append(head(req, sett, *C[s]) + (last(j['out'][-1]) + '\n\n' if s and j['mode'] == 'c' and j['out'][-1].strip() else ''))
        R = m.generate(P, [SamplingParams(temperature=1.0, top_p=.95, max_tokens=1200, stop=['</target_text>'], seed=100 * s + 7 + i) for i in range(len(L))], use_tqdm=False)
        for j, r in zip(L, R): j['out'].append(r.outputs[0].text.strip()); j['ended'] &= r.outputs[0].finish_reason == 'stop'
        print('SECTION', s + 1, len(L), flush=True)
    O = {}
    for j in J: O.setdefault(j['mode'] + '|' + j['k'], []).append(dict(t='\n\n'.join(j['out']), parts=j['out'], ended=j['ended']))
    json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False); print('WRITTEN', sys.argv[3], len(O), 'x', n, flush=True)
