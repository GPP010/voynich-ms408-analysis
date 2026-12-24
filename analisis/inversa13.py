"""Seccion 13, prueba inversa: ¿agrupar palabras del Voynich lo acerca a una lengua? Salida: r37.txt"""
from modelos13 import *
from multiprocessing import Pool
def grupos(L,k):
    o=[]
    for l in L:
        w=l['ws'];o.append({**l,'ws':[''.join(w[i:i+k]) for i in range(0,len(w)-k+1,k)] if len(w)>=k else [],'du':[False]*(len(w)//k)})
    return limpia(o)
def bar(L,r): return [{**l,'ws':r.sample(l['ws'],len(l['ws']))} for l in L]
def bar_pag(L,r):
    g=defaultdict(list);[g[l['page']].extend(l['ws']) for l in L];[r.shuffle(v) for v in g.values()];o=[]
    for l in L:n=len(l['ws']);o.append({**l,'ws':[g[l['page']].pop() for _ in range(n)]})
    return o
def med(L,N=3000):
    f=defaultdict(list);[f[l['fold']].extend(w for w in l['ws'] if ok(w)) for l in L];r=random.Random(1);cb=[];ti=[]
    for _ in range(20):
        ks=sorted(f);r.shuffle(ks);a=[];b=[]
        for k in ks:(a if len(a)<=len(b) else b).extend(f[k])
        n=min(N,len(a),len(b));a=r.sample(a,n);b=r.sample(b,n);s=set(a);cb.append(np.mean([w in s for w in b]));ti.append(len(set(a))/n)
    ws=[w for l in L for w in l['ws'] if ok(w)];le=[len(w) for w in ws];s=H(Counter(''.join(ws)));B=Counter(p for w in ws for p in zip(w,w[1:]));P=Counter(w[:-1] and c for w in ws for c in w[:-1])
    return dict(n=len(ws),h2=h2(L),lon=np.mean(le),sd=np.std(le),tip=np.mean(ti),cob=100*np.mean(cb),nN=n)
def seq(L,k): 
    c=Counter(tuple(l['ws'][i:i+k]) for l in L for i in range(len(l['ws'])-k+1) if all(map(ok,l['ws'][i:i+k])));return sum(v for v in c.values() if v>1)/sum(c.values())
def orden(L,r,nb=20):
    L=[{**l,'ws':l['ws'][1:-1]} for l in L if len(l['ws'])>4]   # solo interior del renglon: los extremos tienen palabras propias
    z=[bar(L,r) for _ in range(nb)];o={}
    for k in(2,3):a=seq(L,k);b=[seq(q,k) for q in z];o[k]=(100*a,100*np.mean(b),(a-np.mean(b))/max(np.std(b),1e-9))
    mw=lambda M:mi([(a,b) for l in M for a,b in zip(l['ws'],l['ws'][1:]) if ok(a) and ok(b)]);a=mw(L);b=[mw(q) for q in z];o['mi']=(a-np.mean(b),(a-np.mean(b))/np.std(b));return o
def textos_(q):
    n,v=q;m=[dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],n=len(l['ws'])) for l in voynich(v,'todo')];N=sum(l['n'] for l in m);r=random.Random(3)
    if n=='Voynich':return voynich(v,'todo')
    if n=='Voynich dud. unidos':return voynich(v,'todo','union')
    if n=='Voynich barajado (pag.)':return bar_pag(voynich(v,'todo'),r)
    if n=='Naibbe/Plinio':t=''.join(plinio());z=naibbe_orig(t,r)
    if n=='Naibbe/cocina':z=naibbe_orig(''.join(obra('cocina')),r)
    if n=='Timm':LA,LB=timm();return LA+LB
    if n=='Plinio+Celso':z=plinio()+obra('celso5')
    if n=='cocina':z=obra('cocina')
    k=0;o=[]
    for l in m:
        if k+l['n']>len(z):break
        o.append(dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],ws=z[k:k+l['n']],du=[False]*l['n']));k+=l['n']
    return o
def uno(q):
    L=textos_(q);o={'solo':med(L)}
    if q[0] not in('Voynich dud. unidos','Plinio+Celso','cocina'):o['pares']=med(grupos(L,2));o['trios']=med(grupos(L,3))
    return q,o,orden(L,random.Random(5))
if __name__=='__main__':
    Q=[(n,v) for v in 'AB' for n in('Voynich','Voynich dud. unidos','Voynich barajado (pag.)')]+[(n,'B') for n in('Naibbe/Plinio','Naibbe/cocina','Timm','Plinio+Celso','cocina')]
    with Pool(9) as p:Z=p.map(uno,Q,chunksize=1)
    print('cob = % de palabras de una mitad (pliegos distintos) ya vistas en la otra, con 3000 por mitad o las que haya');print(f"{'':30}{'':6}     n    h2   long    sd  tipos   cob  (n por mitad)")
    for q,o,_ in Z:
        for k,m in o.items():print(f"{q[0]+' '+q[1]:30}{k:6}{m['n']:6d} {m['h2']:5.2f} {m['lon']:6.2f} {m['sd']:5.2f} {m['tip']:6.2f} {m['cob']:5.1f}  {m['nN']}")
    print('\nSecuencias repetidas (% real / % barajando el renglon, z) y bits entre palabras vecinas')
    for q,_,o in Z:print(f"{q[0]+' '+q[1]:30} pares {o[2][0]:5.2f}/{o[2][1]:5.2f} z={o[2][2]:5.1f} | trios {o[3][0]:5.2f}/{o[3][1]:5.2f} z={o[3][2]:5.1f} | bits {o['mi'][0]:+.3f} z={o['mi'][1]:.1f}")
