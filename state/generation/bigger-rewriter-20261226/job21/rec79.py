import json, statistics as st
R = '../repo/state/generation/bigger-rewriter-20261226/RESULTS.md'; s = open(R).read(); Y = json.load(open('read79.json')); L = json.load(open('links79.json')); C = {n: list(json.load(open('checks%d.json' % n))) for n in (77, 78, 79)}
NAME = {'F01': 'balcony vegetable garden', 'F02': 'sleep for students', 'F03': 'onboarding remote employees', 'F04': 'electric car for a family', 'F05': 'job interview', 'F06': 'how tea became British', 'F07': 'compound interest', 'F08': 'puppy biting', 'F09': 'second language as an adult', 'F10': 'three days in Istanbul', 'F11': 'food waste in small restaurants', 'F12': 'AI tools and teachers', 'cc-1893da80266268': 'presentation aids', 'cc-2048fe1b5d58a8': 'reusing hackathon apps', 'cc-5f435296af3a4e': 'photo policies at events', 'cc-63854e4a2ef0c4': 'faith and the state', 'cc-69394d8774760a': 'home office', 'cc-7e10fb51fc8c46': 'cloud computing for firms', 'cc-87151ca71690ce': 'cost-benefit studies', 'cc-9f7e9b65a1be6a': 'choosing shoes', 'cc-b6845469d93f7e': 'storefronts for walkers', 'cc-b757dfb00d3ec2': 'changing careers', 'cc-cb2d8e5b4a40cf': 'secrecy of source code', 'cc-d2d8f8ad471284': 'government debt', 'B003': 'four-day week', 'B007': 'CDN', 'B014': 'clothes rental', 'B036': 'recurring tasks', 'B041': 'emergency fund', 'N1': 'saving electricity', 'N2': 'headphones', 'N3': 'Porto', 'N4': 'meetings'}
import re; d = lambda k: re.search(r'(F\d\d|cc-\w+|B\d{3}|N\d)', k)[1]; c = lambda k: '[%d%%](%s)' % (Y[k], L[k]); m = lambda K: 'mean %.0f%%, fully Human %d of %d' % (st.mean(Y[k] for k in K), sum(Y[k] >= 99 for k in K), len(K)); F79 = {d(k): k for k in C[79]}
hard = [k for k in C[79] if 'fresh' not in k]; H77 = {d(k): k for k in C[78]}
t = '\n'.join('| %s | %s | %s |' % (NAME[d(k)], c(k), c(F79[d(k)])) for k in C[77]); h = '\n'.join('| %s | %s | %s |' % (NAME[d(k)], c(H77[d(k)]), c(k)) for k in hard); rest = '; '.join('%s %s' % (NAME.get(d(k), d(k)), c(k)) for k in C[78] if d(k) not in F79)
s = s.rstrip() + '''

## 13:00 UTC, 28 Dec: Pangram's answer on 64 texts. Our own detectors don't lead to passes, neither when choosing among 64 tries nor when the writer learns from them. What decides is the draft

Joel signed in again at 12:09. 64 texts, 640 credits.

| fresh draft | best of 64 tries, before the learning round | the taught writer alone, at random |
|---|---|---|
%s
| **together** | %s | %s |

| old draft that has always been hard | best of 64 | the taught writer alone |
|---|---|---|
%s
| **together** | %s | %s |

The other old drafts, best of 64: %s. All 28 old ones: %s.

**What it says**
- **Choosing among 64 tries by our own detectors and the count of rows: no gain on the fresh drafts** (2 of 12, mean 44%%; at random or by clarity 3 of 12, 38%%; the first texts 5 of 12, 64%%). On the old drafts it helps a little (the twelve hard ones 1 of 12, mean 30%%, against 0 of 12, 14%% at random). The home office draft has its first fully Human version without Joel's hand.
- **The learning round doesn't make the writer pass more often**: 3 of 12 and 0 of 12, mean 34%% and 9%%. It learned to please our detectors, not Pangram. Second round (`pairs22.py`) called off.
- **Why** (`read79.py`, all 104 readings of the bigger writer): between drafts our detectors do go with Pangram a little (0.32 and 0.26). **Within one draft they know nothing** (0.09 and 0.13; rows 0.04, length 0.00, figures 0.12). The 0.77 and 0.82 of this morning came from telling drafts apart, not tries. More than half of all differences (56%%) lie between the drafts: compound interest 5 of 5 fully Human, tea 4 of 5; sleep, Istanbul, food waste, presentation aids, the four-day week and Porto never.
- So more tries, a better detector of this kind or more rounds are not the way. This agrees with 27 Dec, 04:20 and 05:20: a person's points passed in 37 of 39 texts, a model's in 3 of 32, with the same writer.

**What is being tried now** (`job24/`, `prep24.py`). A model's draft gets some points out of a person's article on the same subject, put in where they belong; everything in the draft stays. On the twelve subjects of 27 Dec, where both exist: (1) the draft's points alone, (2) with a quarter more from the person, (3) with all of the person's points that fit (about 45%% more), (4) the same, and as many commonplaces of the draft cut, (5) with as many striking points a model thinks up, (6) the person's points alone. If (3) or (4) passes and (5) doesn't, the product can look up what people have written on a subject and work it in, each addition with its source in the change log. That would be Joel's "rarer references" with a setting for how many.
''' % (t, m(C[77]), m([F79[d(k)] for k in C[77]]), h, m([H77[d(k)] for k in hard]), m(hard), rest, m(C[78]))
open(R, 'w').write(s + '\n'); print(s[-6200:][:3800])
