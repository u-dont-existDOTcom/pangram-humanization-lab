# Rents one GPU on Vast.ai, trains both variants, writes the test texts, brings everything back and gives the machine back, whatever happens.
#   VAST_KEY_FILE=... python3 rent.py JOBDIR RESULTDIR            JOBDIR holds train.jsonl, texts.json, train.py, write.py, job.sh
#   python3 rent.py --offers                                       only shows what is for rent (needs no key)
# Limits: MAX_USD for the whole rental (default 4), MAX_HOURS (default 5). The key is read at run time and never printed. The machine also gives itself back after MAX_HOURS if this laptop is gone.
import json, os, subprocess as sp, sys, time, urllib.request, urllib.error
API=os.environ.get('VAST_API','https://console.vast.ai/api/v0/'); MAXU=float(os.environ.get('MAX_USD','4')); MAXH=float(os.environ.get('MAX_HOURS','5'))
IMAGE='pytorch/pytorch:2.9.1-cuda12.8-cudnn9-runtime'
def log(*a): print(time.strftime('%H:%M:%S',time.gmtime()),*a,flush=True)
def api(meth,path,body=None,auth=True,tries=4):
    H={'Content-Type':'application/json'}
    if auth: H['Authorization']='Bearer '+open(os.environ['VAST_KEY_FILE']).read().split()[-1].strip()
    for i in range(tries):
        try: return json.load(urllib.request.urlopen(urllib.request.Request((API+path).replace('/v0/../v1/','/v1/'),None if body is None else json.dumps(body).encode(),H,method=meth),timeout=60))
        except urllib.error.HTTPError as e:
            if e.code in (429,502,503,504) and i<tries-1: time.sleep(10*(i+1)); continue
            raise RuntimeError('%s %s: %d %s'%(meth,path.split('?')[0],e.code,e.read(300).decode('utf-8','ignore')))
        except OSError:
            if i==tries-1: raise
            time.sleep(10*(i+1))
def offers():
    q={"verified":{"eq":True},"external":{"eq":False},"rentable":{"eq":True},"rented":{"eq":False},"num_gpus":{"eq":1},"gpu_ram":{"gte":23500},"gpu_name":{"in":["RTX 3090","RTX 3090 Ti","RTX 4090","RTX 5090","RTX A5000","RTX 6000Ada","RTX A6000"]},"reliability2":{"gte":.99},"inet_down":{"gte":700},"inet_up":{"gte":100},"cuda_max_good":{"gte":12.8},"direct_port_count":{"gte":1},"dph_total":{"lte":.7},"order":[["dph_total","asc"]],"type":"on-demand","limit":60,"allocated_storage":60}
    O=[o for o in api('POST','bundles/',q,auth='VAST_KEY_FILE' in os.environ)['offers'] if (o.get('inet_down_cost') or 0)<.02 and not str(o.get('geolocation')).endswith('CN')]
    return sorted(O,key=lambda o:o['dph_total']/max(1,o.get('dlperf') or 1))   # cheapest for the speed it has
