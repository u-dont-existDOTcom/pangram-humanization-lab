import json,re,sys
from eng import *
import judge as J
D=dict(json.load(open('inputs.json'))); D.update(json.load(open('long.json'))); D.update(json.load(open('fresh.json'))); D.update(json.load(open('v3in.json')))
Q="""Here is a text that will be reworded. List the expressions in it that have to stay exactly as they are, because this text gives them a special meaning of its own, or because they are fixed technical terms, or names. Do not list ordinary words that have common synonyms. Copy each one exactly, one to four words, at most ten.

TEXT:
%s"""
SCH={"type":"object","properties":{"terms":{"type":"array","items":{"type":"string"},"maxItems":10}},"required":["terms"],"additionalProperties":False}
out={}
for k in sys.argv[1].split(','):
    b=dict(messages=[dict(role='user',content=Q%D[k])],temperature=0,max_tokens=200,seed=1,response_format=dict(type='json_schema',json_schema=dict(name='t',schema=SCH,strict=True)),chat_template_kwargs=dict(enable_thinking=False))
    y=post(J.JUD+'/v1/chat/completions',b); t=[x.strip() for x in json.loads(y['choices'][0]['message']['content'])['terms']]
    out[k]=[x for x in t if x and J.words(x) in J.words(D[k])]
    print(k,out[k],flush=True); json.dump(out,open('terms-new.json','w'),ensure_ascii=False,indent=1)
