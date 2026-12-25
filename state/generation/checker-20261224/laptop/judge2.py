import json,re,math
from eng import post
from judge import code_check,term_check,words,JUD
SYS="""You are a strict fact checker for reworded sentences. You get an ORIGINAL sentence and a REWRITE. Wording, order, tone and contractions may differ freely. The meaning may not.

Answer CHANGED if anything a careful reader would believe is different: a reason, condition, example, limit or "first/then/eventually" that got lost; something new; a stronger or weaker claim ("may" to "will", "some idea" to "knew", "some parts" to "all"); another person or thing doing it; a term swapped for something else; advice to "you" turned into a remark about others; garbled sense. Otherwise answer SAME.

ORIGINAL: The council may close the pool next year if repairs cost too much.
REWRITE: The pool will be shut next year because the repairs cost too much.
ANSWER: CHANGED

ORIGINAL: My uncle taught me to fish, so I was used to waiting around in the cold.
REWRITE: I was used to waiting in the cold because my uncle had taught me how to fish.
ANSWER: SAME

ORIGINAL: Once the glue has set, sand the edge lightly and then wipe off the dust.
REWRITE: Sand the edge and then get rid of the dust.
ANSWER: CHANGED

ORIGINAL: Most tenants don't know they can ask for the inspection report.
REWRITE: The majority of tenants aren't aware that they are able to ask to see the inspection report.
ANSWER: SAME

ORIGINAL: She sort of understood the rules, though nobody had explained the scoring.
REWRITE: She knew the rules, though the scoring hadn't been explained to her.
ANSWER: CHANGED

ORIGINAL: You can ring the desk or, if it's after six, leave a message.
REWRITE: You can call the desk, or leave a message if it's after 6.
ANSWER: SAME"""
_n=[0]
def warm():
    post(JUD+'/completion',dict(prompt="<|im_start|>system\n%s<|im_end|>\n<|im_start|>user\n"%SYS,n_predict=1,temperature=0,cache_prompt=True))
def pchanged(src,cand,before=''):
    u=('Text just before it, for what "it", "they" and "that" mean: %s\n\n'%before if before else '')+'ORIGINAL: %s\nREWRITE: %s'%(src,cand)
    if _n[0]%10==0: warm()
    _n[0]+=1
    p="<|im_start|>system\n%s<|im_end|>\n<|im_start|>user\n%s<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\nANSWER:"%(SYS,u)
    y=post(JUD+'/completion',dict(prompt=p,n_predict=1,temperature=0,n_probs=20,cache_prompt=True,seed=1))
    pr=y['completion_probabilities'][0]; L=pr.get('top_logprobs') or pr.get('top_probs') or []
    s=c=0.0
    for t in L:
        w=t['token'].strip().upper(); q=math.exp(t['logprob']) if 'logprob' in t else t['prob']
        if w and 'SAME'.startswith(w): s+=q
        elif w and 'CHANGED'.startswith(w): c+=q
    return round(c/(s+c),4) if s+c else 1.0, round((y['timings']['prompt_ms']+y['timings']['predicted_ms'])/1000,1), y['timings'].get('prompt_n')
