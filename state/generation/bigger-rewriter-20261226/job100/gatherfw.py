# more advice by people that may be used freely: United States federal sites (public domain), NHS and GOV.UK (Open Government Licence), and two blogs whose author gave up his copyright; found in FineWeb, before 30 November 2022.   python gatherfw.py OUT.jsonl FILES
import collections, hashlib, json, multiprocessing as mp, os, random, re, sys
from urllib.parse import urlparse
from gather100 import good
FED = re.compile(r'(^|\.)(energy|energysaver|energystar|ftc|consumer\.ftc|cdc|nih|medlineplus|fda|epa|usda|foodsafety|nps|irs|usa|sba|ssa|va|hud|dol|osha|cpsc|ready|fema|weather|noaa|nasa|loc|ed|studentaid|consumerfinance|health|cancer|womenshealth|hhs|medicare|fdic|sec|investor|state|cbp|tsa|dot|nhtsa|usgs|mymoney|fitness|nutrition|choosemyplate|myplate|bls|opm|archives|recreation|letsmove|stopbullying|smokefree|drugabuse|samhsa|acf|fs\.fed|fs|militaryonesource)\.gov$', re.I)
OGL = re.compile(r'(^|\.)(nhs|gov)\.uk$', re.I); FREE = re.compile(r'(^|\.)(zenhabits\.net|mnmlist\.com)$', re.I)
def lic(d): return 'public domain (US federal)' if FED.search(d) else 'OGL' if OGL.search(d) else 'uncopyrighted by its author' if FREE.search(d) else None
def one(f):
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download
    O = []; n = 0
    try: p = hf_hub_download('HuggingFaceFW/fineweb', f, repo_type='dataset', local_dir='fw')
    except Exception as e: return f, 0, [], repr(e)[:200]
    for b in pq.ParquetFile(p).iter_batches(columns=['url', 'text', 'date'], batch_size=20000):
        for u, t, c in zip(b['url'].to_pylist(), b['text'].to_pylist(), b['date'].to_pylist()):
            n += 1; d = urlparse(u).netloc.lower(); L = lic(d)
            if not L or str(c) >= '2022-11-30': continue
            q = good(t, u)
            if q: O.append(dict(id='fw-' + hashlib.sha1(u.encode()).hexdigest()[:14], text=q[0], do=q[1], you=q[2], how=q[3], url=u, date=str(c)[:10], licence=L))
    os.remove(p); return f, n, O, ''
if __name__ == '__main__':
    from huggingface_hub import HfApi
    out, k = sys.argv[1], min(24, int(sys.argv[2])); g = random.Random(7); F = []
    for dump in ('CC-MAIN-2014-23', 'CC-MAIN-2015-32', 'CC-MAIN-2016-30', 'CC-MAIN-2017-26', 'CC-MAIN-2018-17', 'CC-MAIN-2019-22', 'CC-MAIN-2020-29', 'CC-MAIN-2021-25'):
        try: L = [x.path for x in HfApi().list_repo_tree('HuggingFaceFW/fineweb', path_in_repo='data/' + dump, repo_type='dataset') if x.path.endswith('.parquet')]; F += g.sample(L, min(len(L), max(1, k // 8)))
        except Exception as e: print(dump, repr(e)[:200], flush=True)
    seen = set(); dom = collections.Counter(); N = 0
    with mp.Pool(8) as p, open(out, 'w') as f:
        for name, n, L, err in p.imap_unordered(one, F):
            z = 0; g.shuffle(L)
            for x in L:
                h = hashlib.sha1(x['text'][:300].encode()).hexdigest(); d = urlparse(x['url']).netloc
                if x['id'] in seen or h in seen or dom[d] >= 150: continue
                seen |= {x['id'], h}; dom[d] += 1; f.write(json.dumps(x, ensure_ascii=False) + '\n'); z += 1
            N += z; print('FILE', name, n, 'pages', z, 'kept,', N, 'in all', err, flush=True)
    print('GATHERED', N, dom.most_common(15), flush=True)
