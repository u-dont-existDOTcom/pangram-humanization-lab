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
