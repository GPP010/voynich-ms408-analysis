"""Section 32, AFTER the seal: attempts to close the gap. Usage: post32.py rules NPROC | cost NPROC | sheets NPROC | figures NPROC
rules: both rules at once, and the fine rule 1.5 and 2 times stronger than its own hand justifies. cost: does the stronger fine rule contradict what is seen inside each hand? sheets: the comparison without each sheet, removed from the Voynich and from the texts. figures: does the rule spoil what S1 already imitated? (the 8 figures of Section 28)"""
import regla32
from regla32 import *
from medidas28 import cifras28,OBJ
E0=regla32.Enl
def Enl2(B,f,T,K,g):
    if K is not None:return E0(B,f,T,K,g)
    (n1,T1,K1,g1),(n2,T2,K2,g2)=T;C=copy.copy(B);C.enl=E0(B,REG[n1],T1,K1,g1);C.ult=range(len(B.W));return E0(C,REG[n2],T2,K2,g2)
regla32.Enl=Enl2;REG['both']=None
R=pickle.load(open(INT+'ajuste32.pkl','rb'))
def regla(q,v):
    if v=='both':return ('both',(R[q,'sencilla'],R[q,'fina']),None,1.)
    n,T,K,g=R[q,'fina'];return (n,T,K,g*float(v[6:]))
def una(a):s,q,v=a;o=cruza(genera(s,regla(q,v)),s);return a,{e:o[e] for e,_ in EJ}
FO=sorted({l['fold'] for b in BLO for l in bloqueB(b)})
def sin(X,f):return [[l for l in x if l['fold']!=f] for x in X]
def hoja(s):
    X=genera(s,R[s//2%2,'sencilla']);return {f:{e:v for e,v in cruza(sin(X,f),s).items() if e!='o'} for f in FO}
def vhoja(f):return f,{e:v for e,v in cruza(sin([bloqueB(b) for b in BLO],f),1,1000).items() if e!='o'}
def cif(a):
    s,q=a;return a,cifras28(sum(genera(s,None if q is None else R[q,'sencilla']),[]))[0]
def coste(a):
    s,q,m=a;n,T,K,g=R[q,'fina'];X=genera(s,(n,T,K,g*m));o=cruza(X,s);V=[[l for l in X[q]]];return a,(dentro(tablas(hojas(X[q]),'fina'),K),dentro(tablas(hojas(X[1-q]),'fina'),K),*[o[e] for e,_ in EJ])
if __name__=='__main__':
    c,n=sys.argv[1],int(sys.argv[2])
    with Pool(n) as p:
        if c=='rules':
            V=['both','fina x1.5','fina x2'];O=p.map(una,[(80000+i,q,v) for i in range(24) for q in MAN for v in V],chunksize=1);x=cruza([bloqueB(b) for b in BLO],1,1000)
            for v in V:
                print(v+': ',end='')
                for e,_ in EJ:w=np.array([o[e] for a,o in O if a[2]==v]);print(f'{e} {w.mean():.1f} ({w.std(ddof=1):.1f}), Voynich {x[e]:.1f} is {(x[e]-w.mean())/w.std(ddof=1)/math.sqrt(1+1/len(w)):+.1f} sd, reached by {(w>=x[e]).sum()}/{len(w)}',end=' | ')
                print()
        elif c=='cost':
            M=(1.,1.25,1.5);O=p.map(coste,[(83000+i,q,m) for i in range(24) for q in MAN for m in M],chunksize=1);L=[bloqueB(b) for b in BLO];x=cruza(L,1,1000)
            for q in MAN:
                K=R[q,'fina'][2];z=[dentro(tablas(hojas(L[q]),'fina'),K),dentro(tablas(hojas(L[1-q]),'fina'),K)]+[x[e] for e,_ in EJ];print(f"fine rule learned on {('Hand 2','Hand 3')[q]} | Voynich: "+', '.join(f'{k} {v:.1f}' for k,v in zip(('own-hand affinity','affinity in the other hand','families','pairs','direction'),z)))
                for m in M:
                    w=np.array([o for a,o in O if a[1]==q and a[2]==m]);print(f'   strength x{m:g}: '+' | '.join(f'{k} {w[:,i].mean():.1f} ({w[:,i].std(ddof=1):.1f}), at or above Voynich {(w[:,i]>=z[i]).sum()}/{len(w)}' for i,k in enumerate(('own','other','families','pairs','direction'))))
        elif c=='sheets':
            O=p.map(hoja,range(81000,81040),chunksize=1);X=dict(p.map(vhoja,FO,chunksize=1))
            for f in FO:print(f'without {f}: '+' | '.join(f"{e} Voynich {X[f][e]:.1f}, {(X[f][e]-w.mean())/w.std(ddof=1)/math.sqrt(1+1/len(w)):+.1f} sd, reached by {(w>=X[f][e]).sum()}/{len(w)}" for e,_ in EJ for w in [np.array([o[f][e] for o in O])]))
        else:
            O=p.map(cif,[(82000+i,q) for i in range(16) for q in(None,0,1)],chunksize=1);z,er=cifras28(sum([bloqueB(b) for b in BLO],[]));print('figure | Voynich | S1 | S1+rule from hand 2 | from hand 3')
            for i,k in enumerate(OBJ):print(k,'|',round(float(z[i]),2),'|',' | '.join(f'{np.mean([o[i] for a,o in O if a[1]==q]):.2f} ({np.std([o[i] for a,o in O if a[1]==q],ddof=1):.2f})' for q in(None,0,1)))
