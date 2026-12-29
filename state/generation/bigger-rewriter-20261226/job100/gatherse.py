# people's advice from Stack Exchange (CC BY-SA, dump of 2022), the sites about everyday things: long, well-liked answers that stand by themselves.   python gatherse.py OUT.jsonl
import collections, hashlib, html, json, os, random, re, sys
from huggingface_hub import HfApi, hf_hub_download
S = ('lifehacks money parenting gardening travel cooking workplace diy bicycles fitness pets academia expatriates outdoors interpersonal writers writing productivity mechanics woodworking sustainability photo freelancing pm startups genealogy languagelearning martialarts health medicalsciences vegetarianism music sound crafts coffee homebrew sports running poker boardgames matheducators cseducators hsm moderators ebooks law politics history skeptics buddhism english ell literature movies').split()
EVERY = set('lifehacks money parenting gardening travel cooking workplace diy bicycles fitness pets academia expatriates outdoors interpersonal writers writing productivity mechanics woodworking sustainability photo freelancing pm startups genealogy languagelearning martialarts health medicalsciences vegetarianism music crafts coffee homebrew matheducators ebooks'.split())
def plain(t):
    t = re.sub(r'<pre>.*?</pre>', ' §CODE§ ', t, flags=re.S); t = re.sub(r'<li>\s*(?:<p>)?', '\n\n', t); t = re.sub(r'<(/p|/h\d|/li|/ul|/ol|/blockquote|br\s*/?|hr\s*/?)>', '\n\n', t); t = html.unescape(re.sub(r'<[^>]+>', '', t)); return '\n\n'.join(p for p in (re.sub(r'\s+', ' ', p).strip() for p in t.split('\n')) if p)
def good(t):
    n = len(t.split()); P = t.split('\n\n')
    if not 240 <= n <= 1300 or len(P) < 3 or '§CODE§' in t or 'http' in t or 'www.' in t: return False
    if re.search(r"\b(OP|your question|you asked|the other answer|other answers|as others|accepted answer|upvote|down ?vote|this answer|my answer|the question|comments?|you mention|you describe|you say|you said|you wrote|edit:|update:|tl;dr|stack ?exchange|duplicate)\b", t, re.I): return False
    return len(re.findall(r'[{}\\<>|=]', t)) < 4 and len(re.findall(r'\d', t)) < .035 * len(t) and sum(len(p.split()) for p in P if p[-1:] in '.!?"”):;') > .8 * n
if __name__ == '__main__':
    F = [x for x in HfApi().list_repo_files('HuggingFaceH4/stack-exchange-preferences', repo_type='dataset') if x.endswith('.parquet')]; O = []; c = collections.Counter(); import pyarrow.parquet as pq
    for f in F:
        site = f.split('/')[-2].split('.')[0]
        if site not in EVERY or 'meta' in f: continue
        try: p = hf_hub_download('HuggingFaceH4/stack-exchange-preferences', f, repo_type='dataset', local_dir='se')
        except Exception as e: print(f, repr(e)[:150], flush=True); continue
        L = []
        for b in pq.ParquetFile(p).iter_batches(batch_size=5000):
            for r in b.to_pylist():
                if str(r.get('date', '')) >= '2022/11': continue
                best = None
                for a in r['answers']:
                    if (a.get('pm_score') or 0) < 3: continue
                    t = plain(a['text'])
                    if good(t) and (best is None or a['pm_score'] > best[0]): best = (a['pm_score'], t, a)
                if best: L.append(dict(id='se-' + hashlib.sha1(('%s%s' % (site, best[2]['answer_id'])).encode()).hexdigest()[:14], text=best[1], do=best[0] / 100, you=0, how=True, url='%s %s' % (site, best[2]['answer_id']), date=str(r.get('date')), licence='CC BY-SA', author=best[2].get('author')))
        L.sort(key=lambda x: -x['do']); c[site] = len(L[:420]); O += L[:420]; os.remove(p)
        print(site, len(L), flush=True)
    random.Random(1).shuffle(O); O = O[:8000]; open(sys.argv[1], 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in O)); print('GATHERED', len(O), dict(c), flush=True)
