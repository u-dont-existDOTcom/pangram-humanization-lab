# the same screening on the drafts themselves, before anything is written: what the author's own text leaves open.   python3 screendraft73.py ask OUT.json | show ANSWERS.json [KEY ...]
import json, sys, re, collections
from screen72 import P, num, screen
D = json.load(open('job18/drafts18.json')); F = json.load(open('fresh60.json')); G = json.load(open('job18/gen18.json')); T = {k: (t, re.search(r'<request>\n(.*?)\n</request>', G['s0|' + k], re.S)[1]) for k, t in D.items() if 's0|' + k in G}; T.update({'new|' + k: (x['text'], x['request']) for k, x in F.items()})
Q = P.replace('The POINTS are what the author wanted to say. The ARTICLE was written from them; its sentences are numbered.', 'The ARTICLE is the author\'s own draft; its sentences are numbered.').replace('or the article says something else than the points. Name both places', 'or a rule and its example don\'t fit. Name both places').replace('the points, the article itself or common knowledge', 'the article itself or common knowledge').replace('POINTS\n%s\n\n', '')
if __name__ == '__main__':
    if sys.argv[1] == 'ask': json.dump({k: Q % (q, num(t)) for k, (t, q) in T.items()}, open(sys.argv[2], 'w'), ensure_ascii=False); print(len(T))
    else:
        A = json.load(open(sys.argv[2])); C = collections.Counter(); O = {}
        for k, v in A.items():
            new, log, qs = screen(T[k][0], v); O[k] = dict(log=log, questions=qs); C.update('repaired ' + e['why'].split(':')[0] for e in log); C.update('asked ' + q['kind'] for q in qs)
            if any(z in k for z in sys.argv[3:]):
                print('\n==', k, len(T[k][0].split()), 'words'); [print('  %s\n   - %s\n   + %s' % (e['why'], e['old'][:260], e['new'][:260])) for e in log]; [print('  ? %s (%d of %d): %s\n     %s\n     %s\n       * %s' % (q['kind'], q['readers'], q['of'], q['what'], ' / '.join(q['place'])[:260], q['question'], '\n       * '.join(q['suggestions']))) for q in qs]
        print(len(A), 'drafts', dict(C)); json.dump(O, open('draft-questions73.json', 'w'), ensure_ascii=False, indent=1)
