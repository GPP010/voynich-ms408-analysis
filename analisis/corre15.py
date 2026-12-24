"""Seccion 15, pruebas selladas. Salida r51.txt; notas por folio en intermedios/notas15.pkl"""
from salto15 import *
import pickle
def A(cfg):
    cn,dud,inte=cfg;co=globals()[cn];U=folios('A',('H1','P1'),dud,inte);M=Med(U,co);H,P,E,L=salto_A(M);o=[];r=np.random.default_rng(1)
    J=M.d2(H,P);pl=placebo(M,E,P);lam=M.lam(L,E,P);sd=pl.std();o.append(f"salto J {dist(J):.2f} | nota tardia {lam:+.2f} (90%: {lam-1.645*sd:+.2f} a {lam+1.645*sd:+.2f}; placebo {pl.mean():+.2f}±{sd:.2f}, max {pl.max():.2f}) por hoja "+' '.join(f"{h} {M.lam([i for i in L if M.h[i]==h],E,P):+.2f}" for h in('O1','Q1')))
    o.append('   al quitar una hoja de Farmaceutica: '+' '.join(f"sin {h} {M.lam(L,E,[i for i in P if M.h[i]!=h]):+.2f}" for h in sorted({M.h[i] for i in P})))
    y=M.notas(H,P);yh=y[:len(H)];x=np.array([U[i]['pos'] for i in H],float);x=(x-x.min())/(x.max()-x.min());b,s,p=tendencia(M,H,x,yh);o.append(f"pendiente Botanica A..Q {b:+.2f} (95%: {b-1.96*s:+.2f} a {b+1.96*s:+.2f}) p={p:.3f}")
    k=[j for j,i in enumerate(H) if i in E];x2=x[k];x2=(x2-x2.min())/(x2.max()-x2.min());b,s,p=tendencia(M,E,x2,yh[k]);a_,b_=mitades_orden(M,E);je=dist(M.d2(E,P));m=dist(M.d2(a_,b_));o[-1]+=f" | solo A..G {b:+.2f}±{s:.2f} p={p:.3f} | mitades A..G {m:+.2f}, /salto {m/je:+.2f}"
    qs=sorted({U[i]['cua'] for i in E});mx=[]
    for c in itertools.combinations(qs,3):mx.append((dist(M.d2([i for i in E if U[i]['cua'] in c],[i for i in E if U[i]['cua'] not in c])),''.join(c)))
    o.append(f"mayor distancia entre grupos de cuadernos A..G, cualquier orden: {max(mx)[0]:.2f} ({max(mx)[1]} frente al resto), /salto {max(mx)[0]/je:.2f}")
    hs=sorted(set(M.h));kP=len({M.h[i] for i in P});z=[]
    for _ in range(5000):
        c=set(r.choice(hs,kP,replace=False));q=[i for i in range(len(U)) if M.h[i] in c];z.append(M.d2(q,[i for i in range(len(U)) if M.h[i] not in c]))
    o.append(f"reparto al azar de hojas: p={(1+sum(np.array(z)>=J))/5001:.4f}, maximo {dist(max(z)):.2f}")
    d=dentro(M,E);sh=misma_hoja(M,E);o.append(f"dentro de cuaderno (A..G, {d[3]} cuadernos): cada folio de separacion suma {d[0]:+.4f}±{d[1]:.4f} de distancia^2 (7 folios = {7*d[0]/J:+.2f} saltos^2) p={d[2]:.3f} | misma hoja {sh[0]:.2f}, otra hoja del cuaderno {sh[1]:.2f} (dist^2)")
    f={U[i]['fol']:v for i,v in zip(H+P,y)};o.append('cuaderno O: '+' '.join(f"{q} {f[q]:+.2f}" for q in('f87','f88','f89','f90'))+f" | Farm-Bot = {(np.average([f['f88'],f['f89']],weights=[M.n[i] for i in P if U[i]['fol'] in('f88','f89')])-np.average([f['f87'],f['f90']])):+.2f}")
    nt=[(U[i]['fol'],U[i]['cua'],U[i]['sec'],U[i]['pos'],float(v),int(M.n[i])) for i,v in zip(H+P,y)];return cfg,o,nt
