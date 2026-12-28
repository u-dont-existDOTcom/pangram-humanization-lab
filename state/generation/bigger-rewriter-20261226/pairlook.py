# where do muddle and invention come from? Persons' articles the writer learned from against its own texts, both read alone; and how much of an article its notes leave out (measurement only, by Claude Haiku).   python3 pairlook.py OUT.json
import concurrent.futures as cf, json, re, sys, random, statistics as st, ccheck as c
JL = lambda f: [json.loads(l) for l in open(f)]; T = {x['id']: x['text'] for x in JL('job7/src7.jsonl')}; N = {x['id']: x for x in JL('/mnt/hdd/home/joel/claude-train/run7/out/texts/notes7.jsonl')} if __import__('os').path.exists('/mnt/hdd/home/joel/claude-train/run7/out/texts/notes7.jsonl') else {}
F = json.load(open('/mnt/hdd/home/joel/claude-train/run12/out/texts/fresh12.json')); g = random.Random(4); w = lambda t: len(t.split()); ids = g.sample([i for i in T if i in N and 250 < w(T[i]) < 1300], 32); own = [(k, i) for k, v in F.items() for i, x in enumerate(v) if x['ended']]; g.shuffle(own); own = own[:32]
P1 = """Read each of the {n} articles below as a careful editor would, by itself. Give for each:
"clear": 1 to 10. 10: every sentence makes sense, the order is easy to follow. 5: understandable, with muddled or pointless places. 1: a mess.
"senseless": how many sentences make no sense, contradict each other or say nothing
"kind": instruction, explanation, opinion, story, news, review or other
Reply with JSON only: {{"1":{{"clear":0,"senseless":0,"kind":""}},"2":...}}
"""
P2 = """Below are {n} pairs. NOTES were taken from the ARTICLE. Count what the ARTICLE says that the NOTES don't have:
"facts": figures, names, people, organizations, dates, places, quotes, events
"own": things the writer tells about himself or herself
"other": reasons, examples, opinions, advice
Reply with JSON only: {{"1":{{"facts":0,"own":0,"other":0,"examples":["up to three, short"]}},"2":...}}
"""
def call(p, n):
    for _ in range(3):
        try: Z = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', p), re.S).group(0)); return [Z.get(str(i + 1)) for i in range(n)]
        except Exception as e: err = e
    return [None] * n
ch = lambda L: [L[i:i + 4] for i in range(0, len(L), 4)]; J = []
mix = [('person', i, T[i]) for i in ids] + [('writer', '%s#%d' % x, F[x[0]][x[1]]['t']) for x in own]; g.shuffle(mix)
for B in ch(mix): J.append(('alone', B, P1.format(n=len(B)) + ''.join('\n=== ARTICLE %d ===\n%s\n' % (i + 1, x[2]) for i, x in enumerate(B))))
for B in ch(ids): J.append(('notes', B, P2.format(n=len(B)) + ''.join('\n=== PAIR %d ===\nNOTES\n%s\n\nARTICLE\n%s\n' % (i + 1, '\n'.join('- ' + s for _, s in N[x]['notes']), T[x]) for i, x in enumerate(B))))
with cf.ThreadPoolExecutor(8) as ex: R = list(ex.map(lambda j: call(j[2], len(j[1])), J))
O = dict(alone=[], notes=[])
for (k, B, _), r in zip(J, R): O[k] += [dict(x=(x[:2] if k == 'alone' else x), r=z) for x, z in zip(B, r) if z]
json.dump(O, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
for a in ('person', 'writer'): L = [x['r'] for x in O['alone'] if x['x'][0] == a]; print(a, len(L), 'clear %.1f senseless %.1f' % (st.mean(z['clear'] for z in L), st.mean(z['senseless'] for z in L)), 'share 8 or more %.0f%%' % (100 * sum(z['clear'] >= 8 for z in L) / len(L)), sorted(z['clear'] for z in L))
L = [x['r'] for x in O['notes']]; print('left out of the notes, a text:', ' '.join('%s %.1f' % (q, st.mean(z[q] for z in L)) for q in ('facts', 'own', 'other'))); [print('  ', z['examples']) for z in L[:8]]
