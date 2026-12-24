"""Parte 3b sellada: prediccion de palabras nuevas en hojas no vistas"""
from palabras21 import *
CP2=[(a,b) for a in('Pt','P20') for b in('Vm','V1','Nt','N20')]
def calcula():
    J=[(v,k) for v in 'AB' for k in range(3)]
    with Pool(6) as p:pickle.dump(p.map(evalua,J,chunksize=1),open(INT+'pal21.pkl','wb'))
def bits(Z,nuevas):
    """log2 de cada caso con mezcla modelo + escape; los pesos de cada parte se estiman en las otras dos partes de la misma variedad. Las nuevas se puntuan entre las nuevas"""
    F=[];B=[]
    for v in 'AB':
        D_={a[1]:[o for o in out if o[5] or not nuevas] for a,out,_,_ in Z if a[0]==v}
        for k in range(3):
            q=np.zeros((len(D_[k]),len(MOD)+1));ot=[o for j in D_ if j!=k for o in D_[j]]
            for i,m in enumerate(MOD):
                f=lambda S:np.array([[o[7][i],o[9]] if nuevas else [o[6][i],o[8]]+([o[10]] if m in('Vm','V1') else []) for o in S]);w=em(f(ot));q[:,i]=np.log2(f(D_[k])@w)
            q[:,-1]=[math.log2(o[9] if nuevas else o[8]) for o in D_[k]];F+=[(v,)+o[1:4]+(o[4],) for o in D_[k]];B.append(q)
    return F,np.vstack(B)
def remu(F,B,rg,n=2000):
    g=defaultdict(list);[g[f[0],f[1]].append(i) for i,f in enumerate(F)];K=np.array([np.r_[B[v].sum(0),len(v)] for v in g.values()]);v0=np.array([k[0] for k in g]);R=[]
    for _ in range(n):J=np.r_[tuple(rg.choice(np.where(v0==v)[0],(v0==v).sum()) for v in 'AB')];s=K[J].sum(0);R.append(s[:-1]/s[-1])
    return B.mean(0),np.array(R)
def aciertos(Z,rg,n=2000,Ns=(100,300,1000)):
    """palabras nuevas distintas que salen de verdad entre las N que el modelo da por mas probables; suma de las 6 pruebas. Remuestreo de hojas de prueba"""
    H=[]
    for a,out,top,_ in Z:
        g=defaultdict(set);[g[o[1]].add(o[4]) for o in out if o[5]];hs=sorted({o[1] for o in out});H.append((hs,g,{m:{w:i for i,w in enumerate(t)} for m,t in top.items()}))
    def c(sel):
        o=np.zeros((len(MOD),len(Ns)));t=0
        for (hs,g,tp),J in zip(H,sel):
            S=set().union(*(g[h] for h in J)) if J else set();t+=len(S)
            for i,m in enumerate(MOD):r=[tp[m][w] for w in S if w in tp[m]];o[i]+=[sum(x<N for x in r) for N in Ns]
        return o,t
    o,t=c([h[0] for h in H]);B=np.array([c([[h[0][i] for i in rg.integers(0,len(h[0]),len(h[0]))] for h in H])[0] for _ in range(n//4)]);return o,B,t
def tabla():
    Z=pickle.load(open(INT+'pal21.pkl','rb'));rg=np.random.default_rng(9);al=[o for z in Z for o in z[1]];nu=[o for o in al if o[5]];print(f'palabras de prueba {len(al)}, nuevas {len(nu)} ({100*len(nu)/len(al):.1f} %), distintas {len({(o[0],o[4]) for o in nu})}; por variedad',{v:round(100*np.mean([o[5] for o in al if o[0]==v]),1) for v in 'AB'})
    F1,B1=bits(Z,False);m1,R1=remu(F1,B1,rg);F2,B2=bits(Z,True);m2,R2=remu(F2,B2,rg);h,Bh,t=aciertos(Z,rg);mn={m:np.average([z[3][m] for z in Z],weights=[len(z[1]) for z in Z]) for m in MOD}
    print(f"\n{'':30} masa que da a nuevas | todas: bits/palabra (perplejidad) | nuevas: bits/palabra, dado que es nueva | aciertos entre las 100, 300, 1000 mas probables (de 600, 1800, 6000)")
    for i,m in enumerate(MOD):print(f'{NMO[m]:30} {100*mn[m]:5.1f} % | {-m1[i]:.2f} ({2**-m1[i]:.0f}) | {-m2[i]:.2f} | {h[i][0]:.0f} {h[i][1]:.0f} {h[i][2]:.0f}')
    print(f"{'solo escape':30}         | {-m1[-1]:.2f} | {-m2[-1]:.2f} | distintas nuevas en las pruebas: {t}")
    ic=lambda x:'(%.2f a %.2f)'%tuple(np.percentile(x,(2.5,97.5)));print('\nDuelos: ventaja en bits por palabra nueva y en aciertos entre 1000 (IC 95 %)')
    for a,b in CP2:
        i,j=MOD.index(a),MOD.index(b);d=R2[:,i]-R2[:,j];e=Bh[:,i,2]-Bh[:,j,2];q=lambda x:1 if np.percentile(x,2.5)>0 else -1 if np.percentile(x,97.5)<0 else 0;s=q(d)+q(e);d1=R1[:,i]-R1[:,j];print(f'  {NMO[a]} frente a {NMO[b]}: {m2[i]-m2[j]:+.2f} {ic(d)} bits; {h[i][2]-h[j][2]:+.0f} ({np.percentile(e,2.5):.0f} a {np.percentile(e,97.5):.0f}) aciertos ->','GANA' if s==2 else 'PIERDE' if s==-2 else 'MIXTO' if q(d)*q(e)<0 else 'EMPATE',f'| todas las palabras {m1[i]-m1[j]:+.2f} {ic(d1)}')
    for v in 'AB':k=[i for i,f in enumerate(F2) if f[0]==v];print(f'  solo {v}: bits por palabra nueva',{m:round(-B2[k,i].mean(),2) for i,m in enumerate(MOD)},'escape',round(-B2[k,-1].mean(),2))
if __name__=='__main__':{'calcula':calcula,'tabla':tabla}[sys.argv[1]]()
