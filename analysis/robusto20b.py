"""Sensibilidad del duelo: tolerancias, dudosos unidos, semillas sueltas, y duelos a igual numero de parametros"""
from corre20b import *
Z=todas();NN={**NOM,**NOM19};s=open('duelo14.py').read();src=s[s.index('def puntos'):s.index('def desajuste')];F={}
for f in('.1','.2'):g={**globals()};exec(src.replace('.15*abs(d)',f+'*abs(d)'),g);F[f]=g['puntos']
t=lambda h:sum(h.values());print('total de 9 con tolerancia 0,10 | 0,15 | 0,20 | dudosos unidos || por semilla (min-max)')
for q in {**FAM,**NOM19}:
    M=med(Z[q]);_,_,p8,p9=extra(Z[q]);e=p8+np.mean(p9);S=[t(puntos(m,T,R)[1])+extra([m])[2]+np.mean(extra([m])[3]) for m in Z[q]];print(f'{NN[q]:44}',' | '.join(f'{t(x)+e:.2f}' for x in(F['.1'](M,T,R)[1],puntos(M,T,R)[1],F['.2'](M,T,R)[1],puntos(M,R['V']['union',None],R)[1])),f'|| {min(S):.2f}-{max(S):.2f}')
Sg={q:np.array([t(puntos(med(Z[q]),b,R)[1]) for b in R['B']])+extra(Z[q])[2]+np.mean(extra(Z[q])[3]) for q in {**FAM,**NOM19}};print('\nDuelos sueltos (9 pruebas, % de 200 remuestreos)')
for a,b in((('P20','-'),('N20','ita')),(('P20','-'),('N20','lat')),(('P40','-'),('N20','lat')),(('P10','-'),('N0','ita')),(('P0','-'),('N0','ita')),(('Pt','-'),('Nt','ita')),(('Pt','-'),('Vm','-')),(('Pt','-'),('P20','-'))):d=Sg[a]-Sg[b];print(f'  {NN[a]} ({npar(a)}) frente a {NN[b]} ({npar(b)}): gana {100*np.mean(d>1e-9):.0f}%, {d.mean():+.2f}')
