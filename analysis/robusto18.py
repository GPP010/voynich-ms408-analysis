"""Sensibilidades de la seccion 18: f58 con otras referencias, posiciones, caras y cortes; y recuento de interruptores en todos los pares de signos"""
from corre18 import *
G=nombre();u=umbrales();F=junta(G['f58']);M=G['M3B'];rg=np.random.default_rng(3)
def v1(P,R,t):v=vec(P,R);j=juntas(v[:NG]);i=j.argsort()[::-1][:3];print(f'  {t:28s} gamma {v[NG]:5.2f}  D {v[NG+1]:.2f}  {" ".join(f"{NJ[k]} {j[k]:.2f}" for k in i)}  -> {decide(v[:NG],v[NG],v[NG+1],u)}')
if __name__=='__main__':
    print('== f58 frente a la mano 3');P=pals(F);R=Ref(pals(junta(M)));v1(P,R,'principal')
    for q in('f58r','f58v'):v1(pals([l for l in F if l['page']==q]),R,q)
    I=lambda P:[x for x in P if x[3]==1];v1(I(P),Ref(I(pals(junta(M)))),'solo interior')
    v1([x[:3]+(1,)+x[4:] for x in P],Ref([x[:3]+(1,)+x[4:] for x in pals(junta(M))]),'sin mirar la posicion')
    for h in M:v1(P,Ref(pals(junta(x for x in M if x is not h))),'sin '+h['u'][0])
    def une(L):
        o=[]
        for l in L:
            ws=[];[ws.append(w) if s!=',' or not ws else ws.__setitem__(-1,ws[-1]+w) for w,s in zip(l['ws'],l['sep'])];o.append(dict(l,ws=ws))
        return o
    v1(pals(une(F)),Ref(pals(une(junta(M)))),'espacios dudosos unidos');v1(P,Ref(pals(junta(M+G['Bot2']))),'referencia mano 3 + Bot. B')
    q=[v for v in Ref(pals(junta(M))).qv]
    print('== pares de signos (con bordes de palabra) que separan del todo las 27 hojas de A (sin f58) y las 21 de B');U=unidades();X=[]
    for x in U:
        c=Counter();n=0
        for l in x['L']:
            for w in l['ws']:
                if ok(w):n+=1;c.update({a+b for a,b in zip('^'+w,w+'$')})
        X.append({k:100*a/n for k,a in c.items()})
    K=set().union(*X);A=[i for i,x in enumerate(U) if x['lang']=='A' and x['mano']=='1'];B=[i for i,x in enumerate(U) if x['lang']=='B'];f=[i for i,x in enumerate(U) if x['blo']=='A:mano3'][0];o=[]
    for k in K:
        a,b=np.array([X[i].get(k,0) for i in A]),np.array([X[i].get(k,0) for i in B])
        if max(a.mean(),b.mean())<1:continue
        auc=(a[:,None]<b[None]).mean()+.5*(a[:,None]==b[None]).mean();o.append((max(auc,1-auc),k,a,b))
    for s,k,a,b in sorted(o,key=lambda x:-x[0])[:16]:x=X[f].get(k,0);print(f'  {k} separa {s:.3f}  A {a.mean():.1f} ({a.min():.1f}-{a.max():.1f})  B {b.mean():.1f} ({b.min():.1f}-{b.max():.1f})  f58 {x:.1f} -> {"A" if (a<=x).mean()*(a>=x).mean() and not (b<=x).mean()*(b>=x).mean() else "B" if (b<=x).mean()*(b>=x).mean() and not (a<=x).mean()*(a>=x).mean() else "entre o ambas"}')
    print('por hoja, ed (en cualquier sitio) %:',' '.join(f"{x['u'][0]}/{x['mano']}:{X[i].get('ed',0):.1f}" for i,x in enumerate(U)))
    print('orden de f58 entre las 49 hojas:',{t:(round(f1:=val[f],1),int((val>val[f]).sum())+1) for t,val in {t:np.array([100*np.mean([bool(re.search(r,w)) for l in x['L'] for w in l['ws'] if ok(w)]) for x in U]) for t,r in(('-al','al$'),('-ar','ar$'),('-ol','ol$'),('l-','^l'),('vocal+l/r','[ao][lr]$'),('-aiin/-ain','ai+n$'),('ee','ee'))}.items()})
