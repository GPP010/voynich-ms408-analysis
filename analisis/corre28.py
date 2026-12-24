"""Seccion 28, prueba sellada en las mitades no vistas. Uso: corre28.py pregunta | claves | nueve"""
import sys
from calibra28 import *
from juicio28 import *
import os
FU=os.environ.get('ENSAYO');SU='_ensayo' if FU else ''      # ensayo del programa con un texto de un modelo en lugar del Voynich
def prueba_(v,h):return [{**l,'du':[False]*len(l['ws'])} for l in haz28(FU,v,h,1040)] if FU else mitad(v,1-h)
def _voy(a):
    v,h,q,todo=a;L=[l for l in prueba_(v,h) if l['fold']!=q];return a[:3],mide27(L,VIS[v,h],None,1) if todo else {**mide28(L),'_qb':menos(L,1)}
def pregunta():
    J=[(v,h,q,0) for v in 'AB' for h in(0,1) for q in [None]+sorted({l['fold'] for l in mitad(v,1-h)})]
    with Pool(8) as p:Z=dict(p.map(_voy,J,chunksize=1))
    pickle.dump(Z,open(INT+f'voy28{SU}.pkl','wb'));T={m:carga28(m) for m in('S1','S2','celso','cocina','S2d','S1v')};R={}
    for fil,qi,n in((FIL[0],'_qb','SIN PARECIDO, menos el propio texto barajado (principal)'),(FIL[1],'_qb','SIN PARECIDO ESTRICTA, menos el propio texto barajado'),(FIL[0],'_q','SIN PARECIDO, sin restar el barajado'),(FIL[0],'_qi','SIN PARECIDO, sin la primera ni la ultima palabra del renglon'),(FIL[0],'_q2','SIN PARECIDO, descontando el enlace de dos signos con dos'),(FIL[0],'_qa','SIN PARECIDO, con lo esperado igualado palabra a palabra'),(FIL[2],'_qb','CON PARECIDO, menos el propio texto barajado (informa)')):
        g=lambda v,h,q=None:val(Z[v,h,q],fil,qi);x=np.array([(g(v,0)+g(v,1))/2 for v in 'AB']);X={m:tab28(T[m],m,fil,qi) for m in T};ver,z,c=decide(x,X['S1']);R[fil,qi]=(ver,x,z,c);se=np.zeros((2,2));jk=[]
        for i,v in enumerate('AB'):
            for h in(0,1):
                Q=[q for a,b,q in Z if (a,b)==(v,h) and q];Y=np.array([g(v,h,q) for q in Q]);n_=len(Q);se[i]+=(n_-1)/n_*((Y-Y.mean(0))**2).sum(0)/4
                for y,q in zip(Y,Q):w=x.copy();w[i]=(y+g(v,1-h))/2;jk.append((decide(w,X['S1'])[2],q))
        se=np.sqrt(se);print(f'== {n}: {ver}')
        for k,nk in enumerate(('orden propio','parejas repetidas')):
            for i,v in enumerate('AB'):
                M={m:X[m][:,i,k] for m in X};la=(M['celso'].mean()+M['cocina'].mean())/2;print(f'  {nk:18} {v}: Voynich {x[i,k]:+.2f} (±{se[i,k]:.2f}; mitades {g(v,0)[k]:+.2f} y {g(v,1)[k]:+.2f}) | S1 {M["S1"].mean():+.2f} ({np.percentile(M["S1"],2.5):+.2f} a {np.percentile(M["S1"],97.5):+.2f}), z {z[i,k]:+.2f} | S2 {M["S2"].mean():+.2f} ({np.percentile(M["S2"],2.5):+.2f} a {np.percentile(M["S2"],97.5):+.2f}) | S2 desordenado {M["S2d"].mean():+.2f} | latin en claro {la:+.2f} | camino de S1 a S2: {100*(x[i,k]-M["S1"].mean())/(M["S2"].mean()-M["S1"].mean()):.0f} %')
            d=[a[k] for a,_ in jk];_,c2=zetas(x,X['S2']);print(f'  {nk:18} A y B juntas: z {c[k]:+.2f} frente a S1 (quitando una hoja: {min(jk,key=lambda t:t[0][k])[0][k]:+.2f} ({min(jk,key=lambda t:t[0][k])[1]}) a {max(d):+.2f}; sobre {CORTE} en {sum(a>CORTE for a in d)} de {len(d)}) | {c2[k]:+.2f} frente a S2')
    ver=R[FIL[0],'_qb'][0];E_=[R[FIL[1],'_qb'],R[FIL[0],'_q']];print('VEREDICTO:',ver,'| firme' if ver=='SEÑAL' and all((e[2]>0).all() and (e[3]>1.64).all() for e in E_) else '| no firme' if ver=='SEÑAL' else '')
