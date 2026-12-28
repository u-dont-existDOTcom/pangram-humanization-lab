# the same 32 articles as pairlook.py: how much do the filled notes still leave out? (Claude Haiku, measurement only)   python3 pairlook13.py
import concurrent.futures as cf, json, re, statistics as st, ccheck as c
s = open('pairlook.py').read(); P2 = re.search(r'P2 = """(.*?)"""', s, re.S)[1]; N = {x['id']: x for x in map(json.loads, open('/mnt/hdd/home/joel/claude-train/run13/out/texts/notes13.jsonl'))}; ids = [x['x'] for x in json.load(open('pairlook.json'))['notes']]; before = [x['r'] for x in json.load(open('pairlook.json'))['notes']]
def call(B):
    p = P2.format(n=len(B)) + ''.join('\n=== PAIR %d ===\nNOTES\n%s\n\nARTICLE\n%s\n' % (i + 1, '\n'.join('- ' + z for _, z in N[x]['notes']), N[x]['text']) for i, x in enumerate(B))
    for _ in range(3):
        try: Z = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', p), re.S).group(0)); return [Z.get(str(i + 1)) for i in range(len(B))]
        except Exception as e: err = e
    return []
with cf.ThreadPoolExecutor(8) as ex: R = [z for r in ex.map(call, [ids[i:i + 4] for i in range(0, len(ids), 4)]) for z in r if z]
for n, L in (('before', before), ('now', R)): print(n, len(L), ' '.join('%s %.1f' % (q, st.mean(z[q] for z in L)) for q in ('facts', 'own', 'other')))
[print('  ', z['examples']) for z in R[:8]]
