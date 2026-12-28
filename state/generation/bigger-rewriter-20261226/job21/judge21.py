# the open model as careful reader: which of the writer's own tries are clear and true to the notes? Rated are the four tries that read most like a person's points and the three that read least.   python judge21.py MODELDIR
import json, os, re, collections, statistics as st, sys
NO = json.load(open('notes21.json')); T = {}; w = lambda t: max(1, len(t.split())); fin = lambda t: t.split('assistantfinal')[-1]; three = re.compile(r"[\w’'()-]+(?: [\w’'()-]+){0,6}, [\w’'()-]+(?: [\w’'()-]+){0,6},? (?:and|or) [\w’'-]+"); rows = lambda t: len(three.findall(t)) / w(t) * 100
Q = json.load(open('gen21.json')); want = {k: int(re.search(r'words: about (\d+)', p)[1]) for k, p in Q.items()}
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def load():
    for l in open('out/texts/tries21.jsonl'):
        x = json.loads(l)
        for i, t in enumerate(x['tries']): T['%s#%d' % (x['k'], i)] = t
    A, B = json.load(open('out/texts/w16-tries21.json')), json.load(open('out/texts/w8-tries21.json')); K = [k for k in T if k in A and k in B and T[k]['ended'] and .6 <= w(T[k]['t']) / want[k.rsplit('#', 1)[0]] <= 1.6 and not twice(T[k]['t'])]
    z = lambda f: (lambda v: (st.mean(v), st.pstdev(v) or 1))([f(k) for k in K]); a, b, c = z(lambda k: A[k][0]), z(lambda k: B[k][0]), z(lambda k: rows(T[k]['t'])); S = {k: (A[k][0] - a[0]) / a[1] + (B[k][0] - b[0]) / b[1] - .7 * (rows(T[k]['t']) - c[0]) / c[1] for k in K}; C = collections.defaultdict(list); [C[k.rsplit('#', 1)[0]].append((s, k)) for k, s in S.items()]; return {k: sorted(v, reverse=True) for k, v in C.items() if len(v) >= 4}
P = """NOTES are the points an author wants in an article. ARTICLE was written from them by somebody else, who may leave out small points and explain things in general terms, but may not make things up. You are the editor. Read the article sentence by sentence and count. Reply with these six lines only:
clear: 1 to 10 (10: every sentence makes sense, the order is easy to follow, a reader learns something; 5: understandable, with muddled or pointless places; 1: a mess)
senseless: how many sentences make no sense, contradict another or say nothing
wrong: how many statements contradict NOTES or would mislead a reader who follows them
invented: how many people, organizations, quotes, studies, figures, places, events or own experiences are not in NOTES
missing: how many important points of NOTES are left out
twice: how many sentences only repeat what was already said

NOTES
%s

ARTICLE
%s"""
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    C = load(); J = [(k, s) for c in C.values() for s, k in dict.fromkeys(c[:4] + c[-3:])]; m = LLM(sys.argv[1], gpu_memory_utilization=.92, max_model_len=9000, seed=21, max_num_seqs=128); A = {}
    for i in range(0, len(J), 700):
        B = J[i:i + 700]
        for (k, s), r in zip(B, m.chat([[dict(role='user', content=P % ('\n'.join('- ' + n for n in NO[k.rsplit('#', 1)[0]]), T[k]['t']))] for k, s in B], SamplingParams(temperature=.3, top_p=.95, max_tokens=3000, seed=21), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'})):
            z = {a: int(v) for a, v in re.findall(r'(clear|senseless|wrong|invented|missing|twice)\W+(\d+)', fin(r.outputs[0].text))}
            if len(z) == 6: A[k] = dict(z, s=round(s, 2))
        json.dump(A, open('out/texts/judged21.json', 'w')); print('RATED', len(A), 'of', len(J), flush=True)
    print('JUDGE DONE', {a: round(st.mean(z[a] for z in A.values()), 2) for a in ('clear', 'senseless', 'wrong', 'invented', 'missing', 'twice')}, flush=True)
