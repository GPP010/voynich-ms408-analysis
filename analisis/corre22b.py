"""Parte 3 sellada. 'ajuste' | 'final [lam]' | 'tabla'"""
import duelo22
from duelo22 import *
from corre20b import med,extra,R,T
from corre21b import junta21
CTR=('qo+galaza','o+galaza')
def ajuste():
    J=[(n,v,k,s) for n in FAM22 for v in 'AB' for k in range(3) for s in REJ]
    with Pool(8) as p:pickle.dump(p.map(duelo22._aj,J,chunksize=1),open(INT+'aju22.pkl','wb'))
def elige():
    D_=defaultdict(dict)
    for (n,v,k,s),M in pickle.load(open(INT+'aju22.pkl','rb')):D_[n][v,k,s]=desv(M,R['V']['espacio',k],v)
    return {n:{(v,k):min(REJ,key=lambda s:d[v,k,s]) for v in 'AB' for k in range(3)} for n,d in D_.items()}
def final(lam):
    P=elige();J=[(n,s,P[n],lam) for s in range(8) for n in FAM22]
    with Pool(8) as p:pickle.dump((lam,p.map(duelo22._fi,J,chunksize=1)),open(INT+'fin22.pkl','wb'))
def motivos(p,V):
    """qo- y o- ante galaza en B: signo correcto y entre la mitad y vez y media del Voynich"""
    return all(.5<=p[1][KF.index(k)]/V[1][KF.index(k)]<=1.5 for k in CTR)
def tabla():
    lam,Z0=pickle.load(open(INT+'fin22.pkl','rb'));Z=defaultdict(list);[Z[n].append(M) for n,s,M in Z0];Z21=junta21();VP=perfil22(corpus('A')+corpus('B'));print('fuerza entre renglones usada',lam,'| fuerza dentro elegida',{n:list(x.values()) for n,x in elige().items()});N={**{q:Z21[q] for q in(('Pt','-',0),('Pt','-',2),('Vm','-',2),('Nt','ita',1))},**Z};NN={('Pt','-',0):'(20) Piezas',('Pt','-',2):'(21) Piezas, regla doble',('Vm','-',2):'(21) Barajado, regla doble',('Nt','ita',1):'(21) Naibbe, todas las tablas',**NOM22};O={};Su=lambda h:sum(h.values())
    print(f"{'':54}"+'    '.join(map(str,range(1,8)))+'    8    9   total | uni B (%.2f), ini A (%.2f), ini B (%.2f), [uni A %.2f no puntua], ren A (%.3f) | semillas con huella 3 >= 0,75 | perfil B: qo+g %.1f o+g %.1f, correlacion A B'%(T['B']['uni'],T['A']['ini'],T['B']['ini'],T['A']['uni'],T['A']['ren'],*[VP[1][KF.index(k)] for k in CTR]))
    for q,L in N.items():
        M=med(L);h=puntos(M,T,R)[1];_,_,p8,p9=extra(L);O[q]=(M,h,p8+float(np.mean(p9)));s3=sum(puntos(x,T,R)[1][3]>=.75 for x in L);pf=np.mean([x['_perfil'] for x in L],0) if '_perfil' in L[0] else None;t3='' if pf is None else f"{pf[1][KF.index(CTR[0])]:+.1f} {pf[1][KF.index(CTR[1])]:+.1f}, {np.corrcoef(pf[0],VP[0])[0,1]:.2f} {np.corrcoef(pf[1],VP[1])[0,1]:.2f} motivos {'SI' if motivos(pf,VP) else 'NO'}";print(f'{NN[q]:52}',' '.join(f'{h[k]:.2f}' for k in h),f'{p8:.2f} {np.mean(p9):.2f}  {Su(h)+O[q][2]:.2f} | {M["B"]["uni"]:.3f} {M["A"]["ini"]:.3f} {M["B"]["ini"]:.3f} [{M["A"]["uni"]:.3f}] {M["A"]["ren"]:.3f} | {s3} | {t3}',('HUELLA 3 '+('CERRADA' if h[3]>=.99 and s3>=6 and motivos(pf,VP) else 'CERRADA EN NUMERO, NO EN MOTIVOS' if h[3]>=.99 and s3>=6 else 'ABIERTA')) if pf is not None else '')
    Sg={q:np.array([Su(puntos(O[q][0],b,R)[1]) for b in R['B']])+O[q][2] for q in N};f=lambda a,b:'%.0f%% (%+.2f)'%(100*np.mean(Sg[a]-Sg[b]>1e-9),(Sg[a]-Sg[b]).mean());print('% de 200 remuestreos en que gana, 9 pruebas: frente a la version de la 21 | al barajado con lo mismo | a la Naibbe con todas las tablas')
    for n in FAM22:b=('Vm','-',2) if n[0]=='V' else ('Pt','-',2);print(f'  {NOM22[n]:52}',f(n,b),'|',f(n,'V libre' if 'libre' in n else 'V cons'),'|',f(n,('Nt','ita',1)))
    print('\nPerfil de comienzo en B (puntos frente al interior): clase, Voynich, y cada modelo',list(Z));P_={n:np.mean([x['_perfil'] for x in L],0) for n,L in Z.items()};[print(f'  {KF[i]:11} {VP[1][i]:+5.1f} |',' '.join(f'{p[1][i]:+5.1f}' for p in P_.values()),f'|| A {VP[0][i]:+5.1f} |',' '.join(f'{p[0][i]:+5.1f}' for p in P_.values())) for i in np.argsort(-np.abs(VP[1]))[:18]];pickle.dump((VP,P_,{q:(O[q][1],extra(L)[2],float(np.mean(extra(L)[3]))) for q,L in N.items()}),open(INT+'tab22.pkl','wb'))
if __name__=='__main__':{'ajuste':ajuste,'final':lambda:final(float(sys.argv[2])),'tabla':tabla}[sys.argv[1]]()
