# what differs between a person's points and a model's on the same subject, both written out by the same model? Claude Sonnet counts, blind to whose they are; per 100 words
import concurrent.futures as cf, json, re, statistics as st, ccheck as c
G = {**json.load(open('genhum.json')), **json.load(open('fresh.json'))}; w = lambda s: len(s.split())
P = """Read the text and take it apart. Count:
"points": different main points (claims or pieces of advice that could stand alone)
"reasons": how often a point gets a reason or explanation (because, so that, since, or a sentence that explains why)
"conditions": conditions, qualifications, limits and exceptions attached to a point (if, unless, when, depending on, may, not always)
"examples": concrete examples, scenes or little cases made up to illustrate a point
"contrasts": sentences built on a contrast (not X but Y, X rather than Y, X, while Y)
"triples": lists of three or more parallel items inside a sentence
"particulars": facts tied to a real named person, place, study, firm, date or figure
"answers objections": times the text anticipates what a reader may object or get wrong and answers it
"even": from 0 to 10, how evenly the space is shared among the points (10: every point gets the same treatment)
"gaps": from 0 to 10, how many things a careful reader would expect on this subject are left out without a word (10: a lot)
Reply with JSON only, all ten keys, numbers.

"""
def one(q):
    k, s = q; t = G[k][s]
    for _ in range(3):
        try: return k, s, w(t), json.loads(re.search(r'\{.*\}', c.ask('claude-sonnet-5-6', P + t), re.S).group(0))
        except Exception as e: err = e
    print('lost', q, repr(err)[:100])
with cf.ThreadPoolExecutor(8) as ex: R = [x for x in ex.map(one, [(k, s) for k in G for s in ('person', 'model')]) if x]
json.dump(R, open('anatomy.json', 'w'))
for f in ('points', 'reasons', 'conditions', 'examples', 'contrasts', 'triples', 'particulars', 'answers objections', 'even', 'gaps'):
    v = {s: {k: (x[f] if f in ('even', 'gaps') else 100 * x[f] / n) for k, q, n, x in R if q == s} for s in ('person', 'model')}; K = [k for k in v['person'] if k in v['model']]
    print('%-20s person %.2f model %.2f | higher in the model\'s in %d of %d, equal %d' % (f, st.mean(v['person'][k] for k in K), st.mean(v['model'][k] for k in K), sum(v['model'][k] > v['person'][k] for k in K), len(K), sum(v['model'][k] == v['person'][k] for k in K)))
