# third round: outdoors, visiting and living abroad, plus two more open blogs. English only.
import sys, re, collect
from collect import *
SW=set("the of and to a in is it that for on with as are this be was have not you i we but they at or from".split())
_ok=collect.ok
def eng(t,li,q):
    w=re.findall(r"[a-z']+",t.lower()); return _ok(t,li,q) and len(w)>200 and sum(x in SW for x in w)/len(w)>.25
collect.ok=eng
J3=dict(
 doc=lambda:wp('nz-doc','https://blog.doc.govt.nz','CC BY 4.0, Department of Conservation, New Zealand','travel',2,700),
 fcdo=lambda:wp('uk-fcdo','https://blogs.fcdo.gov.uk',OGL,'travel',2,500,'&after=2009-01-01T00:00:00',step=3),
 okfn=lambda:wp('okfn','https://blog.okfn.org','CC BY 4.0, Open Knowledge Foundation','opinion',2,200,step=3),
 osi=lambda:wp('osi','https://opensource.org','CC BY 4.0, Open Source Initiative','opinion',2,150),
 ons=lambda:wp('uk-ons','https://blog.ons.gov.uk',OGL,'explainer',2,200),
 hmlr=lambda:wp('uk-hmlandregistry','https://hmlandregistry.blog.gov.uk',OGL,'advice',2,150),
 vets=lambda:wp('uk-vets','https://vets.blog.gov.uk',OGL,'advice',2,100),
 ipo=lambda:wp('uk-ipo','https://ipo.blog.gov.uk',OGL,'explainer',2,200))
if __name__=='__main__':
    def run(k):
        try: J3[k]()
        except Exception as e: log(k,'STOPPED',repr(e)[:200])
    with cf.ThreadPoolExecutor(8) as ex: list(ex.map(run,sys.argv[1:]))
    log('DONE3')
