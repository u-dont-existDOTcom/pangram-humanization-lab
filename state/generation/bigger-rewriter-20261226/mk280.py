# PLAN-LENGTH.md, part C: the scripts of run 260 with the length held; every change is asserted.
import json, re
def cp(a, b, *R):
    s = open(a).read()
    for x, y in R:
        assert s.count(x) >= 1, (a, x); s = s.replace(x, y)
    open(b, 'w').write(s); print(b, len(s))
N = [('260', '280')]
cp('walk260.py', 'walk280.py', ('ids260.json', 'ids260.json#'), ('state260.json', 'state280.json'), ('gen260.json', 'gen260.json#'), ("'wk|fresh|'", "'wl|fresh|'"), ("'wk|fresh|%s|1'", "'wl|fresh|%s|1'"),
   ("n = max(100, 36 * len(m['notes']) + 14 * sum(m['extra']))", "n = w(FR[d]['text'])"), ("'many', 'many', 'none', n)", "'some', 'some', 'none', n)"),
   ("J = lambda f: json.load(open(f)); w = lambda t: len(t.split())", "J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); FR = json.load(open('fresh60.json'))"),
   ("max(0, w(t) / 45 - len(got) - .5 * len(half - old))", "max(0, w(t) - 1.1 * x['words'] / N * (len(got) + .5 * len(half - old))) / 20"),
   ("w(x['text']) > 1.6 * x['words']", "w(x['text']) > 1.2 * x['words']"), ("w(x['text']) > .9 * x['words']", "w(x['text']) > .75 * x['words']"))
s = open('walk280.py').read().replace('.json#', '.json'); open('walk280.py', 'w').write(s)
cp('pt260.py', 'pt280.py', ('pt260-state.json', 'pt280-state.json'), ('best260.json', 'best280.json'))
cp('place260.py', 'place280.py', ("places260-%s.json", "places280-%s.json"), ('from pt260', 'from pt280'), ('best260.json', 'best280.json'), ("arm = 'p%s' % N", "arm = 'q%s' % N"), ("'many', 'many', 'none', max(80, round(1.1 * w(o['place'])))", "'some', 'some', 'none', max(70, round(.9 * w(o['place'])))"), ('gen260p', 'gen280p'), ('run260', 'run280'), ('units260-p', 'units280-p'))
cp('loop90.py', 'loop91.py', (', on purpose in other words and with more explanation; %s', ', on purpose in other words; %s'), ('- overexplained: what everybody knows is explained, or something is said again', '- overexplained: what everybody knows is explained, something is said again, or three sentences stand where one does (then say which has to go)'), ('telegram style, 5 to 35 words.', 'telegram style, 5 to 35 words. The article should be as long as the ORIGINAL: ask for half a sentence, never for more than the point.'), ("job80'", "job80'"))
cp('loop92.py', 'loop93.py', ('from loop90 import', 'from loop91 import'), (', on purpose in other words and with more explanation; %s', ', on purpose in other words; %s'), ('and it fits what stands before and after it.', 'and it fits what stands before and after it; of two that do, the shorter one.'), ("w(t) < 2.2 * w(s['old']) + 40", "w(t) < 1.3 * w(s['old']) + 20"))
cp('loop3b.sh', 'loop3c.sh', ('loop90.py', 'loop91.py'), ('loop92.py', 'loop93.py'))
cp('run260.sh', 'run280.sh', ('python3 plan260.py plan > plan260.log 2>&1 && ready', 'ready'), ('loop90.py', 'loop91.py'), ('loop3b.sh', 'loop3c.sh'), ('260', '280'), ('261', '281'), ('c90/w6', 'c90/w8'), ('w6$s', 'w8$s'), ('c90/k6-', 'c90/k8-'), (' k6 $R', ' k8 $R'), ('P=xp$N', 'P=yp$N'))
cp('go260.sh', 'go280.sh', ('260', '280')); cp('guard260.sh', 'guard280.sh', ('260', '280'))
import subprocess
for f in ('walk280.py', 'pt280.py', 'place280.py', 'loop91.py', 'loop93.py'): subprocess.run(['python3', '-m', 'py_compile', f], check=True)
for f in ('run280.sh', 'go280.sh', 'guard280.sh', 'loop3c.sh'): subprocess.run(['bash', '-n', f], check=True)
print(open('run280.sh').read()[:4200]); print(open('go280.sh').read())
