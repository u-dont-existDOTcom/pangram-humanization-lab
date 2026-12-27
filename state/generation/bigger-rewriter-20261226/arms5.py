# what in a model's content gives it away? Five changes, one at a time, on the twelve general subjects (genhum.json). Claude Sonnet writes these test inputs; none of it goes into training.
import concurrent.futures as cf, json, re, sys, ccheck as c
G = json.load(open('genhum.json')); w = lambda s: len(s.split())
END = '\nPlain paragraphs, no headings, no lists, the same plain way of writing. Reply with JSON only: {"article": "..."}\n\n'
A = {
 'model bare': ('model edited', 'Below is an article. Write it again with its main points only: every point stated once, plainly, without the reasons, conditions, qualifications, examples, comparisons and consequences that are hung onto it. Leave out no main point, add nothing.' + END + 'ARTICLE\n{a}'),
 'model half': ('model edited', 'Below is an article. Write it again with only half of its points: keep the ones a reader needs most, each with all the reasons, conditions and examples it has now, in the same words where you can; drop the other points completely, without a trace or a summary. Add nothing.' + END + 'ARTICLE\n{a}'),
 'person elaborated': ('person edited', 'Below is an article. Write it again with the same points in the same order, and give each point what you would normally give it if you were writing the article yourself: the reason why, the condition or qualification, a concrete example or comparison. Bring in no new main points. It becomes about half as long again.' + END + 'ARTICLE\n{a}'),
 'person completed': ('person edited', 'Below is an article. Write it again with everything it says, as it says it, and add the further main points you would normally include if you were asked for a complete article on this subject, placed where they fit. Don\'t elaborate the points that are there. It becomes about half as long again.' + END + 'ARTICLE\n{a}'),
}
def one(q):
    k, n = q; src, p = A[n]
    for _ in range(3):
        try: t = c.ask('claude-sonnet-5-6', p.replace('{a}', G[k][src])); r = json.loads(re.search(r'\{.*\}', t, re.S).group(0), strict=False)['article'].strip(); print(n, k, w(G[k][src]), '->', w(r), flush=True); return n + '|' + k, r
        except Exception as e: err = e
    print('lost', q, repr(err)[:150], flush=True); return n + '|' + k, None
def halves(k):   # the person's first half, the model's second half, cut at paragraph ends
    def cut(t): P = [p for p in t.split('\n\n') if p.strip()]; i = min(range(1, len(P)), key=lambda i: abs(sum(map(w, P[:i])) - w(t) / 2)); return '\n\n'.join(P[:i]), '\n\n'.join(P[i:])
    return cut(G[k]['person edited'])[0] + '\n\n' + cut(G[k]['model edited'])[1]
with cf.ThreadPoolExecutor(8) as ex: O = {k: v for k, v in ex.map(one, [(k, n) for k in G for n in A]) if v}
O.update({'person then model|' + k: halves(k) for k in G}); json.dump(O, open('t-arms.json', 'w'), ensure_ascii=False); print('DONE', len(O), flush=True)
