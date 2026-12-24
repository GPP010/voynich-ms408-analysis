"""Particion fijada ANTES de ajustar nada: por bifolio (las dos hojas del mismo pliego van juntas), 60/40, semilla 408."""
from voy import *; from collections import defaultdict,Counter; import random,json
def grupos(t,meta,sec,lang):
    d=defaultdict(list)
    for x in t:
        if x.unit=='P' and x.sec==sec and x.lang==lang and '?' not in x.w:
            v=meta[x.page]; d[v['Q']+v.get('B','?')].append((x.page,compact(x.w)))
    return dict(d)
def partir(g,seed,frac=.4):
    r=random.Random(seed); ks=sorted(g); r.shuffle(ks); tot=sum(map(len,g.values())); te=[];n=0
    for k in ks:
        if n<frac*tot and n+len(g[k])<(frac+.12)*tot: te.append(k); n+=len(g[k])
    return [k for k in ks if k not in te],te
if __name__=='__main__':
    t,meta=load(); out={}
    for L in 'AB':
        g=grupos(t,meta,'H',L); tr,te=partir(g,408); pg=lambda ks:sorted({p for k in ks for p,_ in g[k]},key=lambda p:(int(re.findall(r'\d+',p)[0]),p))
        out[L]={'train':pg(tr),'test':pg(te)}; print(L,len(g),'bifolios; entreno',len(tr),sum(len(g[k]) for k in tr),'pal.; prueba',len(te),sum(len(g[k]) for k in te),'pal.'); print('  prueba:',*pg(te)); print('  manos prueba',Counter(meta[p]['H'] for p in pg(te)),'entreno',Counter(meta[p]['H'] for p in pg(tr)))
    json.dump(out,open('holdout.json','w'),indent=1)
