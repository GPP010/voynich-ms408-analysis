"""Parte 2 sellada: duelo con los dos margenes. 'ajuste N|P [i/n]' -> parametros por variedad y parte; 'final N|P [i/n]' -> 8 semillas; 'tabla' -> puntos y veredicto"""
from duelo20 import *
import corre19b as C19
from corre19b import med,extra,R,F9,T,base
G_N=[dict(pu=u,arr=a,izq='blo') for u in(.5,1.) for a in(0,1)];G_P=lambda npar,izq:[dict(pu=u,izq=izq,npar=npar) for u in(0.,.33,.67,1.)]
FAM={**{(f'N{n}',l):[{**g,'n':n} for g in G_N] for n in(0,20) for l in('lat','ita')},**{('Nt',l):[{**g,'n':None} for g in G_N] for l in('lat','ita')},**{('Nmax',l):[{**g,'n':None,'pb':1} for g in G_N] for l in('lat','ita')},('Pt','-'):G_P(None,'blo'),('P40','-'):G_P(40,'com'),('P20','-'):G_P(20,'com'),('P10','-'):G_P(10,'com'),('P0','-'):G_P(0,'com'),('Vm','-'):[dict(pu=u,izq='blo') for u in(0.,.33,.67,1.)]}
LN={'lat':'latin','ita':'recetario'};NOM={**{(f'N{n}',l):f'Naibbe, 2 margenes, {n} cambios, {LN[l]}' for n in(0,20) for l in LN},**{('Nt',l):f'Naibbe, 2 margenes, tablas a fondo, {LN[l]}' for l in LN},**{('Nmax',l):f'Naibbe a tope (+619 pesos), {LN[l]}' for l in LN},('Pt','-'):'Piezas, todos los pares, 2 margenes',('P40','-'):'Piezas, 40 pesos por bloque',('P20','-'):'Piezas, 20 pesos por bloque',('P10','-'):'Piezas, 10 pesos por bloque',('P0','-'):'Piezas, 0 pesos, 2 margenes',('Vm','-'):'Barajado + union + 2 margenes'}
NOM19={('Vb','-'):'LISTON: Voynich barajado por bloque',('Vb+','-'):'(19) Barajado + union + cierre',('Ppares','-'):'(19) Piezas, todos los pares',('Ncd','lat'):'(19) Naibbe + cierre + e+d, latin'}
gr=lambda q:'N' if q[0][0]=='N' else 'P'
def trozo(J):
    if len(sys.argv)>3:i,n=map(int,sys.argv[3].split('/'));return J[i::n],f'_{i}de{n}'
    return J,''
def junta(pre):
    import glob;o=[];[o.extend(pickle.load(open(f,'rb'))) for f in sorted(glob.glob(INT+pre+'*.pkl'))];return o
def _a(a):
    q,i,k=a;return a,todo(*[haz20(q[0][0],q[1],v,k,0,'ajuste',**FAM[q][i])[0] for v in 'AB'],0)
def desv(M,V,v):
    z=[]
    for (w,k) in R['inf']:
        if w!=v:continue
        d=V[v][k]-R['cero'][v][k];p=(M[v][k]-R['cero'][v][k])/d;z.append(1. if p!=p else 0. if k in SINTOPE and p>1 else min(abs(p-1),1))
    return float(np.mean(z))
def ajuste(g):
    J,su=trozo([(q,i,k) for q in FAM if gr(q)==g for i in range(len(FAM[q])) for k in range(3)])
    with Pool(8) as p:pickle.dump(p.map(_a,J,chunksize=1),open(INT+f'aju20{g}{su}.pkl','wb'))
def parametros():
    D_=defaultdict(dict)
    for (q,i,k),M in junta('aju20'):
        for v in 'AB':D_[q,v,k][i]=desv(M,R['V']['espacio',k],v)
    return {q:{(v,k):FAM[q][min(range(len(FAM[q])),key=lambda i:D_[q,v,k][i])] for v in 'AB' for k in range(3)} for q in FAM if (q,'A',0) in D_}
def _f(a):
    q,s,par=a;L=cruzado20(q[0][0],q[1],s,par);M=medir20(L,s);tr=set(w for v in 'AB' for l in corpus(v) for w in l['ws']);W=[w for y in L for l in y for w in l['ws']];M['_copia']=float(np.mean([w in tr for w in W]));return q,s,M
def final(g,S=range(8)):
    P=parametros();J,su=trozo([(q,s,P[q]) for s in S for q in FAM if gr(q)==g])
    with Pool(8) as p:pickle.dump(p.map(_f,J,chunksize=1),open(INT+f'fin20{g}{su}.pkl','wb'))
def npar(q):
    """numeros tomados del Voynich (sin contar la base de signos de Piezas ni las palabras del barajado)"""
    return {'N0':84,'N20':184,'Nt':84+1159,'Nmax':84+1159+619,'Pt':619+70+2,'P40':200+22+2,'P20':100+22+2,'P10':50+22+2,'P0':22+2,'Vm':72}[q[0]]
