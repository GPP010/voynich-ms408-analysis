"""Exploratorio, parte 2 (hacia la seccion 20): comienzo de renglon aprendido por bloque, y Naibbe cuyos homofonos siguen los pesos de pares del bloque. Uso: explora19b.py N|P"""
import inspect,duelo19 as Q
from corre19b import *
src=inspect.getsource(Q.naibbe19).replace('def naibbe19(','def naibbe19x(').replace('pasos=8):','pasos=8,fi=None):').replace("            i+=1 if uno else 2;ws.append(w);pv=w[-1]","""            if fi and j==0 and not l['ini'] and not(ta and re.search('m$|ld?y$',w) and l['n']<3):
                mx=max(fi.values())
                for _ in range(40):
                    if r.random()<fi.get(w[0],0)/mx:break
                    w=compact(COD[f'unigram_{r.choice(TAB)}_{a}']) if uno else dos(a,b,r.choice(TAB))
            i+=1 if uno else 2;ws.append(w);pv=w[-1]""")
exec(src,Q.__dict__);_or=Q.naibbe19
def inicial(L):
    c1=Counter(l['ws'][0][0] for l in L if not l['ini'] and ok(l['ws'][0]));c0=Counter(w[0] for l in L for w in l['ws'][1:] if ok(w));n1,n0=sum(c1.values()),sum(c0.values());return {a:(c1[a]+.5)/n1/((c0[a]+.5)/n0) for a in c0}
def con_inicio(m,lg,v,k_,seed,par):
    """Naibbe: el primer homofono del renglon se elige segun el peso del signo inicial en el bloque (pliegos de ajuste)"""
    tr,_=lados(v,k_);b=bloquea(tr);fi={x:inicial(b[x]) for x in b};cu=[]
    def f(ms,*a,**kw):return Q.naibbe19x(ms,*a,fi=fi[ms[0]['blo']],**kw)
    Q.naibbe19=f
    try:return haz19(m,lg,v,k_,seed,**par)[0]
    finally:Q.naibbe19=_or
VAR=dict(N=[('N + cierre + e+d + inicio','ita',dict(k=4,arr=0,ed=1),1),('N + cierre + pesos de pares','ita',dict(k=4,arr=1,pb=1),0),('N + cierre + pesos + inicio','ita',dict(k=4,arr=0,pb=1),1),('N + cierre + pesos + inicio','lat',dict(k=4,arr=0,pb=1),1)],
 P=[('Piezas pares + inicio','-',None,2)])
def _x(a):
    g,i,s=a;n,l,par,ini=VAR[g][i]
    if g=='P':par=pickle.load(open(INT+'par19PV.pkl','rb'))[('Ppares','-')];L=cruzado19('P','-',s,{k:{**par[k],'ini':1} for k in range(3)})
    elif ini:L=[sum((con_inicio('N',l,v,k,s,par) for k in range(3)),[]) for v in 'AB']
    else:L=cruzado19('N',l,s,{k:par for k in range(3)})
    return i,medir19(L,s)
if __name__=='__main__':
    g=sys.argv[1]
    with Pool(8) as p:Z=p.map(_x,[(g,i,s) for s in range(4) for i in range(len(VAR[g]))],chunksize=1)
    for i,(n,l,*_) in enumerate(VAR[g]):
        Ms=[m for j,m in Z if j==i];M=med(Ms);h=puntos(M,T,R)[1];ras,pl,p8,p9=extra(Ms);print(f'{n} {l}:',' '.join(f'{h[k]:.2f}' for k in h),f'suma7 {sum(h.values()):.2f} prueba8 {p8:.2f} prueba9 {np.mean(p9):.2f} total {sum(h.values())+p8+np.mean(p9):.2f}');print('   uni/ini A %.2f %.2f B %.2f %.2f (Voynich %.2f %.2f, %.2f %.2f) sec A %.2f B %.2f (%.2f, %.2f)'%(M['A']['uni'],M['A']['ini'],M['B']['uni'],M['B']['ini'],T['A']['uni'],T['A']['ini'],T['B']['uni'],T['B']['ini'],M['A']['sec'],M['B']['sec'],T['A']['sec'],T['B']['sec']),'rho %.2f %.2f'%(M['A']['rho'],M['B']['rho']),'plano',{c:tuple(round(x,3) for x in q) for c,q in pl.items()},'rasgos por bloque',{b:[round(float(x)) for x in ras[b]] for b in BLO},[round(x,2) for x in p9])
