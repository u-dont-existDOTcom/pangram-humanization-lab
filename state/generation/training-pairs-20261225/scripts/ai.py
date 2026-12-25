# calls to the OpenAI API with a hard spending limit. The key is read from the file named in OPENAI_KEY_FILE at run time and never printed.
import json, os, re, threading, time, urllib.error, urllib.request
PRICE={'gpt-6-luna':(.10,.50),'gpt-6.1-terra':(1.0,5.0),'gpt-6.2-sol':(2.0,10.0)}   # dollars per million tokens, in and out
LIMIT=float(os.environ.get('LIMIT_USD','8')); L=threading.Lock(); SPENT='spent.json'
def key():
    m=re.search(r'sk-[A-Za-z0-9_-]{20,}',open(os.environ['OPENAI_KEY_FILE']).read()); assert m,'no key found in the file'; return m.group(0)
def spent(): return json.load(open(SPENT))['usd'] if os.path.exists(SPENT) else 0.0
def add(model,i,o):
    with L:
        s=json.load(open(SPENT)) if os.path.exists(SPENT) else dict(usd=0.0,calls=0); s['usd']+=i/1e6*PRICE[model][0]+o/1e6*PRICE[model][1]; s['calls']+=1
        json.dump(s,open(SPENT+'.tmp','w')); os.replace(SPENT+'.tmp',SPENT)
def req(path,body=None,timeout=240):
    q=urllib.request.Request('https://api.openai.com/v1/'+path,None if body is None else json.dumps(body).encode(),{'Authorization':'Bearer '+key(),'Content-Type':'application/json'})
    try: return json.load(urllib.request.urlopen(q,timeout=timeout))
    except urllib.error.HTTPError as e:
        t=re.sub(r'sk-[A-Za-z0-9_*-]+','sk-…',e.read(1500).decode('utf-8','ignore')); raise RuntimeError('%d %s'%(e.code,t[:600]))
def ask(model,prompt,effort='none',mx=2500,js=False,temp=None):
    if spent()>=LIMIT: raise SystemExit('spending limit reached')
    b=dict(model=model,messages=[dict(role='user',content=prompt)],max_completion_tokens=mx,reasoning_effort=effort)
    if js: b['response_format']={'type':'json_object'}
    if temp is not None: b['temperature']=temp
    for k in range(5):
        try: a=req('chat/completions',b); break
        except RuntimeError as e:
            if str(e)[:3] in ('429','500','502','503') and 'insufficient_quota' not in str(e) and k<4: time.sleep(8*2**k); continue
            raise
        except Exception:
            if k==4: raise
            time.sleep(8*2**k)
    u=a['usage']; add(model,u['prompt_tokens'],u['completion_tokens']); c=a['choices'][0]; return (c['message']['content'] or '').strip(),c['finish_reason'],u
