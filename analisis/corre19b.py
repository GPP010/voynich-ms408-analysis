"""Parte 2 sellada: duelo. 'ajuste N|P' -> parametros por parte; 'final N|P' -> 8 semillas; 'tabla' -> puntos y veredicto"""
from duelo19 import *
EN=[dict(k=k,arr=a) for k in(2,4) for a in(0,1)];EP=[dict(k=k,solo=s) for k in(0,2,4) for s in(0,1)]
FAM={**{('N0',l):[{**e,'capa':0} for e in EN] for l in('lat','ita')},**{('Nc',l):EN for l in('lat','ita')},**{('Ncd',l):[{**e,'ed':1} for e in EN] for l in('lat','ita')},('Ppares','-'):[{**e,'modo':'pares'} for e in EP],('P16','-'):[{**e,'modo':'16'} for e in EP],('Pbase','-'):[{**e,'modo':'base'} for e in EP],('Vb','-'):[dict(capa=0)],('Vb+','-'):EP}
NOM={('N0','lat'):'Naibbe enc., latin',('N0','ita'):'Naibbe enc., recetario',('Nc','lat'):'Naibbe + cierre, latin',('Nc','ita'):'Naibbe + cierre, recetario',('Ncd','lat'):'Naibbe + cierre + e+d, latin',('Ncd','ita'):'Naibbe + cierre + e+d, recetario',('Ppares','-'):'Piezas, todos los pares',('P16','-'):'Piezas, 16 terminaciones',('Pbase','-'):'Piezas sin pesos',('Vb','-'):'Voynich barajado por bloque',('Vb+','-'):'Barajado + union + cierre'}
base=lambda m:'N' if m[0]=='N' else 'P' if m[0]=='P' else 'Vb'
R=pickle.load(open(INT+'ref14.pkl','rb'));F9=pickle.load(open(INT+'ref19.pkl','rb'));T=R['V']['espacio',None]
def _a(a):
    q,i,k=a;return a,todo(*[haz19(base(q[0]),q[1],v,k,0,'ajuste',**FAM[q][i])[0] for v in 'AB'],0)
def ajuste(g):
    J=[(q,i,k) for q in FAM if q[0][0] in g and len(FAM[q])>1 for i in range(len(FAM[q])) for k in range(3)]
    with Pool(8) as p:Z=p.map(_a,J,chunksize=1)
    P={}
    for q in {z[0][0] for z in Z}:P[q]={k:FAM[q][int(np.argmin([desajuste(M,R['V']['espacio',k],R) for (x,i,kk),M in sorted(((a,M) for a,M in Z if a[0]==q and a[2]==k),key=lambda y:y[0][1])]))] for k in range(3)};print(NOM[q],P[q])
    pickle.dump(P,open(INT+f'par19{g}.pkl','wb'))
def _f(a):
    q,s,par=a;L=cruzado19(base(q[0]),q[1],s,par);M=medir19(L,s);tr=set(w for v in 'AB' for l in corpus(v) for w in l['ws']);W=[w for y in L for l in y for w in l['ws']];M['_copia']=float(np.mean([w in tr for w in W]));return q,s,M
def final(g,S=range(8)):
    P=pickle.load(open(INT+f'par19{g}.pkl','rb'));J=[(q,s,P.get(q,{k:FAM[q][0] for k in range(3)})) for s in S for q in FAM if q[0][0] in g]
    with Pool(8) as p:Z=p.map(_f,J,chunksize=1)
    pickle.dump(Z,open(INT+f'fin19{g}.pkl','wb'))
def junta19():
    Z=defaultdict(list)
    for g in('N','PV'):
        for q,s,M in pickle.load(open(INT+f'fin19{g}.pkl','rb')):Z[q].append(M)
    return Z
med=lambda Ms:media([{k:v for k,v in m.items() if k in('A','B','AB')} for m in Ms])
def extra(Ms):
    ras={b:np.nanmean([[x for x in m['_ras'].get(b,(np.nan,)*4)] for m in Ms],0) for b in BLO};pl={c:tuple(np.mean([m['_pl'][c] for m in Ms],0)) for c in F9['P']};return ras,pl,punt8(pl,F9['P']),punt9(ras,F9['T'],F9['se'])
