# pairs from Joel's habits run backwards: an open model undoes in a good article what he does to a draft. The article stays the person's side.   python back.py MODEL IN.jsonl OUT.jsonl [N]
import json, os, random, re, sys
mod, inp, out = sys.argv[1:4]; H = [json.loads(l) for l in open(inp)]; H = H[:int(sys.argv[4])] if len(sys.argv) > 4 else H; w = lambda s: len(s.split())
HAB = {
 'squeeze': 'Squeeze. Where the writer takes a few clauses to explain something, say it in one dense sentence with noun phrases; where the writer goes through things one by one, make it a list of three or more inside a sentence.',
 'even': 'Make it even. Build the items and the paragraphs the same way, one like the other, all about the same length, each with its topic sentence first.',
 'blur': 'Blur who does what to whom. Use general words (people, individuals, users, factors, aspects, this, it, the process) where the writer is exact and where nothing depends on it.',
 'cut the joins': 'Cut the joins. Split sentences that the writer joined with so, because, but, which, and leave out the words that show why one thing follows from another; put a neutral "Additionally", "Moreover" or "However" in some of the gaps.',
 'neutral': 'Take the voice out. No spoken words, no asides, no contractions, nobody speaks to anybody: neutral statements in place of "you" and of commands. What the writer tells of their own life stays as a fact, in the first person.',
 'late': 'Bring the point late. Open with a general sentence on why the subject matters, then say what the article will cover, and let the main point come after that.',
 'contrast': 'Put in contrasts: "not X but Y", "rather than", "while X, Y", "not only X but also Y", balanced halves.',
 'closers': 'Close things off. End several paragraphs with a sentence that sums up or sounds wise, and end the article with a rounded conclusion that says the main point again.',
 'jargon': 'Take the learned word where the writer takes the plain one, and use a term without explaining it if the writer explained it in passing.',
}
P = """Below is an article by a good writer. An editor's work on it has to be undone: turn it into the smooth, dense, even article an AI assistant would have written with exactly the same content.

Do all of this, thoroughly, in every paragraph:
{h}
What has to stay, in every case: each claim, step, example, opinion, name, figure, date, condition, limit and warning, with the same degree of certainty ("may" stays "may", "some" stays "some"). Being dense means saying the same in fewer and heavier words, never leaving a thing out. Go through the article paragraph by paragraph so that nothing gets lost. Add no fact, example, reason or advice of your own.{must} Use your own sentences: no run of more than five of the writer's words in a row, except names and quotations.
About {n} words, plain paragraphs, no headings, no bullet points, no remarks about what you did. Reply with the article only.

ARTICLE
{t}"""
def must(t):   # names and figures that have to turn up again
    N = re.findall(r'\b\d[\d.,:%/-]*\d%?|\b\d%?', t) + re.findall(r'(?<=[a-z,;:(] )(?:[A-Z][\w\'-]+(?: (?:of|the|and|de|for) (?=[A-Z]))?(?: [A-Z][\w\'-]+)*)', t); N = [n.strip('.,;:') for n in N]; O = list(dict.fromkeys(n for n in N if len(n) > 1 and n not in ('I', "I'm", "I've")))
    return O[:45]
def prompt(x):
    g = random.Random(x['id'] + 'back'); K = ['squeeze', 'even'] + g.sample([k for k in HAB if k not in ('squeeze', 'even')], g.choice([3, 4, 5])); g.shuffle(K); M = must(x['human'])
    return K, P.format(h=''.join('- ' + HAB[k] + '\n' for k in K), n=round(w(x['human']) * g.uniform(.88, 1.05) / 10) * 10, t=x['human'], must='\nThese names and figures all have to be in it: ' + '; '.join(M) + '.' if M else '')
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    kw = {'reasoning_effort': 'low'} if 'gpt-oss' in mod else {'enable_thinking': False} if 'Qwen3' in mod else None
    m = LLM(mod, gpu_memory_utilization=.88, max_model_len=8192, seed=5, **({'limit_mm_per_prompt': {'image': 0}} if 'gemma' in mod else {})); Q = [prompt(x) for x in H]
    X = m.chat([[dict(role='user', content=p)] for _, p in Q], SamplingParams(temperature=.8, top_p=.95, max_tokens=3500, seed=5), use_tqdm=False, **({'chat_template_kwargs': kw} if kw else {})); n = 0
    with open(out, 'w') as f:
        for x, (k, _), r in zip(H, Q, X):
            t = r.outputs[0].text; t = t.split('assistantfinal')[-1] if 'gpt-oss' in mod else t; t = re.sub(r'\*\*|^#+ .*$', '', t, flags=re.M).strip()
            if r.outputs[0].finish_reason == 'stop' and w(t) > 80: f.write(json.dumps(dict(id=x['id'], human=x['human'], ai=t, habits=k, writer=mod), ensure_ascii=False) + '\n'); n += 1
    print('WRITTEN', out, n, 'of', len(H), flush=True)
