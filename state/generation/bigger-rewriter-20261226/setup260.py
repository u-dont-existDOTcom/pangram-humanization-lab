# PLAN-UNSEEN.md: twelve inputs of HumanizerEval nobody here has worked with, and the scripts of tonight under fixed names.   python3 setup260.py
import csv, hashlib, json, re
IDS = [2, 8, 13, 14, 19, 22, 25, 27, 33, 39, 44, 50]; w = lambda t: len(t.split()); N = ['N%02d' % i for i in IDS]
S = {s['sample_id']: s for s in csv.DictReader(open('/home/joel/claude-work/hip-test/evalread/source-texts-nov.csv', encoding='utf-8-sig'))}; F = json.load(open('fresh60.json')); A = {}; I = []
for i in IDS:
    s = S['sample_%03d' % i]; h = hashlib.sha256(s['text'].encode()).hexdigest(); assert h == s['sha256'], i; g = s['genre'].lower(); t = s['topic'].strip().rstrip('.'); t = t[0].lower() + t[1:]
    A['N%02d' % i] = q = 'Write %s %s of about %d words, for a general audience, on this subject: %s.' % ('an' if g[0] in 'aeiou' else 'a', g, round(w(s['text']), -1), t); F['N%02d' % i] = dict(by=s['source_model'], request=q, text=s['text'].strip()); I.append(dict(id='N%02d' % i, sample=s['sample_id'], by=s['source_model'], genre=s['genre'], topic=s['topic'], words=w(s['text']), sha256=h))
json.dump(F, open('fresh60.json', 'w'), ensure_ascii=False, indent=1); json.dump(I, open('inputs260.json', 'w'), ensure_ascii=False, indent=0); json.dump(N, open('ids260.json', 'w'))
# notes: as plan190.py, the whole request is kept for the walk
s = open('plan190.py').read(); i = s.index('A = {'); j = s.index('def bare(t)'); s = s[:i] + 'A = ' + repr({k: ('given', q) for k, q in A.items()}) + '\n' + s[j:]; s = s.replace('job144/gen190.json', 'job144/gen260.json').replace('PLAN-SAME-INPUTS.md', 'PLAN-UNSEEN.md')
a = "r = dict(notes=N, extra=extra,"; assert s.count(a) == 1; s = s.replace(a, "r = dict(request=q, notes=N, extra=extra,"); open('plan260.py', 'w').write(s)
# the walk: 24 tries instead of 16, the rest as walk210.py
s = open('walk210.py').read(); i = s.index("IDS = ["); j = s.index("S = 'state210.json'"); s = s[:i] + "IDS = json.load(open('ids260.json')); " + s[j:].replace("S = 'state210.json'", "S = 'state260.json'", 1)
a = "q = R49 if d == 'N49' else re.search(r'<request>\\n(.*?)\\n</request>', G['hb|fresh|%s|1' % d], re.S)[1]"; assert s.count(a) == 1; s = s.replace(a, "q = m['request']").replace("G = J('job144/gen190.json')", "G = J('job144/gen260.json')").replace('_n=16', '_n=24').replace('sixteen', 'twenty-four'); open('walk260.py', 'w').write(s)
for f, g in (('pt210.py', 'pt260.py'), ('place210.py', 'place260.py')):
    t = open(f).read().replace('best210', 'best260').replace('pt210', 'pt260').replace('places210', 'places260').replace('gen220p', 'gen260p').replace('run220', 'run260').replace('units210', 'units260'); open(g, 'w').write(t)
t = open('small210.sh').read().replace('pt210', 'pt260'); open('small260.sh', 'w').write(t)
for f in ('go220.sh', 'guard220.sh'): open(f.replace('220', '260'), 'w').write(open(f).read().replace('220', '260').replace('PLAN-WALK.md', 'PLAN-UNSEEN.md').replace('-gt 1800', '-gt 2700'))
print([(x['id'], x['genre'], x['by'].split('/')[-1]) for x in I])
