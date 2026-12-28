# while the machine waits for the writer: a second look at the training notes, by the bigger open model, in portions that are saved one by one. It stops as soon as the writer has arrived.   python fill19.py MODELDIR
import gzip, json, os, re, sys
C1 = """NOTES were taken from the ARTICLE, so that somebody who never sees it could write an article with exactly the same content. The notes are nearly complete. Find what is still missing.

Go through the ARTICLE sentence by sentence and ask: could this sentence be written from the notes alone, without inventing anything? For each thing that couldn't, write one line:
after NUMBER: kind: note
NUMBER is the number of the note it belongs behind (0 for the very beginning). Kind is one of:
fact: a figure, name, person, organization, place, date, title, event, condition, or a quote (who said it and the words)
own: something the writer tells about himself or herself, about his or her work, family or experiences
point, step, reason, example, aside

Also list notes that say something the ARTICLE doesn't say (for instance because it stood in a caption or a byline that was taken out):
drop NUMBER

Telegram style, key words; only names, figures, titles and quotes stay as they are. Nothing the notes already say in other words. If nothing is missing, reply NONE. Reply with these lines only.

NOTES
%s

ARTICLE
%s"""
final = lambda t: t.split('assistantfinal')[-1]
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    N = [json.loads(l) for l in gzip.open('notes13.jsonl.gz', 'rt')]; N = [x for x in N if (x['clear'] or 0) >= 7]; m = LLM(sys.argv[1], gpu_memory_utilization=.9, max_model_len=12000, seed=19, max_num_seqs=128); out = open('out/texts/notes19.jsonl', 'w'); put = gone = n = 0
    for a in range(0, len(N), 400):
        if not os.environ.get('GO') and os.path.exists('n16/adapter_model.safetensors'): print('the writer has arrived, stopping', flush=True); break
        L = N[a:a + 400]; R = m.chat([[dict(role='user', content=C1 % ('\n'.join('%d %s: %s' % (i, k, s) for i, (k, s) in enumerate(x['notes'], 1)), x['text']))] for x in L], SamplingParams(temperature=.3, max_tokens=5000, seed=19), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'})
        for x, r in zip(L, R):
            t = final(r.outputs[0].text).split('\n'); K = x['notes']; new = [(int(q[1]), q[2].lower(), q[3].strip()) for q in (re.match(r'[\s\-*]*after\s+(\d+)\W+(fact|own|point|step|reason|example|aside)\W{1,3}(.+)', l.strip(), re.I) for l in t) if q]; drop = {int(q[1]) for q in (re.match(r'[\s\-*]*drop\s+(\d+)', l.strip(), re.I) for l in t) if q}
            if len(drop) > .2 * len(K): drop = set()
            F = [[k, s] for i, k, s in new if i == 0]
            for i, q in enumerate(K, 1): F += ([] if i in drop else [q]) + [[k, s] for j, k, s in new if j == i or (j > len(K) and i == len(K))]
            out.write(json.dumps(dict(x, notes=F, was13=len(K)), ensure_ascii=False) + '\n'); put += len(new); gone += len(drop); n += 1
        out.flush(); print('LOOKED AT', n, 'put in', put, 'dropped', gone, flush=True)