def claves_():
    with Pool(4) as p:V=dict(p.map(_voy,[(v,h,None,1) for v in 'AB' for h in(0,1)],chunksize=1))
    pickle.dump(V,open(INT+f'voy28c{SU}.pkl','wb'));D={m:carga28o(m) for m in('S1','S2')}
    for n,C in(('sin partidas',CLV),('parejas en bruto',CLB)):
        Z,B,M=claves28(C);x={v:np.array([np.mean([V[v,h,None][k] for h in(0,1)]) for k in C]) for v in 'AB'};r=juzga27(x,B);ver,p1,p2=veredicto(r['total'],fuera(M));print('== las 8 cifras,',n)
        for v in 'AB':
            for k,c in enumerate(C):print(f'  {v} {c:36} Voynich {x[v][k]:7.2f} | '+' | '.join(f"{m} {B[m,v][0][k]:.2f} (z {r['z'][m,v][k]:+.1f}{' FALLA' if abs(r['z'][m,v][k])>TOPE else ''})" for m in('S1','S2')))
        print(f"  ventaja total {r['total']:+.2f} -> {ver} |",{m:('CAE' if r['cae'][m][0] else 'AGUANTA',[C[k] for k in r['cae'][m][1]],{v:[k+1 for k in K] for v,K in r['cae'][m][2].items()}) for m in('S1','S2')})
    print('== distancia entre repeticiones (palabras no muy frecuentes), veces lo esperado')
    for v in 'AB':
        y=np.mean([V[v,h,None]['_25']['_dist'][1:9] for h in(0,1)],0);print(f'  {v} Voynich  ',np.round(y,2).tolist())
        for m in('S1','S2'):
            X=np.array([np.mean([D[m][m,v,h,s]['_25']['_dist'][1:9] for h in(0,1)],0) for s in range(1000,1032)]);q=np.percentile(X,[2.5,97.5],0);print(f'  {v} {m} media ',np.round(X.mean(0),2).tolist(),'| 1-2: %.1f a %.1f, %s | 3-5: %.1f a %.1f, %s'%(q[0,0],q[1,0],'DENTRO' if q[0,0]<=y[0]<=q[1,0] else 'FUERA',q[0,1],q[1,1],'DENTRO' if q[0,1]<=y[1]<=q[1,1] else 'FUERA'))
def nueve_():
    from corre22b import T,R,extra,puntos
    G=defaultdict(list);[G[a[0]].append(M) for a,M in pickle.load(open(INT+'cal28_9.pkl','rb'))];S={}
    for m,L in G.items():
        t,h,M,P=puntua24(L);_,_,p8,p9=extra(L);S[m]=np.array([sum(puntos(M,b,R)[1].values()) for b in R['B']])+p8+float(np.mean(p9));print(f'  {MODN28[m]:24} total {t:.2f} | '+' '.join(f'{x:.2f}' for x in h));print('     sin nota entera:',{k:(round(M[k[0]][k[1]],3),round(T[k[0]][k[1]],3)) for k,p in P.items() if p<1})
    d=S['S1']-S['S2'];print(f'  S1 menos S2 {d.mean():+.2f}; S1 gana en el {100*np.mean(d>1e-9):.0f} % de 200 remuestreos')
if __name__=='__main__':{'pregunta':pregunta,'claves':claves_,'nueve':nueve_}[sys.argv[1]]()
