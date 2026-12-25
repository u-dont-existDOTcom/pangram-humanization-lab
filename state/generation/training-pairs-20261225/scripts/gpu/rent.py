# Rents one GPU on Vast.ai, trains both variants, writes the test texts, brings everything back and gives the machine back, whatever happens.
#   VAST_KEY_FILE=... python3 rent.py JOBDIR RESULTDIR            JOBDIR holds train.jsonl, texts.json, train.py, write.py, job.sh
#   VAST_KEY_FILE=... python3 rent.py --attach ID RESULTDIR       takes over a run that is already going
#   python3 rent.py --offers                                       only shows what is for rent (needs no key)
# Limits: MAX_USD for the whole rental (default 4), MAX_HOURS (default 5). The key is read at run time and never printed. The machine also gives itself back after MAX_HOURS if this laptop is gone.
import json, os, signal, subprocess as sp, sys, time, urllib.request, urllib.error
API=os.environ.get('VAST_API','https://console.vast.ai/api/v0/'); MAXU=float(os.environ.get('MAX_USD','4')); MAXH=float(os.environ.get('MAX_HOURS','5'))
IMAGE='pytorch/pytorch:2.9.1-cuda12.8-cudnn9-runtime'; BAD={int(x) for x in os.environ.get('SKIP_MACHINES','').split(',') if x}
signal.signal(signal.SIGTERM,lambda *a:sys.exit('stopped from outside'))   # so that the machine is given back then too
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
    q={"verified":{"eq":True},"external":{"eq":False},"rentable":{"eq":True},"rented":{"eq":False},"num_gpus":{"eq":1},"gpu_ram":{"gte":23500},"gpu_name":{"in":["RTX 3090","RTX 3090 Ti","RTX 4090","RTX 5090","RTX A5000","RTX 6000Ada","RTX A6000"]},"reliability2":{"gte":.99},"inet_down":{"gte":float(os.environ.get("MIN_DOWN","700"))},"inet_up":{"gte":100},"cuda_max_good":{"gte":12.8},"direct_port_count":{"gte":1},"dph_total":{"lte":.7},"order":[["dph_total","asc"]],"type":"on-demand","limit":60,"allocated_storage":60}
    O=[o for o in api('POST','bundles/',q,auth='VAST_KEY_FILE' in os.environ)['offers'] if (o.get('inet_down_cost') or 0)<.02 and not str(o.get('geolocation')).endswith('CN') and o.get('machine_id') not in BAD and (o.get('duration') or 0)>3*86400]
    return sorted(O,key=lambda o:o['dph_total']/max(1,o.get('dlperf') or 1))   # cheapest for the speed it has
class Way:
    """how to reach the machine: its address can change while it runs, so it is asked for again whenever a call fails; Vast's relay is the second way"""
    def __init__(s,iid,res): s.id,s.res,s.S,s.host=iid,res,None,None
    def find(s):
        i=api('GET','instances/%d/?owner=me'%s.id)['instances']; p=(i.get('ports') or {}).get('22/tcp')
        if i.get('actual_status')!='running': return False
        for host,port in ([(i['public_ipaddr'].strip(),p[0]['HostPort'])] if p else [])+[(i['ssh_host'],i['ssh_port'])]:
            S=['ssh','-i',s.res+'/key','-p',str(port),'-o','StrictHostKeyChecking=no','-o','UserKnownHostsFile=/dev/null','-o','ConnectTimeout=12','-o','ServerAliveInterval=30','-o','BatchMode=yes','-o','LogLevel=ERROR','root@'+host]
            try:
                if sp.run(S+['true'],capture_output=True,timeout=40).returncode==0:
                    if s.host and host!=s.host: log('reached another way')
                    s.S,s.host=S,host; return True
            except sp.TimeoutExpired: pass
        return False
    def ssh(s,cmd,timeout=120):
        for k in range(3):
            if s.S or s.find():
                try:
                    r=sp.run(s.S+[cmd],capture_output=True,timeout=timeout)
                    if r.returncode!=255: return r
                except sp.TimeoutExpired: pass
            s.S=None; time.sleep(5)
        raise RuntimeError('no way to the machine right now')
    def copy(s,a,b,timeout=3000):
        for k in range(3):
            if s.S or s.find():
                try:
                    if sp.run(['rsync','-az','--partial','-e',' '.join(s.S[:-1]),a.replace('@@','root@'+s.host),b.replace('@@','root@'+s.host)],capture_output=True,timeout=timeout).returncode in (0,23): return True
                except sp.TimeoutExpired: pass
            s.S=None; time.sleep(5)
        return False
