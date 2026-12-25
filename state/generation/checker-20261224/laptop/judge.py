import json,re
from eng import post
JUD='http://127.0.0.1:8178'
NUM={w:str(i) for i,w in enumerate('zero one two three four five six seven eight nine ten eleven twelve'.split())}
def nums(t):
    t=re.sub(r'(?<=\d),(?=\d{3}(?!\d))','',t.lower())
    return set(x.rstrip('.') for x in re.findall(r'\d+(?:\.\d+)?',t))
def words(t): return re.sub(r'[’`]',"'",t.lower())
def names(t):
    # capitalised words that are not at the start of a sentence, and all-caps/number-letter codes
    t=re.sub(r'[’`]',"'",t); out=set()
    for m in re.finditer(r"(?<![.?!:]\s)(?<![.?!:][\"”)]\s)(?<!^)(?<=\s)[\"“(‘']?([A-Z][A-Za-z0-9\-]+)",t): out.add(m.group(1))
    out|=set(re.findall(r'\b[A-Z]{2,}[0-9]*\b|\b[A-Z][a-z]*[0-9]+\b',t))
    return {x for x in out if x not in ('I',"I'm","I've","I'd","I'll",'If','The','It','You','And','But')}
def code_check(src,cand,ctx=''):
    """plain checks: numbers and names. returns list of problems"""
    p=[]
    a,b,c=nums(src),nums(cand),nums(ctx); lw=words(cand); ls=words(src)
    for x in a-b:
        w=[k for k,v in NUM.items() if v==x]
        if not (w and re.search(r'\b%s\b'%w[0],lw)): p.append('number lost: '+x)
    for x in b-a:
        w=[k for k,v in NUM.items() if v==x]
        if x in c or (w and re.search(r'\b%s\b'%w[0],ls)): continue
        p.append('number added: '+x)
    for x in names(src):
        if words(x) not in lw: p.append('name lost: '+x)
    for x in names(cand):
        if words(x) not in ls and words(x) not in words(ctx): p.append('name added: '+x)
    return p
SYS="You check rewrites for a careful editor. You are given one sentence from a text and a rewrite of it. You find every place where a reader would come away believing something different."
ASK="""%sSENTENCE:
%s

REWRITE:
%s

Compare them piece by piece. These do NOT count as differences: other words for the same thing, another word order, splitting or joining sentences, contractions, a more formal or more casual tone, naming what a pronoun already stood for.
These DO count:
- lost: a fact, reason, example, condition or limit in the sentence that the rewrite leaves out
- added: a fact, reason, example or opinion in the rewrite that the sentence does not contain
- altered: who does what to whom turned round; a different amount, time or order; "may" made into "will", "some" into "all", or the other way; what a word points at changed; advice to the reader turned into a statement about others; a question turned into a statement; a precise term swapped for one that means something else
Quote the words. Leave a list empty when there is nothing for it. The verdict is SAME only if all three lists are empty."""
SCH={"type":"object","properties":{"lost":{"type":"array","items":{"type":"string"},"maxItems":4},"added":{"type":"array","items":{"type":"string"},"maxItems":4},"altered":{"type":"array","items":{"type":"string"},"maxItems":4},"verdict":{"type":"string","enum":["SAME","CHANGED"]}},"required":["lost","added","altered","verdict"],"additionalProperties":False}
def judge(src,cand,before='',ask=None):
    ctx=('THE TEXT JUST BEFORE IT (for what "it", "they" and "that" stand for):\n%s\n\n'%before) if before else ''
    b=dict(messages=[dict(role='system',content=SYS),dict(role='user',content=(ask or ASK)%(ctx,src,cand))],temperature=0,max_tokens=400,seed=1,cache_prompt=True,
           response_format=dict(type='json_schema',json_schema=dict(name='v',schema=SCH,strict=True)),chat_template_kwargs=dict(enable_thinking=False))
    y=post(JUD+'/v1/chat/completions',b); t=y['choices'][0]['message']['content']
    try: d=json.loads(t)
    except Exception: d=dict(lost=[],added=[],altered=['unreadable: '+t[:80]],verdict='CHANGED')
    d['secs']=round((y.get('timings',{}).get('prompt_ms',0)+y.get('timings',{}).get('predicted_ms',0))/1000,1)
    return d
def term_check(src,cand,terms):
    a,b=words(src),words(cand)
    return ['term lost: '+t for t in terms if words(t) in a and words(t) not in b]
