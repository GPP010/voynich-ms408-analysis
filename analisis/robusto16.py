"""EXPLORATORIO, tras abrir los resultados: ¿aguanta el cambio de d-? ¿que pasa en la hoja f51/f54? Salida r57.txt"""
from habitos16 import *
import pickle
def par(c):
    m=Hab(O,c);z=m.mide(lambda x:x[0]=='E' and x[1] in c);return c,{h:(z[h]['d'],z[h]['se'],z[h]['n']) for h in HAB},omni(z)[1]
O=casos()
if __name__=='__main__':
    M=Hab(O);l=M.mide(lambda x:x[0]=='L');p=M.mide(lambda x:x[0]=='P');hs=sorted({x[1] for x in O['raros'] if x[0]=='E'})
    with Pool(9) as q:PA=q.map(par,list(itertools.combinations(hs,2)),chunksize=6);SU=q.map(par,[(h,) for h in hs])
    for h in HAB:
        z=np.array([x[1][h][0] for x in PA]);print(f"{h:10} L {l[h]['d']:+.2f} | parejas de A-G: media {z.mean():+.2f} desv {z.std():.2f} min {z.min():+.2f} max {z.max():+.2f} | parejas tan extremas o mas: {(abs(z)>=abs(l[h]['d'])).sum()} de {len(z)}")
    # d- por hoja y por raiz
    print('\nd- por hoja:',' '.join(f"{x[0][0]} {x[1]['d_inicial'][0]:+.2f}({x[1]['d_inicial'][2]})" for x in SU));f=M.lo
    for g,H_ in(('L',('O1','Q1')),('P',('O2','S1','S2')),('H2',None)):print('  ',g,{h:f"{M.mide(lambda x:x[0]==g and x[1]==h)['d_inicial']['d']:+.2f}" for h in(H_ or sorted({x[1] for x in O['d_inicial'] if x[0]==g}))})
    print('por raiz, % con d- (casos), E | L | P | Botanica B')
    C=Counter(x[3][2] for x in O['d_inicial'] if x[0] in 'EP')
    for r,_ in C.most_common(14):print('  ',r,' | '.join(f"{100*np.mean(v):.0f} ({len(v)})" if v else '-' for v in([x[4] for x in O['d_inicial'] if x[0]==g and x[3][2]==r] for g in('E','L','P','H2'))))
    # ¿sigue la misma regla de union, con otro nivel? pendiente respecto al efecto de la letra anterior en A-G
    b={c:M.f['d_inicial'](('d',c,'aiin'))-M.f['d_inicial'](('d','y','aiin')) for c in 'ylnrs'};print('\nefecto de la letra anterior en A-G (log-razon frente a y):',{k:round(v,2) for k,v in b.items()})
    for g in('E','L','P','H2','B2','S3'):
        q=[x for x in O['d_inicial'] if x[0]==g and x[3][1] in b];X=np.array([[1,b[x[3][1]],M.f['d_inicial'](x[3])-b[x[3][1]]] for x in q]);y=np.array([x[4] for x in q],float);w=np.zeros(3)
        for _ in range(30):pp=1/(1+np.exp(-X@w));H=(X*(pp*(1-pp))[:,None]).T@X+np.eye(3)*.05;w+=np.linalg.solve(H,X.T@(y-pp)-.05*w)
        print(f'   {g}: pendiente de la regla {w[1]:.2f} ± {math.sqrt(np.linalg.inv(H)[1,1]):.2f} (1 = como en A-G)')
    # correccion por contagio de piezas: renglon interior y otras dos definiciones
    for nm,sel in(('sin ultima palabra ni raices C/S',lambda x:x[3][2][0] not in 'CS'),('solo raices C/S',lambda x:x[3][2][0] in 'CS'),('raiz aiin/ain',lambda x:x[3][2] in('aiin','ain'))):
        m=Hab({**O,'d_inicial':[x for x in O['d_inicial'] if sel(x)]});print('  d-',nm,{g:'%+.2f±%.2f (%d)'%((v:=m.mide(lambda x:x[0]==g)['d_inicial'])['d'],v['se'],v['n']) for g in('L','P','H2')})
    # hoja G3
    dp={h:p[h]['d'] for h in HAB};pro=lambda m:sum(m[h][0]*dp[h]/m[h][1]**2 for h in HAB)/sum(dp[h]**2/m[h][1]**2 for h in HAB)
    U=folios('A',('H1','P1'));me=Med(U);H_,P_,E_,L_=salto_A(me);pz={h:me.lam([i for i in E_ if me.h[i]==h],[i for i in E_ if me.h[i]!=h],P_) for h in hs};ha={x[0][0]:pro(x[1]) for x in SU}
    s=lambda d:sorted(d,key=d.get,reverse=True);print('\nhojas por nota de piezas:',[(h,round(pz[h],2)) for h in s(pz)[:6]],'\nhojas por nota de habitos:',[(h,round(ha[h],2)) for h in s(ha)[:6]]);a=np.array([pz[h] for h in hs]);c=np.array([ha[h] for h in hs]);rg=np.random.default_rng(0);r=np.corrcoef(a,c)[0,1];print(f'por hojas: r={r:+.2f} p={np.mean([np.corrcoef(a,rg.permutation(c))[0,1]>=r for _ in range(5000)]):.3f}');k=[i for i,h in enumerate(hs) if h!='G3'];print('  sin G3 r=%+.2f'%np.corrcoef(a[k],c[k])[0,1])
    pz3=[x for x in PA if 'G3' in x[0]];ob=sum((np.array(sorted(ha.values()))>=ha['G3']))
    dG=lambda A,B:dist(me.d2(A,B));g3=[i for i in E_ if me.h[i]=='G3'];rs=[i for i in E_ if me.h[i]!='G3'];print('distancia de f51/f54 en piezas: a A-G %.2f, a O+Q %.2f, a Farmaceutica %.2f'%(dist(me.G[np.ix_(g3,g3)].mean()+me.pi(rs,rs)-2*me.pi(g3,rs)),dist(me.G[np.ix_(g3,g3)].mean()+me.pi(L_,L_)-2*me.pi(g3,L_)),dist(me.G[np.ix_(g3,g3)].mean()+me.pi(P_,P_)-2*me.pi(g3,P_))))
    for h in('A2','A3','G3','D1'):print('  hoja',h,{k:f'{v[0]:+.2f}±{v[1]:.2f}' for k,v in [x for x in SU if x[0]==(h,)][0][1].items()})
    # eje A-B en los habitos
    r2=M.mide(lambda x:x[0]=='H2')
    for nm,m in(('L',l),('P',p)):t=sum(m[h]['d']*r2[h]['d']/m[h]['se']**2 for h in HAB)/sum(r2[h]['d']**2/m[h]['se']**2 for h in HAB);t2=1/math.sqrt(sum(r2[h]['d']**2/m[h]['se']**2 for h in HAB));print(f'  eje A-G (0) -> Botanica B (1) en habitos: {nm} {t:.2f} ± {t2:.2f}')