def B(cfg):
    cn,dud,inte=cfg;co=globals()[cn];o=[];nt=None
    for nom,v,s1,s0 in(('B mano2 Botanica/Balnearia','B',('H2',),('B2',)),('B mano3 Botanica Q2/Recetas','B',('H3',),('S3',))):
        U=folios(v,s1+s0,dud,inte);M=Med(U,co);H=ix(U,lambda u:u['sec'] in s1);P=ix(U,lambda u:u['sec'] in s0);hs=sorted(set(M.h));k=len({M.h[i] for i in H})
        if k>1:
            J=M.d2(H,P);z=[]
            for c in itertools.combinations(hs,k):q=[i for i in range(len(U)) if M.h[i] in c];z.append(M.d2(q,[i for i in range(len(U)) if M.h[i] not in c]))
            a_,b_=mitades_orden(M,H);y=M.notas(H,P);x=np.array([U[i]['pos'] for i in H],float);x=(x-x.min())/(x.max()-x.min());t=tendencia(M,H,x,y[:len(H)]);o.append(f"{nom}: J {dist(J):.2f}, reparto p={np.mean(np.array(z)>=J-1e-12):.4f} | mitades Botanica B {dist(M.d2(a_,b_)):+.2f} | pendiente {t[0]:+.2f}±{t[1]:.2f} p={t[2]:.3f} (sin potencia)");nt=[(U[i]['fol'],U[i]['cua'],U[i]['sec'],U[i]['pos'],float(q),int(M.n[i])) for i,q in zip(H+P,y)]
        else:
            w=[M.pi(H,H)];dg=np.diag(M.G);ps=[]
            for h in sorted({M.h[i] for i in P}):I=[i for i in P if M.h[i]==h];R=[i for i in P if M.h[i]!=h];ps.append(M.pi(R,R)-2*M.pi(I,R))
            o.append(f"{nom}: lejania de Q2 a Recetas {M.pi(P,P)-2*M.pi(H,P):+.2f} frente a cada hoja de Recetas "+' '.join(f'{q:+.2f}' for q in ps)+' (menos norma propia; mayor = mas lejos)')
    for nom,s in(('Balnearia M','B2'),('Recetas T','S3')):
        U=folios('B',(s,),dud,inte);M=Med(U,co);I=list(range(len(U)));d=dentro(M,I);a_,b_=mitades_orden(M,I);sh=misma_hoja(M,I);z=[];r=np.random.default_rng(2);hs=sorted(set(M.h))
        o.append(f"{nom}: por folio {d[0]:+.4f}±{d[1]:.4f} p={d[2]:.3f} | primera/segunda mitad del cuaderno {dist(M.d2(a_,b_)):+.2f} | misma hoja {sh[0]:.2f}, otra hoja {sh[1]:.2f} (dist^2)")
    return cfg,o,nt
def f_(a): return (A if a[0]=='A' else B)(a[1])
def pl(a):
    n,U1,U0=a;z=plano(U1,U0);return n,z['Ip'],z['E'],len(U1),len(U0)
if __name__=='__main__':
    C=[('tercios','espacio',False),('tercios','espacio',True),('eva','espacio',False),('mitades','espacio',False),('tercios','union',False)]
    HA=folios('A',('H1',));PA=folios('A',('P1',));H2=folios('B',('H2',));B2=folios('B',('B2',));S3=folios('B',('S3',));mt=lambda U:(U[:len(U)//2],U[len(U)//2:]);tem=[u for u in HA if u['cua'] not in TARD];tar=[u for u in HA if u['cua'] in TARD]
    Q=[('Botanica A / Farmaceutica',HA,PA),('Botanica B / Balnearia',H2,B2),('Botanica A, primera / segunda mitad',*mt(HA)),('Botanica A, cuadernos A-G / O y Q',tem,tar),('Farmaceutica / Botanica de O y Q',PA,tar),('Balnearia, 1.a / 2.a mitad',*mt(B2)),('Recetas, 1.a / 2.a mitad',*mt(S3)),('Botanica B, D-E / F-G',[u for u in H2 if u['cua'] in 'DE'],[u for u in H2 if u['cua'] in 'FG']),('Recetas / Balnearia (cambia mano)',S3,B2),('Botanica A / Botanica B (cambia mano)',HA,H2)]
    with Pool(9) as p:Z=p.map(f_,[(v,c) for v in 'AB' for c in C],chunksize=1);PL=p.map(pl,Q,chunksize=1)
    for (cfg,o,nt),v in zip(Z,'A'*5+'B'*5):print('\n==',v,cfg[0],'dudosos='+cfg[1],'solo interior' if cfg[2] else 'todo');[print('  ',t) for t in o]
    print('\nPLANO (Ip, E):');[print(f'  {n:42} Ip {i:+.3f} E {e:+.4f} (folios {a}/{b})') for n,i,e,a,b in PL];pickle.dump(dict(A=Z[0][2],B=Z[5][2],plano=PL,Ai=Z[1][2]),open('intermedios/notas15.pkl','wb'))