def todas():
    Z=defaultdict(list);[Z[q].append(M) for q,s,M in junta('fin20')];z=C19.junta19();Z.update({q:z[q] for q in NOM19});return Z
def tabla():
    P=parametros();print('Parametros elegidos en el ajuste');[print(f'  {NOM[q]:44}',{f'{v}{k}':tuple(x[y] for y in('pu','arr') if y in x) for (v,k),x in P[q].items()}) for q in P];Z=todas();O={};Q=[q for q in {**FAM,**NOM19} if q in Z];NN={**NOM,**NOM19};L=lambda x:ver(x)[0].upper();print(f"\n{'':44} n.par  "+'    '.join(map(str,range(1,8)))+'   suma7   8    9   total  cumple3 5 7 (de 8)  copia%')
    for q in Q:
        M=med(Z[q]);h=puntos(M,T,R)[1];ras,pl,p8,p9=extra(Z[q]);S=[puntos(x,T,R)[1] for x in Z[q]];s7=sum(h.values());O[q]=(M,h,p8,float(np.mean(p9)),ras,pl,p9);print(f'{NN[q]:44} {npar(q) if q in FAM else "":>5} ',' '.join(f'{h[k]:.2f}' for k in h),f'  {s7:.2f}  {p8:.2f} {np.mean(p9):.2f}  {s7+p8+np.mean(p9):.2f}  ',' '.join(str(sum(x[j]>=.75 for x in S)) for j in(3,5,7)),f"  {100*np.mean([m['_copia'] for m in Z[q]]):.0f}  ",''.join(L(h[k]) for k in h)+'|'+L(p8)+L(np.mean(p9)))
    K=[k for h in SUB for k in SUB[h]]
    for v in 'AB':print('\n==',v,f"{'':38}"+' '.join(f'{k:>6}' for k in K));print(f"{'VOYNICH':43}"+' '.join(f'{T[v][k]:6.2f}' for k in K));[print(f'{NN[q]:43}'+' '.join(f'{O[q][0][v][k]:6.2f}' for k in K)) for q in Q]
    print('\nPlano (piezas, palabra entera). Voynich',{c:tuple(round(x,3) for x in v) for c,v in F9['P'].items()});[print(f'  {NN[q]:44}',' | '.join('%.3f %+.4f'%O[q][5][c] for c in F9['P'])) for q in Q]
    print('\nPrueba 9 por bloque (E L H2 B2 S3)')
    for j,n in enumerate(RAS):print(' ',n,'Voynich',' '.join(f'{F9["T"][b][j]:.1f}' for b in BLO));[print(f'     {NN[q]:44}',' '.join(f'{O[q][4][b][j]:5.1f}' for b in BLO),f' {O[q][6][j]:.2f}') for q in Q]
    mV=margen_izq(corpus('A')+corpus('B'));print('\nMargen izquierdo: puntos que suben las palabras con signo / que bajan las corrientes. Voynich',' '.join('%+.0f/%+.0f'%mV[b] for b in BLO));[print(f'     {NN[q]:44}',' '.join('%+.0f/%+.0f'%tuple(np.mean([m['_mi'][b] for m in Z[q]],0)) for b in BLO)) for q in Q if '_mi' in Z[q][0]]
    BB=R['B'];Sg={q:np.array([sum(puntos(O[q][0],b,R)[1].values()) for b in BB]) for q in Q};e=lambda q:O[q][2]+O[q][3];V=('Vb','-');f=lambda d:'%.0f%% (%+.2f)'%(100*np.mean(d>1e-9),d.mean());print('\n% de 200 remuestreos en que cada modelo supera: al liston en 7 huellas | en 9 | al barajado con reglas en 7 | en 9')
    for q in Q:
        if q[0][0]!='V' or q[0]=='Vm':d=Sg[q]-Sg[V];d2=Sg[q]-Sg['Vm','-'];print(f'  {NN[q]:44}',f(d),'|',f(d+e(q)-e(V)),'|',f(d2),'|',f(d2+e(q)-e(('Vm','-'))))
    N=max((q for q in Q if q in FAM and q[0][0]=='N'),key=lambda q:sum(O[q][1].values())+e(q))
    for A in(('Pt','-'),('P40','-'),('P20','-')):d=Sg[A]-Sg[N]+e(A)-e(N);print(f'{NN[A]} frente a {NN[N]}: gana en %.0f%%, pierde en %.0f%%, diferencia %+.2f'%(100*np.mean(d>1e-9),100*np.mean(d<-1e-9),d.mean()))
    for q in Q:h=O[q][1];n=sum(x<.4 for x in h.values());print(f'  {NN[q]:44}','DESCARTADO' if min(h[1],h[2],h[4])<.4 or n>=3 else 'sigue','| falla:',[k for k in h if h[k]<.4],'| parcial:',[k for k in h if .4<=h[k]<.75],'| nuevas:',ver(O[q][2]),ver(O[q][3]))
if __name__=='__main__':
    {'ajuste':lambda:ajuste(sys.argv[2]),'final':lambda:final(sys.argv[2]),'tabla':tabla}[sys.argv[1]]()
