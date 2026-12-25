"""Checks texts on Pangram 4.2 with the lab's own client (one POST a text, never repeated, cached by the text).
The key file comes from PANGRAM_KEY_FILE each run and is never printed or saved.
  PANGRAM_KEY_FILE=... python3 check42.py TEXTS.json CACHEDIR OUT.json MAXUNITS [name ...]"""
import json,math,os,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from pangram_lab.pangram4 import PangramClient,PangramError
from pangram_lab.cache import PangramCache,text_sha256
class C(PangramClient):
    def submit_once(self,text):
        o=self._request_once("POST",f"{self.base_url}/task",{"text":text,"public_dashboard_link":True,"model":self.model})
        if not o.get("task_id"): raise PangramError("no task_id: %s"%o)
        links[str(o["task_id"])]=o.get("dashboard_link"); return str(o["task_id"])
links={}
D=json.load(open(sys.argv[1])); D={k:(v if isinstance(v,str) else v.get('text') or v.get('out')) for k,v in D.items()}
cache=PangramCache(pathlib.Path(sys.argv[2])); out=pathlib.Path(sys.argv[3]); cap=int(sys.argv[4]); names=sys.argv[5:] or list(D)
R=json.loads(out.read_text()) if out.exists() else {}
u={k:math.ceil(len(D[k].split())/100) for k in names}; print('units',sum(u.values()),'of at most',cap)
if sum(u.values())>cap: sys.exit('over the cap; nothing sent')
c=C(api_key=pathlib.Path(os.environ['PANGRAM_KEY_FILE']).read_text().strip(),model='pangram-4.2',expected_version='4.2')
for k in names:
    r=c.detect_cached(D[k],cache,k); rec=cache.lookup('pangram-4.2','4.2',D[k],k) or {}
    R[k]=dict(sha256=text_sha256(D[k]),words=len(D[k].split()),version=r.get('version'),headline=r.get('headline'),fraction_ai=r.get('fraction_ai'),fraction_assisted=r.get('fraction_ai_assisted'),fraction_human=r.get('fraction_human'),
      task=rec.get('task_id'),link=r.get('dashboard_link') or links.get(rec.get('task_id')),windows=[[w.get('label'),w.get('confidence'),w.get('word_count'),w.get('start_index'),w.get('end_index')] for w in r.get('windows') or []])
    out.write_text(json.dumps(R,ensure_ascii=False,indent=1)); print('RESULT',k,json.dumps(R[k],ensure_ascii=False),flush=True)
