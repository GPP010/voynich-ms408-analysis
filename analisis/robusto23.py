"""Seccion 23, posterior al sello: mas intentos de tumbar la caida. Uso: robusto23.py azar|vara|pareja"""
import sys
from hueco23 import *
from multiprocessing import Pool
def ic(x):return '(%.2f a %.2f)'%tuple(np.percentile(x,(2.5,97.5)))
def une(Z,H,t,K):return sum(H.values())
def fz(Y,u,rg):
    t=tramo(u,[q['p'] for q in Y],4);m=medias(u,t);T_=sum(hist(Y,t,4,rg).values());l=recta(T_,m-u.mean());return np.r_[[fuerza(cd,T_[k]) for k in range(4)],l]
_s=None
def ini():
    global _s;_s=[q for q in espacios() if not q['dud']]
def permuta(s):
    rg=np.random.default_rng(s);u=aditivo(_s,np.array([q['y'] for q in _s]),[FO_,IZ,DE]);p=np.array([q['p'] for q in _s])
    if s:
        u=u.copy()
        for f in set(p):i=np.where(p==f)[0];u[i]=u[rg.permutation(i)]
    return fz(_s,u,rg)
def corta(n,Y,rg,u=None):
    y=np.array([q['y'] for q in Y]);u=aditivo(Y,y,[FO_,IZ,DE]) if u is None else u;t=tramo(u,[q['p'] for q in Y],4);m=medias(u,t);o,B=analiza(Y,t,m-u.mean(),rg,200);print(f'  {n:<44} n {len(Y)}',' | '.join(f'{o[i]:.2f} {ic(B[:,i])}' for i in range(4)),f'| pend {o[-1]:.2f} {ic(B[:,-1])} | muy ancho/estrecho {caida(o,m)[0]:.2f} {ic(caida(B,m))}',flush=True)
if __name__=='__main__':
    c=sys.argv[1]
    if c=='azar':
        with Pool(4,initializer=ini) as p:X=np.array(p.map(permuta,range(501)))
        n=X[1:];print('== anchos barajados dentro de cada folio, 500 veces');print('  real',X[0].round(2),'| barajado, media',n.mean(0).round(2),'| pendiente barajada de %.2f a %.2f'%(n[:,-1].min(),n[:,-1].max()),'| p =',(1+(n[:,-1]<=X[0,-1]).sum())/501,'| p del tramo muy ancho',(1+(n[:,3]<=X[0,3]).sum())/501);sys.exit()
    ini();s=_s;rg=np.random.default_rng(77)
    if c=='vara':
        print('== otra forma de medir el hueco, y limites')
        R=pickle.load(open('intermedios/alta.pkl','rb'))+pickle.load(open('intermedios/l2/alta.pkl','rb'));K=[q for q in R if q['Dnuc']==q['Dnuc'] and ok(q['ant']) and ok(q['w']) and q['e']!=2]
        assert len(K)==len(s) and all(a['w']==b['w'] and a['p']==b['p'] for a,b in zip(K,s))
        for k in('Dmin','Dtot','euc'):
            Y=[dict(q,y=min(r[k],3.)) for q,r in zip(s,K) if isinstance(r[k],float) and r[k]==r[k]];corta('medida '+k,Y,rg)
        corta('sin huecos de mas de 2,5',[q for q in s if q['y']<2.5],rg);corta('sin huecos de mas de 2',[q for q in s if q['y']<2],rg)
        TX=('f58','f66','f76','f103','f104','f105','f108','f111','f113');corta('solo folios de texto sin dibujos en medio',[q for q in s if q['p'].startswith(TX)],rg);corta('sin palabras de un signo',[q for q in s if min(len(q['x']),len(q['w']))>1],rg)
    else:
        y=np.array([q['y'] for q in s]);u=aditivo(s,y,[FO_,IZ,DE]);t=tramo(u,[q['p'] for q in s],4);N=dict(C='ch',S='sh',K='ckh',T='cth')
        print('== parejas tras -y, espacios seguros: n, ancho bruto, ancho limpio (sin folio ni letras), tabla del enlace, reparto por tramo limpio (%)')
        for v in 'BA':
            for b in ['q','k','l','o','C','S','d','a','t','r','s','p','y']:
                I=[i for i,q in enumerate(s) if q['v']==v and q['a']=='y' and q['b']==b]
                if len(I)<15:continue
                print(f"  {v} y|{N.get(b,b):<3} n {len(I):>4} bruto {y[I].mean():.2f} limpio {u[I].mean():+.2f} enlace {np.mean([s[i]['S'].get(('y',b),0) for i in I]):+.2f} reparto {(100*np.bincount(t[I],minlength=4)/len(I)).round()}")
        print('== % de qo- por tramo limpio (estrecho a muy ancho)')
        for v in 'BA':
            for n,f in(('tras -y',lambda a:a=='y'),('tras l,r,n,m',lambda a:a in 'lrnm')):print('  ',v,n,[f"{100*np.mean([s[i]['w'][:2]=='qo' for i in I]):.1f} ({len(I)})" for I in ([i for i,q in enumerate(s) if q['v']==v and f(q['a']) and t[i]==k] for k in range(4))])
        # quitar tambien el ancho propio de cada pareja, aprendido en OTROS pliegos
        h=np.array([q['h'] for q in s]);g=defaultdict(list);[g[PA(q)].append(i) for i,q in enumerate(s)]
        for enc in(4,40):
            pe=np.zeros(len(s))
            for I in g.values():
                I=np.array(I)
                for x in set(h[I]):o=I[h[I]!=x];pe[I[h[I]==x]]=u[o].sum()/(len(o)+enc)
            corta(f'sin el ancho propio de la pareja (enc. {enc})',s,rg,u-pe)
        Z=espacios();o,B,n,m=dudoso(Z,rg,2000);d=B[:,0]-B[:,1];print('  dudoso - seguro, 2000 remuestreos: %.3f (%.3f a %.3f), p de una cola %.3f'%(o[0]-o[1],*np.percentile(d,(2.5,97.5)),np.mean(d<=0)))
