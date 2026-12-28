import json, statistics as st
import more79 as m
R = '../repo/state/generation/bigger-rewriter-20261226/RESULTS.md'; s = open(R).read(); X = m.R; S, F = m.S, m.F6
N = {'1893': 'presentation aids', '2048': 'reusing hackathon apps', '5f43': 'photo policies at events', '6385': 'faith and the state', '6939': 'home office', '7e10': 'cloud computing for firms', '8715': 'cost-benefit studies', '9f7e': 'choosing shoes', 'b684': 'storefronts for walkers', 'b757': 'changing careers', 'cb2d': 'secrecy of source code', 'd2d8': 'government debt', 'F01': 'balcony vegetable garden', 'F02': 'sleep for students', 'F03': 'onboarding remote employees', 'F04': 'electric car for a family', 'F10': 'three days in Istanbul', 'F11': 'food waste in small restaurants', 'F05': 'job interview', 'F06': 'how tea became British', 'F07': 'compound interest', 'F08': 'puppy biting', 'F09': 'second language as an adult', 'F12': 'AI tools and teachers'}
c = lambda a, d: '[%d%%](%s)' % X[(a, d)] if (a, d) in X else 'no result came back'; full = lambda a, D: '%d of %d' % (sum(X[(a, d)][0] >= 99 for d in D if (a, d) in X), sum((a, d) in X for d in D)); mean = lambda a, D: '%.0f%%' % st.mean(X[(a, d)][0] for d in D if (a, d) in X)
def table(arms, heads, D):
    t = '| subject | ' + ' | '.join(heads) + ' |\n|' + '---|' * (len(arms) + 1) + '\n'; t += '\n'.join('| %s | ' % N[d] + ' | '.join(c(a, d) for a in arms) + ' |' for d in D); return t + '\n| **mean, fully Human** | ' + ' | '.join('%s, %s' % (mean(a, D), full(a, D)) for a in arms) + ' |'
one = ['model .95', 'own .95', 'few .95', 'all .95', 'swap .95']; two = ['bare .95', 'many .95', 'free .95', 'both .95']; six = ['model 1.0', 'bare .95', 'many .95', 'all .95', 'swap .95', 'free .95', 'both .95']
s = s.rstrip() + '''

## 14:35 UTC, 28 Dec: points out of articles by people do carry an AI draft (47%% to 80%% Human on average), points a model thinks up don't. But the texts get muddled, and long drafts still fail

253 readings, about 2,040 credits; 47 are left. The writer is the bigger one (n16) throughout; one finished try at random for each reading, nothing chosen.

**1. Twelve AI drafts, everything in the draft stays** (`job24/`, `prep24.py`)

%s

**2. The same with a freer editor** (`prep26.py`): Claude Sonnet cuts 30 to 50%% of the draft's points, those a reader knows or that repeat others, each with its reason; figures, conditions, warnings and recommendations stay.

%s

**3. The six fresh drafts that hardly ever passed** (1,300 words by gpt-oss-120b). The person's points come from one article each that a web search found (`web24.json`, with address and date: 2014 to 2021; the Istanbul one of 2018 was updated in 2024, two pages show no date).

%s

All readings of the draft's points alone with free word choice, the other six fresh drafts: %s.

**What it says**
- **It is where the points come from.** As many striking points thought up by Claude Sonnet change nothing (44%% against 47%%); a person's points on the same subject bring 66%%, with a freer editor 71%%, and with the writer's own reasons and asides on top 80%%. Against the draft alone that is 33 points more (standard error 13; 7 better, 1 worse), against the second reading of the draft alone 37 more on 18 drafts (standard error 10). A quarter of the points isn't enough (49%%).
- **The writer's own reasons and asides help too, without any source from outside**: 63%% against 56%%, and 7 of 12 fully Human against 5 of 11, the most of all ways. It learned them from people.
- **Fully Human rises less than the average**: 4 of 12 for the draft alone, 6 of 12 at best. With two readings, one each of the last two ways, 9 of 12 would have been through; with two readings of the draft alone 5 of 12.
- **Long drafts still fail**: 1 of 6 at best, though 42%% to 44%% instead of 4%%. Going on from the beginning that read Human took four of them a little further at best and none through (81, 71, 27, 16%%; another try of the electric car 29%%).

**4. What it costs.** Claude Haiku on the very texts that were read, the added points allowed (`rate31.py`, `rate32.py`; twelve subjects):

| per article | clear (of 10) | senseless | wrong | invented | left out | Human |
|---|---|---|---|---|---|---|
| the draft alone | 7.6 | 0.6 | 0.5 | 0.6 | 1.6 | 47%% |
| cut | 7.1 | 0.3 | 0.8 | 0.7 | 3.2 | 56%% |
| cut, with the writer's own reasons | 6.6 | 0.8 | 0.8 | 1.7 | 3.1 | 63%% |
| with a model's extra points | 6.1 | 1.6 | 0.3 | 1.6 | 1.1 | 44%% |
| with a person's points | 6.0 | 1.0 | 0.2 | 0.6 | 2.0 | 66%% |
| cut, with a person's points | 5.3 | 1.6 | 0.2 | 0.8 | 3.2 | 71%% |
| the same and the writer's own reasons | 5.3 | 1.8 | 0.5 | 1.8 | 3.2 | 80%% |

So the writer can't cope with points that were only pushed in between: the text jumps. **The muddle isn't what makes them pass**: a model's extra points muddle just as much (6.1) and bring nothing, and within one draft clearness hardly goes with the reading (-0.12, 101 texts).

**5. Word choice.** We let the writer choose only among the likelier words (top_p 0.95). On the person's points alone, short texts of 200 to 500 words:

%s

That looked like the missing piece at 14:03. **On AI drafts it changes nothing**: 44%% against 47%% for the draft alone, 67%% against 71%% and 55%% against 66%% with a person's points. Narrower is clearly bad. Texts made of a person's points alone are where the ceiling is: 11 of 12.

**Speed.** The page's own clock had been slowed down in the background tab; since 13:58 it runs at full speed (five texts a minute). Two results never came back (cost-benefit studies cut, presentation aids with hotter word choice); not bought again.

**Next**
1. Keep the gain and lose the muddle: place the person's points properly (grouped with what they explain, fewer, each with its link to the neighbour), and mend unclear sentences afterwards with the log (28 of 31 texts kept their reading that way at 01:40).
2. Long drafts: section by section with its own points, since what fails is mostly the later part.
3. For the product: every added point carries its source in the change log and can be taken out with one click; how many come in is the setting Joel asked for. Facts from a source have to be checked against it (one text made "16 percent" out of "from 28 to 12 percent" and named a magazine that wasn't in the source).

Machine: $2.52, given back at 14:24. No machine is rented.
''' % (table(one, ['the draft\'s points alone', 'as many extra points by a model', 'a quarter more, from a person', 'all that fit, from a person (45% more)', 'the same, a few commonplaces cut'], S), table(two, ['cut only', 'cut, writer adds reasons and asides', 'cut, with the person\'s points', 'both'], S), table(six, ['the draft\'s points alone (free word choice)', 'cut only', 'cut, writer adds reasons', 'with the person\'s points', 'a few cut', 'freer cut, person\'s points', 'both'], F), '; '.join('%s %s' % (N[d], c('model 1.0', d)) for d in 'F05 F06 F07 F08 F09 F12'.split()), table(['person .8', 'person .95', 'person 1.0', 'person hotter'], ['narrower (0.8)', 'as always (0.95)', 'all words (1.0)', 'all words, hotter (1.15)'], S))
open(R, 'w').write(s + '\n'); print(len(s))