def tabla():
    Z=junta19();O={};L=lambda x:ver(x)[0].upper();print(f"{'':36}"+'    '.join(map(str,range(1,8)))+'   suma7   8    9   total  cumple3 cumple7 (de 8)  copia%')
    for q in FAM:
        M=med(Z[q]);h=puntos(M,T,R)[1];ras,pl,p8,p9=extra(Z[q]);S=[puntos(x,T,R)[1] for x in Z[q]];s7=sum(h.values());O[q]=(M,h,p8,float(np.mean(p9)),ras,pl,p9);print(f'{NOM[q]:34}',' '.join(f'{h[k]:.2f}' for k in h),f'  {s7:.2f}  {p8:.2f} {np.mean(p9):.2f}  {s7+p8+np.mean(p9):.2f}   {sum(x[3]>=.75 for x in S)} {sum(x[7]>=.75 for x in S)}   {100*np.mean([m["_copia"] for m in Z[q]]):.0f}  ',''.join(L(h[k]) for k in h)+'|'+L(p8)+L(np.mean(p9)))
    K=[k for h in SUB for k in SUB[h]]
    for v in 'AB':
        print('\n==',v,f"{'':28}"+' '.join(f'{k:>6}' for k in K));print(f"{'VOYNICH':33}"+' '.join(f'{T[v][k]:6.2f}' for k in K));print(f"{'cero':33}"+' '.join(f"{R['cero'][v][k]:6.2f}" for k in K))
        for q in FAM:print(f'{NOM[q]:33}'+' '.join(f'{O[q][0][v][k]:6.2f}' for k in K))
    print('\nAB comun/div  Voynich %.2f/%.2f'%(T['AB']['comun'],T['AB']['div']),' | '.join(f'{NOM[q]} {O[q][0]["AB"]["comun"]:.2f}/{O[q][0]["AB"]["div"]:.2f}' for q in FAM))
    print('\nPlano (piezas, palabra entera). Voynich',{c:tuple(round(x,3) for x in v) for c,v in F9['P'].items()});[print(f'  {NOM[q]:34}',' | '.join('%.3f %+.4f'%O[q][5][c] for c in F9['P'])) for q in FAM]
    print('\nPrueba 9 por bloque (E L H2 B2 S3)')
    for j,n in enumerate(RAS):print(' ',n,'Voynich',' '.join(f'{F9["T"][b][j]:.1f}' for b in BLO));[print(f'     {NOM[q]:34}',' '.join(f'{O[q][4][b][j]:5.1f}' for b in BLO),f' {O[q][6][j]:.2f}') for q in FAM]
    g=lambda q,b:sum(puntos(O[q][0],b,R)[1].values());e=lambda q:O[q][2]+O[q][3];BB=R['B']
    print('\n% de 200 remuestreos del Voynich en que cada modelo supera al liston (7 huellas)');[print(f'  {NOM[q]:34} %.0f%% (%+.2f)'%((lambda d:(100*np.mean(d>1e-9),d.mean()))(np.array([g(q,b)-g(("Vb","-"),b) for b in BB])))) for q in FAM if q[0]!='Vb']
    N=max((q for q in FAM if q[0] in('Nc','Ncd')),key=lambda q:sum(O[q][1].values())+e(q))
    for A in(('Ppares','-'),('P16','-')):d=np.array([g(A,b)-g(N,b) for b in BB])+e(A)-e(N);print(f'{NOM[A]} frente a {NOM[N]}: gana en %.0f%%, pierde en %.0f%%, diferencia %+.2f'%(100*np.mean(d>1e-9),100*np.mean(d<-1e-9),d.mean()))
    for q in FAM:h=O[q][1];n=sum(x<.4 for x in h.values());print(f'  {NOM[q]:34}','DESCARTADO' if min(h[1],h[2],h[4])<.4 or n>=3 else 'sigue','| falla:',[k for k in h if h[k]<.4],'| nuevas:',ver(O[q][2]),ver(O[q][3]))
if __name__=='__main__':
    {'ajuste':lambda:ajuste(sys.argv[2]),'final':lambda:final(sys.argv[2]),'tabla':tabla}[sys.argv[1]]()
