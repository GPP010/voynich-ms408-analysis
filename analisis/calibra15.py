"""Calibracion y potencia, SIN mirar el orden real de las piezas del Voynich. Los folios de Botanica se barajan de sitio antes de cada simulacion. Salida r50.txt"""
from salto15 import *
def baraja_hojas(U,r):
    """intercambia hojas de Botanica entre posiciones: rompe cualquier relacion con el orden y conserva la variacion real entre hojas"""
    H=[u for u in U if u['sec'][0]=='H'];g=defaultdict(list);[g[u['hoja']].append(u) for u in H];hs=list(g);q=hs[:];r.shuffle(q);o=[u for u in U if u['sec'][0]!='H']
    for a,b in zip(hs,q):
        A,B=g[a],g[b][:];r.shuffle(B)
        for k,u in enumerate(A):o.append({**u,'ws':B[k%len(B)]['ws']})
    return sorted(o,key=lambda u:u['pos'])
def inyecta(U,delta,r,modo='orden'):
    """deriva: cada folio de Botanica cambia una fraccion de sus palabras, creciente con el orden de 0 a delta, por palabras de la otra seccion"""
    P=[w for u in U if u['sec'][0]!='H' for w in u['ws']];H=[u for u in U if u['sec'][0]=='H'];a,b=H[0]['pos'],H[-1]['pos'];o=[]
    for u in U:
        if u['sec'][0]=='H':
            f=delta*(u['pos']-a)/(b-a) if modo=='orden' else delta*(u['pos']-min(x['pos'] for x in H if x['cua']==u['cua']))/7
            u={**u,'ws':[r.choice(P) if r.random()<f else w for w in u['ws']]}
        o.append(u)
    return o
def sim(a):
    v,modo,d,s=a;r=random.Random(f'{a}');U=folios(v,('H1','P1') if v=='A' else ('H2','B2'));U=inyecta(baraja_hojas(U,r),d,r,modo);M=Med(U);H=ix(U,lambda u:u['sec'][0]=='H');P=ix(U,lambda u:u['sec'][0]!='H');o={'J':dist(M.d2(H,P))}
    if modo=='cuaderno':o['dentro']=dentro(M,H,150,s);return a,o
    if v=='A':
        _,_,E,L=salto_A(M);pl=placebo(M,E,P);o['lam']=(M.lam(L,E,P),pl.std());a_,b_=mitades_orden(M,E);o['mit']=dist(M.d2(a_,b_))/dist(M.d2(E,P))
        E_=E+L
    else:E_=H
    y=M.notas(H,P)[:len(H)];x=np.array([U[i]['pos'] for i in H],float);x=(x-x.min())/(x.max()-x.min());o['ten']=tendencia(M,H,x,y,200,s);return a,o
def libro(a):
    v,l1,l2,s=a;U=folios(v,('H1','P1') if v=='A' else ('H2','B2'));t1,t2=obra(l1),obra(l2);H=[u for u in U if u['sec'][0]=='H'];P=[u for u in U if u['sec'][0]!='H'];nP=sum(len(u['ws']) for u in P);nH=sum(len(u['ws']) for u in H)
    d2=len(t2)-nP if l1==l2 else s*701%max(1,len(t2)-nP);UU=sorted(rellena_f(H,t1)+rellena_f(P,t2,d2),key=lambda u:u['pos']);M=Med(UU);H=ix(UU,lambda u:u['sec'][0]=='H');P=ix(UU,lambda u:u['sec'][0]!='H');a_,b_=mitades_orden(M,H);z=plano([UU[i] for i in H],[UU[i] for i in P]);o=dict(J=dist(M.d2(H,P)),mit=dist(M.d2(a_,b_)),Ip=z['Ip'],E=z['E'],den=dentro(M,H,200)[:3])
    if v=='A':_,_,E,L=salto_A(M);o['lam']=M.lam(L,E,P)
    return a,o
if __name__=='__main__':
    U=folios('A',('H1','P1'));print('Botanica A y Farmaceutica:',[(u['fol'],u['hoja'],u['sec'],len(u['ws'])) for u in U][-14:],len(U))
    Q=[(v,'orden',d,s) for v in 'AB' for d in(0,.25,.5,1.) for s in range(60)]+[('A','cuaderno',d,s) for d in(0,.25,.5,1.) for s in range(40)];LB=[('A',b,b,0) for b in('celso2','celso3','celso5','celso7','celso4','celso6')]+[('B',b,b,0) for b in('celso2','celso3','celso5','celso7','celso4','celso6','celso8')]+[(v,a,b,0) for v in 'AB' for a,b in(('celso5','celso7'),('celso7','celso5'),('celso2','celso7'),('celso2','celso5'),('celso3','celso8'),('celso6','celso7'),('celso4','celso5'),('celso7','celso8'))]
    with Pool(9) as p:Z=p.map(sim,Q,chunksize=4);L=p.map(libro,LB,chunksize=1)
    G=defaultdict(list);[G[a[:3]].append(o) for a,o in Z]
    print('\nPOTENCIA. delta = fraccion del camino Botanica -> otra seccion que se recorre a lo largo del orden')
    for k,O in G.items():
        t=f"{k[0]} {k[1]:9} delta {k[2]:.2f} | distancia entre secciones {np.mean([o['J'] for o in O]):.2f}"
        if 'lam' in O[0]:x=[o['lam'][0] for o in O];t+=f" | nota de la Botanica tardia {np.mean(x):+.2f} (desv. {np.std(x):.2f}; placebo {np.mean([o['lam'][1] for o in O]):.2f}); limite sup. <0,5 en {100*np.mean([o['lam'][0]+1.96*o['lam'][1]<.5 for o in O]):.0f}%, inf. >0,5 en {100*np.mean([o['lam'][0]-1.96*o['lam'][1]>.5 for o in O]):.0f}% | mitades/salto {np.mean([o['mit'] for o in O]):+.2f} (desv. {np.std([o['mit'] for o in O]):.2f})"
        if 'ten' in O[0]:t+=f" | pendiente {np.mean([o['ten'][0] for o in O]):+.2f} (desv. {np.std([o['ten'][0] for o in O]):.2f}) detectada {100*np.mean([o['ten'][2]<.025 for o in O]):.0f}%"
        if 'dentro' in O[0]:t+=f" | dentro de cuaderno detectada (p<0,025) {100*np.mean([o['dentro'][2]<.025 for o in O]):.0f}%"
        print(t)
    print('\nLIBROS DE CELSO vertidos en los mismos folios. J = distancia Botanica/otra; mitades = principio/final dentro del bloque de Botanica')
    for a,o in L:print(a[0],a[1],'->',a[2],'mismo libro' if a[1]==a[2] else 'otro libro ',f"J {o['J']:+.2f} mitades {o['mit']:+.2f} Ip {o['Ip']:+.3f} E {o['E']:+.4f}",f"nota tardia {o.get('lam',float('nan')):+.2f} dentro p={o['den'][2]:.3f}")
