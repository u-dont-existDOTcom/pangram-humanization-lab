# the same content in another order, before the rewriter words it.   python replan.py MODEL IN.json OUT.json      IN {key:text}  OUT {key~way:text}      ways: r1 a new plan by the model, sh the draft's own sentences groups shuffled
import json, os, random, re, sys
R1 = """Below is a draft. Its content is final; its plan isn't. It goes point by point the way a machine lays out an essay: general opening, one tidy point a paragraph, a balanced "still", a summing-up at the end.
Make a new plan the way a person who knows the subject would tell it: begin in the middle of things with whatever is most concrete or most worth saying, let one thing lead to the next, take a reason or an example where it comes to mind instead of where an outline would put it, come back to something said before, give some points a sentence and others a whole long paragraph, put the general statement late or inside a paragraph, and stop when the last thing is said, without a summary.
Then write the draft out in that new order. Every claim, number, name, condition, reason, example and piece of advice of the draft must be in it once, with the same certainty; add nothing, no new facts, examples, people or experiences. It must still read as the same kind of text for the same readers and make sense from start to finish. Steps that have to follow each other keep their order. Plain paragraphs, no headings, no lists. About {w} words. Reply with the text only.

{t}"""
from vllm import LLM, SamplingParams
if __name__ == '__main__':
    mod, i, o = sys.argv[1:4]; D = json.load(open(i)); w = lambda s: len(s.split()); K = list(D); m = LLM(mod, gpu_memory_utilization=.9, max_model_len=12000, seed=7)
    kw = {'chat_template_kwargs': {'reasoning_effort': 'high'}} if 'gpt-oss' in mod else {}; X = m.chat([[dict(role='user', content=R1.format(t=D[k], w=round(w(D[k]) / 10) * 10))] for k in K], SamplingParams(temperature=.8, top_p=.95, max_tokens=9000, seed=7), use_tqdm=False, **kw); O = {}
    for k, x in zip(K, X):
        t = x.outputs[0].text; t = t.split('assistantfinal', 1)[1] if 'assistantfinal' in t else t; t = re.sub(r'\*\*|^#+ .*$|^---+$', '', t, flags=re.M).strip()
        if x.outputs[0].finish_reason == 'stop' and w(t) > 100: O[k + '~r1'] = t
        P = [p for p in D[k].split('\n\n') if p.strip()]; random.Random(k).shuffle(P); O[k + '~sh'] = '\n\n'.join(P)
    json.dump(O, open(o, 'w'), ensure_ascii=False); print('REPLANNED', len(O), {k: w(v) for k, v in O.items()}, flush=True)
