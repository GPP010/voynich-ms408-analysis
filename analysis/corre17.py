"""Seccion 17: prueba sellada, estratos y segundo eje. Salida r61.txt"""
from escala17 import *
import pickle
MOD=('bloques','todo','A','A-G','O-S','bloques A','B','bloques B','mano1','mano2','mano3','Recetas','Balnearia','Bot2')
def nedy(w):return not w.endswith('edy')
def nol(w):return not w.endswith('ol')
def prep(kw):
    D_=Dat(**kw);Z=[D_.eje(t) for t in range(len(D_.part))];L=np.array([z[0] for z in Z]);N=np.array([z[1] for z in Z]).mean(0)[None].repeat(len(Z),0);return D_,L,N
def una(a):
    nm,kw,h,m=a;D_,L,N=prep(kw);D2,V=D_.delta(h);sg=np.sign(salto_ab(L,D2,V,D_.b,T2[h]));q=prueba17(L,N,D2,V,D_.b,m,T2[h],sg,1000,400);return nm,h,m,q
def seg(h):
    D_,L,N=prep({});D2,V=D_.delta(h);F=np.array([ejes2(D_,t) for t in range(len(L))]);return h,segunda(L,D2,V,D_.b,T2[h],F,1000)
if __name__=='__main__':
    J=[('principal',{},h,m) for h in('d_inicial','m_cierre') for m in MOD]+[('primera particion',dict(NP=1),h,'bloques') for h in('d_inicial','m_cierre')]+[('sin edy',dict(entra=nedy),'edy',m) for m in MOD[:10]]+[('sin ol',dict(entra=nol),'ol',m) for m in MOD[:10]]
    with Pool(9) as p:S=p.map_async(seg,('d_inicial','m_cierre'));Q=p.map(una,J,chunksize=2);S=dict(S.get())
    for n,h,m,q in Q:print(f"{n:18} {h:10} {m:10} n={q['n']:2} R={q['R']:+.2f} (IC90 {q['ic'][0]:+.2f} a {q['ic'][1]:+.2f}) p={q['p']:.4f} r={q['r']:+.2f} | dispersion real del eje {q['disp']:.3f}, salto A-B {q['be']:+.2f}")
    print('segundo eje, correlacion parcial y p:',S);R={(n,h,m):q for n,h,m,q in Q};d=R['principal','d_inicial','bloques'];m=R['principal','m_cierre','bloques']
    v='VARIOS EJES' if min(S['d_inicial'][1],S['m_cierre'][1])<.025 else 'CONTINUO UNICO' if d['p']<.05 and d['R']>=.5 and R['principal','d_inicial','bloques A']['R']>0 and R['principal','d_inicial','bloques B']['R']>0 and m['ic'][1]>0 else 'ESTADOS' if d['p']>=.05 and d['ic'][1]<.5 else 'SIN DECIDIR';print('\nVEREDICTO SELLADO:',v)
    D_,L,N=prep({});o={}
    for h in HB:x,V=D_.delta(h,cual=(0,1,2));o[h]=(x[0],V[0])
    pickle.dump(dict(l=L.mean(0),nv=N[0],b=D_.b,U=[{k:u[k] for k in('u','blo','fol','mano','lang','n','cua')} for u in D_.U],hab=o),open('intermedios/esc17.pkl','wb'))
    print('\nhoja, eje, d- (log-razon, todos los renglones), -m');l=L.mean(0)
    for i in np.argsort(l):print(f"  {D_.U[i]['u'][0]:3} m{D_.U[i]['mano']} {D_.b[i]:9} f{'-'.join(f[1:] for f in D_.U[i]['fol']):8} {l[i]:+.2f}±{math.sqrt(N[0,i]):.2f} d- {o['d_inicial'][0][i]:+.2f}±{1/math.sqrt(o['d_inicial'][1][i]):.2f} -m {o['m_cierre'][0][i]:+.2f}±{1/math.sqrt(o['m_cierre'][1][i]):.2f}")
