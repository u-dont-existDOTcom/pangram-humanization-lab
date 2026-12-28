set -e
cd ~/claude-work/hip-test/run3; mkdir -p job17; H=/mnt/hdd/home/joel/claude-train
cat > job17/plan17.py <<'E'
# the points are changed before anything is written: a big open model works the notes over the way a good editor does, in five ways, eight tries each; every line says which old points it comes from or that it is new.   python plan17.py MODELDIR OUT.json [N]
import json, re, sys
HEAD = """You work over the NOTES for an article before somebody writes it. The notes come from a text by an AI assistant: complete, even, and flat. It lists things without saying why they matter, says what every reader knows already, gives everything the same weight and ends with general remarks.

"""
WAYS = dict(
 editor="""Work like a strict editor:
- Cut what every reader of this article knows already, what is said twice, and the general remarks at the start and the end.
- For what stays, say why it matters or how it works, wherever the notes don't: the reason, what happens otherwise, what it depends on.
- What matters most gets the most room, small things a few words.""",
 practice="""Work like somebody who has done this for years and explains it to a friend:
- Begin where the trouble usually begins, not with an introduction. The order is the one in which things come up in practice.
- Say which of the points make the difference and which hardly matter, and why. Say what people get wrong and what it costs them.
- Leave out what such a person would never bother to mention.
- Don't invent experiences, cases or an "I".""",
 thread="""Work like a writer who has one thing to say:
- Find the one thought that holds the most useful points together. The article follows it from beginning to end; every point is there because of it.
- Points that don't belong to it are left out, or named in passing if the reader must know them.
- Develop the points that stay: reason, consequence, exception, what follows for the reader.""",
 doubts="""Work like a writer who hears the reader's objections:
- Order the points by the questions a sceptical reader would ask one after the other: Is that true? Why should I? What does it cost me? What if it doesn't work?
- Answer each with the points from the notes, and with the reason that makes the answer convincing. Admit where the notes only say "may" or where it depends.
- Leave out what answers no question.""",
 light="""Change little, but where it counts:
- Keep the order. Cut the general remarks and what is said twice.
- Wherever things are only named in a row, keep the two that matter and say what each is good for.
- Add three or four plain reasons, and two comparisons nobody would expect that make a point clearer.""")
TAIL = """

In every case:
- Figures, names, dates, conditions, warnings and steps the reader needs stay correct and stay in, unless the whole point goes. Keep the degree of certainty (may, often, never).
- New lines may hold only reasons, consequences, comparisons and plain explanations that a well-informed reader would accept. No new figures, names, studies, quotes, places, cases or experiences.
- Telegram style: key words, no full sentences, one thought a line.

Reply like this, nothing else:
[numbers of the old notes the line comes from] note
[new] note
...
LEFT OUT
[number] why, in a few words

REQUEST
%s

NOTES
%s"""
def parse(t, n):
    t = t.split('assistantfinal')[-1]; body, _, out = t.partition('LEFT OUT'); L = []
    for l in body.split('\n'):
        m = re.match(r'\s*(?:[-*]\s*)?\[([^\]]*)\]\s*(.+)', l)
        if m and len(m[2].split()) > 1: L.append([sorted({int(x) for x in re.findall(r'\d+', m[1]) if 0 < int(x) <= n}), m[2].strip()])
    return L, [l.strip() for l in out.split('\n') if l.strip()]
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    T = json.load(open('test13.json')); n = int(sys.argv[3]) if len(sys.argv) > 3 else 8; J = [(k, v) for k in T for v in WAYS]; m = LLM(sys.argv[1], gpu_memory_utilization=.92, max_model_len=14000, seed=17, max_num_seqs=64); O = {}
    M = [[dict(role='user', content=HEAD + WAYS[v] + TAIL % (T[k]['request'], '\n'.join('%d %s' % (i, s) for i, s in enumerate(T[k]['notes'], 1))))] for k, v in J]
    for (k, v), r in zip(J, m.chat(M, SamplingParams(n=n, temperature=1.0, top_p=.98, max_tokens=6000, seed=17), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'})):
        for i, o in enumerate(r.outputs):
            L, out = parse(o.text, len(T[k]['notes']))
            if len(L) >= 6: O['%s|%s~%d' % (v, k, i)] = dict(notes=[s for _, s in L], src=[a for a, _ in L], left=out)
    json.dump(O, open(sys.argv[2], 'w'), ensure_ascii=False); B = {q: '\n'.join(x['notes']) for q, x in O.items()}; B.update({'asis|%s~0' % k: '\n'.join(x['notes']) for k, x in T.items()}); json.dump(B, open('bare17.json', 'w'), ensure_ascii=False); print('PLANS', len(O), 'of', len(J) * n, flush=True)
E
cat > job17/sel17.py <<'E'
# per draft: the plan as it was, the two plans our notes detector takes most for a person's, and one at random; the writer gets them with nothing left to its own invention.   python sel17.py
import json, random, collections, statistics as st
from build13 import head
T = json.load(open('test13.json')); O = json.load(open('out/texts/plans17.json')); W = json.load(open('out/texts/w8n-plans17.json')); g = random.Random(17); C = collections.defaultdict(list); Q = {}; way = collections.defaultdict(list)
for k, x in O.items():
    v, r = k.split('|', 1); d = r.rsplit('~', 1)[0]; n = len(T[d]['notes']); kept = len({a for s in x['src'] for a in s}) / n; new = sum(not s for s in x['src']) / len(x['src']); x.update(kept=kept, new=new); way[v].append((W[k][0], kept, new, len(x['notes']) / n))
    if kept >= .45 and new <= .5: C[d].append((W[k][0], k))
for v, L in way.items(): print('%-9s %3d plans, notes detector %.1f, points kept %.0f%%, new lines %.0f%%, lines x%.2f' % (v, len(L), st.median(x[0] for x in L), 100 * st.mean(x[1] for x in L), 100 * st.mean(x[2] for x in L), st.mean(x[3] for x in L)))
b = [W['asis|%s~0' % d][0] for d in T]; print('as they were: median %.1f; best plan of each draft: median %.1f' % (st.median(b), st.median(max(c)[0] for c in C.values())))
for d, c in C.items():
    c.sort(reverse=True); pick = [('best', c[0][1])] + ([('second', next((k for _, k in c[1:] if k.split('|')[0] != c[0][1].split('|')[0]), c[1][1]))] if len(c) > 1 else []) + [('any', g.choice(c)[1])]; L = T[d]['notes']; Q['asis|' + d] = head(T[d]['request'], L, 'none', 'none', 'none', T[d]['words'])
    for t, k in pick: N = O[k]['notes']; Q['%s|%s' % (t, d)] = head(T[d]['request'], N, 'none', 'none', 'none', max(300, min(1.25, len(N) / len(L)) * T[d]['words'])); O[k]['used'] = t
json.dump(Q, open('gen17.json', 'w'), ensure_ascii=False); json.dump(Q, open('out/texts/gen17.json', 'w'), ensure_ascii=False); json.dump(O, open('out/texts/plans17.json', 'w'), ensure_ascii=False); print('PROMPTS', len(Q), flush=True)
E
cat > job17/extra17.sh <<'E'
# after the two writers: other plans, chosen by the notes detector, written by both writers
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True HF_HUB_ENABLE_HF_TRANSFER=1 WHOLE=1; V=${V:-/root/v/bin/python}; M=${M:-/root}; say(){ echo "== $(date -u +%T) $*"; }
[ -n "$DRY" ] && echo ok > l5 || python -c "from huggingface_hub import snapshot_download as d; print(d('openai/gpt-oss-120b', ignore_patterns=['original/*','metal/*']))" > l5 2>/dev/null; say "big model there"
until grep -qa "JOB READY" job.log; do sleep 2; done
$V plan17.py $(tail -1 l5) out/texts/plans17.json 8 > p1.log 2>&1; grep -a "^PLANS" p1.log || tail -5 p1.log
DET_MODEL=Qwen/Qwen3-4B-Base python det.py score w8n bare17.json out/texts/w8n-plans17.json 2>&1 | grep ^SCORED; python sel17.py; say "PLANS CHOSEN"
flat(){ python -c "import json; O=json.load(open('out/texts/$1.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))"; DET_MODEL=Qwen/Qwen3-4B-Base python det.py score w8 flat.json out/texts/w8-$1.json 2>&1 | grep ^SCORED; }
if [ -d $M/mn16 ]; then $V gen7.py $M/mn16 gen17.json out/texts/p16.json 12 > g16.log 2>&1; grep -a ^WRITTEN g16.log || tail -4 g16.log; flat p16; say "n16 WROTE THE PLANS"; rm -rf $M/mn16; fi
[ -d $M/mn15 ] || MERGE_BASE=$(tail -1 l2) python merge.py $M/n15 $M/mn15 2>&1 | grep ^MERGED
$V gen7.py $M/mn15 gen17.json out/texts/p15.json 12 > g15.log 2>&1; grep -a ^WRITTEN g15.log || tail -4 g15.log; flat p15; say "n15 WROTE THE PLANS"; echo done > out/texts/extra17.txt
E
bash -n job17/extra17.sh; ls -la job17 | awk '{print $5,$9}'
