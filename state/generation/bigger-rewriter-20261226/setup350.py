# PLAN-TASTE.md, part 10: ten of HumanizerEval's 23 inputs nobody here has worked with, one of each kind; rule: number 5g + ((g + 2) mod 5) + 1 for kind g = 0 to 9, the next free one of the kind if that is used.   python3 setup350.py
import csv, hashlib, json
S = [s for s in csv.DictReader(open('/home/joel/claude-work/hip-test/evalread/source-texts-nov.csv', encoding='utf-8-sig'))]; F = json.load(open('fresh60.json')); w = lambda t: len(t.split()); I = []
for g in range(10):
    for j in range(5):
        n = 5 * g + (g + 2 + j) % 5 + 1; k = 'N%02d' % n
        if k not in F or k in json.load(open('ids350.json')) if __import__('os').path.exists('ids350.json') else k not in F: break
    else: print('kind', g, 'has none left'); continue
    s = next(x for x in S if x['sample_id'] == 'sample_%03d' % n); h = hashlib.sha256(s['text'].encode()).hexdigest(); assert h == s['sha256']; q = s['genre'].lower(); t = s['topic'].strip().rstrip('.'); t = t[0].lower() + t[1:]
    F[k] = dict(by=s['source_model'], request='Write %s %s of about %d words, for a general audience, on this subject: %s.' % ('an' if q[0] in 'aeiou' else 'a', q, round(w(s['text']), -1), t), text=s['text'].strip()); I.append(dict(id=k, sample=s['sample_id'], by=s['source_model'], genre=s['genre'], topic=s['topic'], words=w(s['text']), sha256=h))
json.dump(F, open('fresh60.json', 'w'), ensure_ascii=False, indent=1); json.dump(I, open('inputs350.json', 'w'), ensure_ascii=False, indent=0); json.dump([x['id'] for x in I], open('ids350.json', 'w'))
for x in I: print(x['id'], x['genre'], '|', x['topic'], '|', x['by'].split('/')[-1], x['words'])
