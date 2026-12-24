"""EXPLORATORIO: ¿coinciden piezas y habitos por hoja solo porque d- y -m tambien son piezas? Se anade a r57.txt"""
from robusto16 import *
if __name__=='__main__':
    M=Hab(O);p=M.mide(lambda x:x[0]=='P');hs=sorted({x[1] for x in O['raros'] if x[0]=='E'});dp={h:p[h]['d'] for h in HAB}
    with Pool(9) as q:SU=q.map(par,[(h,) for h in hs])
    pro=lambda m,K=HAB:sum(m[h][0]*dp[h]/m[h][1]**2 for h in K)/sum(dp[h]**2/m[h][1]**2 for h in K)
    U=[{**u,'ws':[w[1:] if w[0]=='d' and len(w)>1 else w for w in u['ws']]} for u in folios('A',('H1','P1'),'espacio',True)];m=Med(U);H_,P_,E_,L_=salto_A(m);pz={h:m.lam([i for i in E_ if m.h[i]==h],[i for i in E_ if m.h[i]!=h],P_) for h in hs};ha={x[0][0]:pro(x[1]) for x in SU};rg=np.random.default_rng(0)
    a=np.array([pz[h] for h in hs]);c=np.array([ha[h] for h in hs]);r=np.corrcoef(a,c)[0,1];z=[np.corrcoef(a,rg.permutation(c))[0,1] for _ in range(5000)];print(f"\npiezas sin d- ni extremos de renglon frente a habitos, por hoja: r={r:+.2f} p={np.mean(np.array(z)>=r):.3f}; puesto de G3 en esas piezas {1+sum(a>pz['G3'])}, en habitos {1+sum(c>ha['G3'])}");k=[i for i,h in enumerate(hs) if h!='G3'];print('  sin G3 r=%+.2f'%np.corrcoef(a[k],c[k])[0,1]);d=np.array([x[1]['d_inicial'][0] for x in SU]);print('  solo d- frente a esas piezas r=%+.2f'%np.corrcoef(a,d)[0,1])
    x=[q for q in O['d_inicial'] if q[0]=='L'];print('  L por folio, d- observado/esperado:',{f:(sum(q[4] for q in x if q[2]==f),round(sum(1/(1+math.exp(-M.f['d_inicial'](q[3]))) for q in x if q[2]==f),1),sum(q[2]==f for q in x)) for f in('f87','f90','f93','f96')})
