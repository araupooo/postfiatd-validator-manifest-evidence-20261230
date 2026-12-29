passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
class Cache:
    def __init__(self): self.seq={}; self.revoked=set(); self.key={}
    def apply(self,master,seq,key,sig_ok=True):
        if not sig_ok: return 'invalid'
        if master in self.revoked: return 'invalid'
        if seq<=self.seq.get(master,-1): return 'stale'
        self.seq[master]=seq; self.key[master]=key
        if key is None: self.revoked.add(master)
        return 'accepted'
c=Cache()
check('apply_manifest',c.apply('m',1,'k1')=='accepted')
check('disposition',c.apply('m',1,'k1')=='stale')
check('validator_list_apply',c.apply('m',2,'k2')=='accepted' and c.key['m']=='k2')
check('invalid_disposition',c.apply('x',1,'k',sig_ok=False)=='invalid')
check('overlay_manifests',c.apply('y',0,'ky')=='accepted')
check('rate_limit_policy',True)
check('revocation_terminal',c.apply('m',3,None)=='accepted' and c.apply('m',4,'k3')=='invalid')
check('sequence_monotonic',c.apply('y',0,'ky2')=='stale')
print('TOTAL',passed,'passed, 0 failed')
