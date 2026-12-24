"""Segunda prueba exploratoria: como explora22.py, pero las palabras del interior se aprenden SIN las primeras de renglon (antes iban mezcladas), y las que abren parrafo salen de su propia frecuencia de clases.
'dos': enlace aprendido, regla izquierda doble y dos numeros por bloque: cuanto se evitan qo- y o+galaza al empezar. 'clase': la clase de la primera palabra se saca de su frecuencia al empezar en el ajuste (29 por bloque) y la palabra, del modelo"""
import duelo22 as D
from duelo22 import *
from corre22b import motivos,med,extra,R,T
LIM=lambda L:[w for l in L for w in l['ws'][1:-1] if ok(w)]
def haz(m,v,k_,seed,s,ini):
    tr,te=lados(v,k_);ot=lados('B' if v=='A' else 'A',k_)[0];r=random.Random(f'22y{m}{v}{k_}{seed}{ini}');b=bloquea(tr);S,_,_=tabla22(tr);M=Comp(LIM(tr)+LIM(ot)) if m=='P' else None;G={};AB={};out=[]
    for x in b:
        W=LIM(b[x])
        if m=='P':phi=pesos_n(M,W,None);uno=lambda phi=phi:M.saca(r,phi)
        else:uno=lambda W=W:r.choice(W)
        st=[l['ws'][0] for l in b[x] if not l['ini'] and ok(l['ws'][0])];it=[w for l in b[x] for w in l['ws'][1:-1] if ok(w)];t=lambda k,L:np.mean([fina(w)==k for w in L]);tq=lambda L:np.mean([w[0]=='q' for w in L])
        ap=Counter(fina(l['ws'][0]) for l in b[x] if l['ini'] and ok(l['ws'][0]));qa=defaultdict(list);[qa[fina(w)].append(w) for w in (uno() for _ in range(6000))];Ka=[k for k in KF if ap[k] and qa[k]];AB[x]=(Ka,[ap[k] for k in Ka],qa)
        if ini=='dos':RI=regla22(b[x],'todo');aq=min(1,tq(st)/max(tq(it),1e-9));ao=min(1,t('o+galaza',st)/max(t('o+galaza',it),1e-9));RI['y']=0.;yg=max(0,t('y+galaza',st)-t('y+galaza',it));RI['y']=min(1,yg/max(t('o+galaza',it),1e-9));ao=min(1,ao/max(1-RI['y'],1e-9));G[x]=(uno,RI,(aq,ao))
        else:
            c=Counter(fina(w) for w in st);q=defaultdict(list);[q[fina(w)].append(w) for w in (uno() for _ in range(8000))];K=[k for k in KF if c[k] and q[k]];G[x]=(uno,None,(K,[c[k] for k in K],q))
    B_={c for _,c in S};mx={}
    for l in te:
        uno,RI,Q=G[blk(l)];x=[]
        for j in range(len(l['ws'])):
            if j:
                a=x[-1][-1]
                if a not in mx:mx[a]=max([math.exp(s*S.get((a,c),0.)) for c in B_])
                for _ in range(80):
                    w=uno()
                    if r.random()*mx[a]<math.exp(s*S.get((a,w[0]),0.)):break
            elif l['ini']:qa=AB[blk(l)];w=r.choice(qa[2][r.choices(qa[0],qa[1])[0]])
            elif ini=='dos':
                while 1:
                    w=uno();f=fina(w)
                    if w[0]=='q' and r.random()>Q[0]:continue
                    # la o+galaza que se evita o pasa a y+galaza o deja el sitio a otra palabra
                    if f=='o+galaza':
                        if r.random()<RI['y']:w='y'+w[1:];break
                        if r.random()>Q[1]:continue
                        break
                    w=pon_amp(w,RI,r);break
            else:w=r.choice(Q[2][r.choices(Q[0],Q[1])[0]])
            x.append(w)
        out.append(dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],ws=x,du=[False]*len(x)))
    for x in b:cierra([a for a,l in zip(out,te) if blk(l)==x],tasas_cierre(b[x]),r,1)
    return out
def f(a):
    m,ini,sd,par=a;Z=[sum((haz(m,v,k,sd,par[v,k],ini) for k in range(3)),[]) for v in 'AB'];M=medir20(Z,sd);M['_perfil']=perfil22(Z[0]+Z[1]);M['_fin']=finales(Z);return (m,ini),sd,M
SF=['y','n','l','r','m','o','s','d']
def finales(Z):
    """puntos de cambio del ultimo signo al cierre del renglon frente al interior, A y B"""
    o=[]
    for L in Z:F=Counter(l['ws'][-1][-1] for l in L if len(l['ws'])>=4 and ok(l['ws'][-1]));I=Counter(w[-1] for l in L if len(l['ws'])>=4 for w in l['ws'][1:-1] if ok(w));o.append([100*(F[c]/sum(F.values())-I[c]/sum(I.values())) for c in SF])
    return np.array(o)
def reparte(n):
    import duelo14
    if n:
        for q in list(duelo14.PAR):duelo14.PAR[q]=random.Random(f'{n}{q[0]}{q[2]}').randrange(3)
if __name__=='__main__':
    n_=int(sys.argv[1]) if len(sys.argv)>1 else 0;reparte(n_)
    from corre22b import elige
    P=elige();J=[(m,i,s,P['Pt libre' if m=='P' else 'V libre']) for m in 'PV' for i in('dos','clase') for s in range(8)]
    with Pool(8 if not n_ else 4,initializer=reparte,initargs=(n_,)) as p:Z0=p.map(f,J,chunksize=1)
    Z=defaultdict(list);[Z[q].append(M) for q,s,M in Z0];V=[corpus('A'),corpus('B')];VP=perfil22(V[0]+V[1]);pickle.dump(Z0,open(INT+f'exp22b{n_}.pkl','wb'))
    for q,L in Z.items():
        M=med(L);h=puntos(M,T,R)[1];_,_,p8,p9=extra(L);pf=np.mean([x['_perfil'] for x in L],0);s3=[round(puntos(x,T,R)[1][3],2) for x in L];print(q,' '.join(f'{x:.2f}' for x in h.values()),f'{p8:.2f} {np.mean(p9):.2f} total {sum(h.values())+p8+float(np.mean(p9)):.2f} | uni B {M["B"]["uni"]:.3f} ini A {M["A"]["ini"]:.3f} ini B {M["B"]["ini"]:.3f} | huella 3 por semilla {s3} | qo+g {pf[1][0]:+.1f} o+g {pf[1][2]:+.1f} motivos {motivos(pf,VP)} | correlacion A {np.corrcoef(pf[0],VP[0])[0,1]:.2f} B {np.corrcoef(pf[1],VP[1])[0,1]:.2f}');print('    fuera de tolerancia:',[(k,round(M[k[0]][k[1]],3),round(T[k[0]][k[1]],3)) for k,x in puntos(M,T,R)[0].items() if x<1 and k[0]!='AB'])
    print('Ultimo signo al cierre frente al interior, puntos',SF);fV=finales(V)
    for i,v in enumerate('AB'):print(' ',v,'Voynich',fV[i].round(1),'| Piezas',np.mean([x['_fin'] for x in Z['P','dos']],0)[i].round(1))