if __name__=='__main__':
    if sys.argv[1]=='--offers':
        for o in offers()[:8]: print(o['id'],o['gpu_name'],'$%.3f/h'%o['dph_total'],o.get('geolocation'),round(o['reliability2'],3),'speed',round(o.get('dlperf') or 0))
        raise SystemExit
    job,res=sys.argv[1:3]; os.makedirs(res,exist_ok=True); u=api('GET','users/current'); credit=u.get('credit') or u.get('balance') or 0; log('credit $%.2f'%credit)
    if credit<1.5: raise SystemExit('not enough credit')
    k=os.path.join(res,'key'); 
    if not os.path.exists(k): sp.run(['ssh-keygen','-q','-t','ed25519','-N','','-C','pairs-run','-f',k],check=True)
    pub=open(k+'.pub').read().strip(); iid=None; t0=time.time(); rate=0
    boot='touch ~/.no_auto_tmux; (sleep %d; curl -s -X DELETE https://console.vast.ai/api/v0/instances/$CONTAINER_ID/ -H "Authorization: Bearer $CONTAINER_API_KEY" -H "Content-Type: application/json" -d "{}") >/dev/null 2>&1 &'%int(MAXH*3600)
    try:
        for o in offers()[:4]:
            try: r=api('PUT','asks/%d/'%o['id'],dict(client_id='me',image=IMAGE,env={},disk=60,label='pairs-run',onstart=boot,runtype='ssh_direc ssh_proxy'))
            except RuntimeError as e: log('offer gone',str(e)[:120]); continue
            iid=r['new_contract']; rate=o['dph_total']; open(os.path.join(res,'instance.txt'),'w').write(str(iid)); log('rented',o['gpu_name'],'$%.3f/h'%rate,o.get('geolocation'),iid); api('POST','instances/%d/ssh/'%iid,dict(ssh_key=pub)); ok=False
            for _ in range(60):
                time.sleep(15); i=api('GET','instances/%d/?owner=me'%iid)['instances']; p=(i.get('ports') or {}).get('22/tcp')
                if i.get('actual_status')=='running':
                    for host,port in ([(i['public_ipaddr'].strip(),p[0]['HostPort'])] if p else [])+[(i['ssh_host'],str(i['ssh_port']))]:
                        S=['ssh','-i',k,'-p',str(port),'-o','StrictHostKeyChecking=accept-new','-o','UserKnownHostsFile='+os.path.join(res,'known'),'-o','ConnectTimeout=12','-o','ServerAliveInterval=30','-o','BatchMode=yes','root@'+host]
                        if sp.run(S+['true'],capture_output=True).returncode==0: ok=True; break
                if ok: break
            if ok: break
            log('no answer from this one, giving it back'); api('DELETE','instances/%d/'%iid,{}); iid=None
        if not iid: raise SystemExit('no machine')
        log('connected'); rs=lambda a,b:sp.run(['rsync','-az','--partial','-e',' '.join(S[:-1]),a,b],check=False).returncode
        sp.run(S+['command -v rsync >/dev/null || (apt-get update -qq && apt-get install -y -qq rsync); mkdir -p /root/job'],check=True)
        if rs(job.rstrip('/')+'/','root@%s:/root/job/'%host): raise SystemExit('upload failed')
        sp.run(S+['cd /root/job && (setsid nohup bash job.sh > job.log 2>&1 < /dev/null &)'],check=True); log('job started'); last=''
        while True:
            time.sleep(60); r=sp.run(S+['tail -c 600 /root/job/job.log'],capture_output=True,text=True); t=(r.stdout.replace('\r','\n').strip().split('\n') or [''])[-1][:200]
            if t!=last: log(t); last=t
            rs('root@%s:/root/job/out/texts/'%host,res+'/texts/'); used=(time.time()-t0)/3600*rate
            if 'JOB DONE' in r.stdout or 'JOB FAILED' in r.stdout: break
            if used>MAXU or time.time()-t0>MAXH*3600-600: log('limit reached'); break
        for _ in range(5):
            if rs('root@%s:/root/job/out/'%host,res+'/out/')==0 and rs('root@%s:/root/job/job.log'%host,res+'/')==0: break
            time.sleep(20)
        log('brought back'); print(sp.run('ls -laR %s/out | tail -40'%res,shell=True,capture_output=True,text=True).stdout)
    finally:
        if iid:
            for _ in range(6):
                try: api('DELETE','instances/%d/'%iid,{}); log('machine given back; about $%.2f'%((time.time()-t0)/3600*rate)); break
                except Exception as e: log('giving back failed, trying again',str(e)[:150]); time.sleep(20)
            try:
                L=[x['id'] for x in api('GET','../v1/instances/?limit=25').get('instances') or [] if x.get('label')=='pairs-run']; log('STILL RENTED, look at once:' if L else 'nothing of this run is still rented',L or '')
            except Exception as e: log('could not list what is still rented',str(e)[:150])