def watch(w,res,t0,rate):
    last=''; shown=0
    while True:
        time.sleep(60); end=False
        try:   # nothing that goes wrong while looking may end the run
            raw=w.ssh('tail -c 600 /root/job/job.log').stdout.decode('utf-8','replace'); t=(raw.replace('\r','\n').strip().split('\n') or [''])[-1][:200]
            if t!=last and time.time()-shown>290 or 'JOB ' in raw: log(t); last=t; shown=time.time()
            w.copy('@@:/root/job/out/texts/',res+'/texts/',300); w.copy('@@:/root/job/job.log',res+'/',120); end='JOB DONE' in raw or 'JOB FAILED' in raw
        except Exception as e: log('could not look this time',repr(e)[:150])
        if end: break
        if (time.time()-t0)/3600*rate>MAXU or time.time()-t0>MAXH*3600-900: log('limit reached'); break
    ok=any(w.copy('@@:/root/job/out/',res+'/out/') and w.copy('@@:/root/job/job.log',res+'/') for _ in range(4)); log('brought back' if ok else 'NOT ALL BROUGHT BACK')
    return ok
def give_back(iid,t0,rate):
    for _ in range(6):
        try: api('DELETE','instances/%d/'%iid,{}); log('machine given back; about $%.2f'%((time.time()-t0)/3600*rate)); break
        except Exception as e: log('giving back failed, trying again',str(e)[:150]); time.sleep(20)
    try:
        L=[x['id'] for x in api('GET','../v1/instances/?limit=25').get('instances') or [] if x.get('label')=='pairs-run']; log('STILL RENTED, look at once:' if L else 'nothing of this run is still rented',L or '')
    except Exception as e: log('could not list what is still rented',str(e)[:150])
if __name__=='__main__':
    if sys.argv[1]=='--offers':
        for o in offers()[:8]: print(o['id'],o['gpu_name'],'$%.3f/h'%o['dph_total'],o.get('geolocation'),round(o['reliability2'],3),'speed',round(o.get('dlperf') or 0))
        raise SystemExit
    if sys.argv[1]=='--attach':
        iid,res=int(sys.argv[2]),sys.argv[3]; i=api('GET','instances/%d/?owner=me'%iid)['instances']; t0=i['start_date']; rate=i['dph_total']; w=Way(iid,res); log('attached to',iid,'running for %d minutes'%((time.time()-t0)/60),'$%.3f/h'%rate)
        try: watch(w,res,t0,rate)
        finally: give_back(iid,t0,rate)
        raise SystemExit
    job,res=sys.argv[1:3]; os.makedirs(res,exist_ok=True); u=api('GET','users/current'); credit=u.get('credit') or u.get('balance') or 0; log('credit $%.2f'%credit)
    if credit<1.5: raise SystemExit('not enough credit')
    if not os.path.exists(res+'/key'): sp.run(['ssh-keygen','-q','-t','ed25519','-N','','-C','pairs-run','-f',res+'/key'],check=True)
    pub=open(res+'/key.pub').read().strip(); iid=None; t0=time.time(); rate=0
    boot='touch ~/.no_auto_tmux; (sleep %d; curl -s -X DELETE https://console.vast.ai/api/v0/instances/$CONTAINER_ID/ -H "Authorization: Bearer $CONTAINER_API_KEY" -H "Content-Type: application/json" -d "{}") >/dev/null 2>&1 &'%int(MAXH*3600)
    try:
        for o in offers()[:4]:
            try: r=api('PUT','asks/%d/'%o['id'],dict(client_id='me',image=IMAGE,env={},disk=60,label='pairs-run',onstart=boot,runtype='ssh_direc ssh_proxy'))
            except RuntimeError as e: log('offer gone',str(e)[:120]); continue
            iid=r['new_contract']; t0=time.time(); rate=o['dph_total']; log('rented',o['gpu_name'],'$%.3f/h'%rate,o.get('geolocation'),iid); api('POST','instances/%d/ssh/'%iid,dict(ssh_key=pub)); w=Way(iid,res); ok=False
            for _ in range(int(os.environ.get('WAIT_TRIES','32'))):
                time.sleep(15); ok=w.find()
                if ok: break
            if ok: break
            log('no answer from this one, giving it back'); api('DELETE','instances/%d/'%iid,{}); iid=None
        if not iid: raise SystemExit('no machine')
        log('connected'); w.ssh('command -v rsync >/dev/null || (apt-get update -qq && apt-get install -y -qq rsync); mkdir -p /root/job',600)
        if not w.copy(job.rstrip('/')+'/','@@:/root/job/'): raise SystemExit('upload failed')
        w.ssh('cd /root/job && (pgrep -f job.sh >/dev/null || setsid nohup bash job.sh > job.log 2>&1 < /dev/null &)'); log('job started'); watch(w,res,t0,rate)
    finally:
        if iid: give_back(iid,t0,rate)
