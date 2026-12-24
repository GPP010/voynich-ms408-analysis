"""Comprobaciones NO prerregistradas (se informan como tales) y lamina de recortes."""
from img_resultado import *
from img_ver import *
ok=[q for q in J if q['c'] and not q['malo'] and np.isfinite(q['Dmin'])];g=lambda q,m='Dmin':q[m]/q['W']
def pal(q): u=R[q['u']];return ''.join(u['G'][q['j']:q['nw']])
def ic_ren(Q,fun,nb=2000):
    """remuestreo de renglones dentro de folio"""
    by={};[by.setdefault(q['p'],{}).setdefault(q['n'],[]).append(q) for q in Q];o=[]
    for _ in range(nb):
        s=[q for p,L in by.items() for i in rg.integers(0,len(L),len(L)) for q in list(L.values())[i]]
        try:o.append(fun(s))
        except Exception:pass
    return np.nanpercentile(o,[2.5,97.5]).round(2)
if __name__=='__main__':
    ex=[q for q in ok if q['c']=='intra' and g(q)>1];print('intra >1 ancho:',len(ex),'de',sum(q['c']=='intra' for q in ok),Counter(q['p'] for q in ex))
    lim=[q for q in ok if not(q['c']=='intra' and g(q)>1)];fila('sin intra >1 (posible error de alineacion)',indice(lim,'Dmin'));fila('idem Dnuc',indice(lim,'Dnuc'))
    sq=[q for q in J if not(q['c']=='firme' and q['b']=='q')];fila('firmes sin q (q intra: 1 caso)',indice(sq,'Dmin'));fila('idem Dnuc',indice(sq,'Dnuc'))
    # medianas
    def med_I(Q):
        d=[q for q in Q if q['c']=='debil'];f=[q for q in Q if q['c']=='firme'];rk={};rb={}
        for q in Q:
            if q['c']=='intra': rk.setdefault(q['k'],[]).append(g(q));rb.setdefault(q['b'],[]).append(g(q))
        rk={k:np.median(v) for k,v in rk.items()};rb={k:np.median(v) for k,v in rb.items()};return np.median([g(q)-rk[q['k']] for q in d])/np.median([g(q)-rb[q['b']] for q in f if q['b'] in rb])
    sub=[q for q in ok if q['c'] in('debil','firme') or (q['c']=='intra' and (q['k'] in {''.join(z) for z in DEB} or q['b'] in 'oqCS'))];print('indice con medianas',round(med_I(sub),2),ic_ren(sub,med_I,400))
    # aiin/daiin con la misma vara y agrupado por renglon
    AI=('aiin','ain','aiiin');A=[q for q in ok if q['e'] in(1,2) and q['a'] in 'rs' and pal(q) in AI];D=[q for q in ok if q['e'] in(1,2) and q['a']=='y' and pal(q) in tuple('d'+x for x in AI)]
    for m in('Dmin','Dnuc'):
        ia=np.mean([g(q,m) for q in ok if q['c']=='intra' and q['b']=='a' and np.isfinite(q[m])]);idd=np.mean([g(q,m) for q in ok if q['c']=='intra' and q['b']=='d' and np.isfinite(q[m])]);S_={id(q) for q in A}
        f=lambda s:np.nanmean([g(q,m)-ia for q in s if id(q) in S_])-np.nanmean([g(q,m)-idd for q in s if id(q) not in S_]);f0=lambda s:np.nanmean([g(q,m) for q in s if id(q) in S_])-np.nanmean([g(q,m) for q in s if id(q) not in S_])
        print(m,'aiin-daiin, misma vara (signo derecho):',round(f(A+D),2),ic_ren(A+D,f),'| en bruto:',round(f0(A+D),2),ic_ren(A+D,f0))
    ol=lambda Q:np.mean([g(q) for q in Q]).round(2);print('daiin tras y',ol(D),'| otros espacios firmes tras y',ol([q for q in ok if q['c']=='firme' and q['a']=='y']),'| aiin tras r,s',ol(A),'| r,s|a sin aiin',ol([q for q in ok if q['c']=='debil' and q['b']=='a' and q['a'] in 'rs' and q not in A]),'| dudosos en aiin',sum(q['e']==2 for q in A),'en daiin',sum(q['e']==2 for q in D));print('por folio aiin/daiin',{p:(sum(q['p']==p for q in A),sum(q['p']==p for q in D)) for p in MANO})
    h=lambda x:np.histogram(x,np.arange(0,2.01,.1))[0].tolist()
    for t,Q in(('r|a,s|a con y sin espacio',[q for q in ok if q['k'] in('ra','sa')]),('l|a,l|k,o|l',[q for q in ok if q['k'] in('la','lk','ol')]),('intra',[q for q in ok if q['c']=='intra']),('debil',[q for q in ok if q['c']=='debil']),('firme',[q for q in ok if q['c']=='firme'])): print(t,h([g(q) for q in Q]))
    # lamina: ejemplos elegidos por cuantiles, no a ojo
    F=[]
    for c in('debil','firme','intra'):
        Q=sorted([q for q in ok if q['c']==c],key=g);T=[]
        for k in(.05,.2,.35,.5,.65,.8,.95):
            q=Q[int(k*len(Q))];u=R[q['u']];im=IMS.setdefault(u['p'],lee(u['p']));X=np.clip(np.arange(q['x']-95,q['x']+96),0,len(u['Y'])-1);rr=np.arange(-50,46)[:,None]
            s=cv2.remap(cv2.copyMakeBorder(im,0,0,0,0,0),(X[None]+u['x0']+0*rr).astype(np.float32),(u['Y'][X][None]+rr).astype(np.float32),cv2.INTER_LINEAR)
            a,z=Z[q['p']];o=u['oy'][q['x']];best=None
            for y in range(a-3,z+1):
                r=u['bi'][CEN+y+o];L=np.flatnonzero(r[:q['x']+1]);E=np.flatnonzero(r[q['x']:])
                if len(L) and len(E):
                    w=0 if r[q['x']] else q['x']+E[0]-L[-1]-1
                    if best is None or w<best[0]:best=(w,y,L[-1],q['x']+E[0])
            s=cv2.resize(s,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC)
            if best:
                yy=int((best[1]+o+50)*1.5);x1,x2=[int((v-q['x']+95+.5)*1.5) for v in best[2:]];x2=max(x2,x1+2);cv2.line(s,(x1,yy),(x2,yy),(0,0,230),2);[cv2.line(s,(v,yy-9),(v,yy+9),(0,0,230),2) for v in(x1,x2)]
            t=np.full((44,s.shape[1],3),255,np.uint8);N={'C':'ch','S':'sh','T':'cth','K':'ckh','P':'cph','F':'cfh'};cv2.putText(t,f"{N.get(q['a'],q['a'])}{'|' if c!='intra' else '+'}{N.get(q['b'],q['b'])}  {q['Dmin']:.0f}px = {g(q):.2f}",(6,18),0,.52,(0,0,0),1);cv2.putText(t,f"{q['p']} l.{q['n']}  p{int(k*100)}",(6,37),0,.45,(110,110,110),1);T.append(cv2.copyMakeBorder(np.vstack([s,t]),2,2,2,2,cv2.BORDER_CONSTANT,value=(160,160,160)))
        r=np.hstack(T);b=np.full((r.shape[0],100,3),255,np.uint8);cv2.putText(b,c.upper(),(8,85),0,.65,(0,0,0),2);F.append(np.hstack([b,r]))
    cv2.imwrite('../recortes_huecos.png',np.vstack(F))
