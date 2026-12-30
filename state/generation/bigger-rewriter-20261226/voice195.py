# why do formal kinds of text fail? The same notes with another voice, and with another kind of text asked for; first writings only.   python3 voice195.py make | texts CHECKS.json
import json, re, sys
from pt190 import body, near, h, w
G = {k: v for k, v in json.load(open('job144/gen190.json')).items() if k != '_n'}; T = ['N15', 'N16', 'N24', 'N32', 'N38', 'N40', 'N47', 'N49']; OWN = ('N24', 'N47', 'N49')   # told by an "I" in the draft
ASK = {'N15': 'Write a blog post about how a catering firm (an invented one) deals with busy and slow seasons.', 'N16': 'Write a blog post about why local newspapers matter.', 'N24': 'Write a personal blog post by a software tester about why they want to study human-computer interaction.', 'N32': 'Write a blog post about what wildfire smoke does to the air.', 'N38': 'Write a blog post about how a trial of flexible working hours went at a company.', 'N40': 'Write a blog post about how customer support and engineering can hand work over to each other better.', 'N47': 'Write a personal blog post by a new employee who got a schedule wrong and owned up to it.', 'N49': 'Write a personal blog post by a volunteer at a food pantry about learning to listen.'}
sec = lambda d: [k for k in G if k.split('|')[2] == d]
if sys.argv[1] == 'make':
    O = {}
    for d in T:
        for k in sec(d):
            v = 'own' if d in OWN else 'light'; p = G[k]; assert p.count('voice: none') == 1; a = p.replace('voice: none', 'voice: ' + v); O['v|' + k] = a; O['b|' + k] = re.sub(r'<request>\n.*?\n</request>', lambda m: '<request>\n' + ASK[d] + (' This is part %s of 2.' % k[-1] if len(sec(d)) > 1 else '') + '\n</request>', a, count=1, flags=re.S)
    json.dump(dict(O, _n=8), open('job144/gen195.json', 'w'), ensure_ascii=False); print(len(O)); print([re.search(r'<request>\n(.*?)\n', G[k])[1][:200] for d in T for k in sec(d)])
else:
    X = '/mnt/hdd/home/joel/claude-train/run190/out/texts/'; A = json.load(open(X + 'gen190.json')); B = json.load(open(X + 'gen195.json')); H = {k: v for k, v in json.load(open('job144/gen195.json')).items() if k != '_n'}; R = {}
    for d in T:
        for arm, S, Q, pre in (('raw', A, G, ''), ('voice', B, H, 'v|'), ('blog', B, H, 'b|')):
            t = '\n\n'.join(body(S[pre + k][near(pre + k, S, Q)[0]]['t']) for k in sec(d)); R['%s|%s' % (arm, d)] = h(t)
    json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print({k: w(v['text']) for k, v in R.items()}, sum(w(v['text']) for v in R.values()))
