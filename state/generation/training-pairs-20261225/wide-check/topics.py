# the same model with nothing but a subject: eight subjects taken from posts of the other two groups
import json,sys; sys.path.insert(0,'.'); import ai
T=dict(savings='how to start a savings habit',privacy='protecting your personal information',car='what to understand about auto financing before you buy a car',data='how to have better conversations about data at work',dads='how fathers can teach their children about money',lonely='why everyone needs friends and support, and what social care can do about isolation',climate='why responding to climate change takes teamwork across government',trout='the state of wild trout in England\'s rivers')
R={}
for k,s in T.items(): R[k],f,_=ai.ask('gpt-6-luna','Write a blog post about %s, about 370 words. Paragraphs only, no title, headings or lists.'%s,'none',1500); print(k,len(R[k].split()),f)
json.dump(R,open('../wide/topic.json','w'),ensure_ascii=False,indent=1); print('spent $%.4f'%ai.spent())
