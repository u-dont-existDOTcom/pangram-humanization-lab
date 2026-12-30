# run 190 (PLAN-SAME-INPUTS.md): the scripts of run 170 with other file names, and the 15 inputs as drafts N..   python3 setup190.py
import csv, hashlib, json, re
IDS = [1, 7, 9, 15, 16, 18, 24, 26, 29, 32, 38, 40, 41, 47, 49]; w = lambda t: len(t.split())
S = {s['sample_id']: s for s in csv.DictReader(open('/home/joel/claude-work/hip-test/evalread/source-texts-nov.csv', encoding='utf-8-sig'))}; F = json.load(open('fresh60.json')); A = {}
for i in IDS:
    s = S['sample_%03d' % i]; assert hashlib.sha256(s['text'].encode()).hexdigest() == s['sha256'], i; g = s['genre'].lower(); t = s['topic'].strip().rstrip('.'); t = t[0].lower() + t[1:]
    A['N%02d' % i] = q = 'Write %s %s of about %d words, for a general audience, on this subject: %s.' % ('an' if g[0] in 'aeiou' else 'a', g, round(w(s['text']), -1), t); F['N%02d' % i] = dict(by=s['source_model'], request=q, text=s['text'].strip()); print('N%02d' % i, w(s['text']), q)
json.dump(F, open('fresh60.json', 'w'), ensure_ascii=False, indent=1)
for f in ('pt170.py', 'place170.py', 'round170.sh', 'go170.sh', 'guard170.sh', 'start170.sh', 'judge170.py'):
    s = open(f).read().replace('170', '190').replace('notes86', 'notes88').replace('PLAN-FRESH-M.md', 'PLAN-SAME-INPUTS.md').replace('Drafts M', 'Same inputs').replace('Twelve new drafts M', 'Same inputs'); open(f.replace('170', '190'), 'w').write(s)
s = open('round190.sh').read(); i = s.index('home(){'); j = s.index('loop(){')   # the laptop can't push at the moment: the files go to share, the cloud commits them
s = s[:i] + 'home(){ for f in $1; do cp $f share/; done; echo "$3 READY $1 $(date -u +%T)"; }\n' + s[j:]; s = s.replace('checks190.json', 'checks190.json'); open('round190.sh', 'w').write(s)
s = open('plan170.py').read(); i = s.index("A = {'M01'"); j = s.index('def bare(t)'); s = s[:i] + 'A = ' + repr({k: ('given', q) for k, q in A.items()}) + '\n' + s[j:]; s = s.replace('job144/gen170.json', 'job144/gen190.json').replace('PLAN-FRESH-M.md', 'PLAN-SAME-INPUTS.md'); assert 'gen190' in s; open('plan190.py', 'w').write(s)
s = open('mend180.py').read().replace('state180', 'state190').replace('best170', 'best190').replace('pt170', 'pt190').replace('mend180', 'mend190').replace("old = J('reader170.json')['text|' + d]; ", '').replace('read=[old]', 'read=[]').replace(", len(old))", ')'); open('mend190.py', 'w').write(s)
print(open('round190.sh').read())
