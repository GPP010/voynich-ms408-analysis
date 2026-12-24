"""Seccion 23, posterior al sello: intentos de tumbar la caida y pistas sobre la causa. Uso: explora23.py 1|2|3"""
import sys
from hueco23 import *
def ic(x):return '(%.2f a %.2f)'%tuple(np.percentile(x,(2.5,97.5)))
Z=espacios();s=[q for q in Z if not q['dud']];rg=np.random.default_rng(230+int(sys.argv[1]))
def corta(n,Y,K=NT,claves=(FO_,IZ,DE)):
    y=np.array([q['y'] for q in Y]);u=aditivo(Y,y,claves);t=tramo(u,[q['p'] for q in Y],K);m=medias(u,t,K);o,B=analiza(Y,t,m-u.mean(),rg,200);print(f'  {n:<34} n {len(Y)}',' | '.join(f'{o[i]:.2f} {ic(B[:,i])}' for i in range(K)),f'| pend {o[-1]:.2f} {ic(B[:,-1])}| ancho',medias(y,t,K).round(2),flush=True)
if sys.argv[1]=='1':
    print('== forma fina y robustez');corta('ocho tramos',s,8);corta('sin q-',[q for q in s if q['b']!='q']);corta('sin y| ante',[q for q in s if q['a']!='y']);corta('tras y,n,r,l',[q for q in s if q['a'] in 'y'or q['a'] in 'nrl'])
    F=defaultdict(list);[F[q['n']].append(q) for q in s];ce=[q for L in F.values() for q in L[1:-1]];corta('sin 1.o ni ultimo hueco del renglon',ce)
    for p,v in (('f111r',''),('f76',''),('f58','')):corta('sin '+p,[q for q in s if not q['p'].startswith(p)])
elif sys.argv[1]=='2':
    print('== causa: ¿pareja estrecha o distancia?')
    # a) solo el ancho propio de cada pareja (media de la pareja en otros folios), sin usar el hueco juzgado
    y=np.array([q['y'] for q in s]);r=aditivo(s,y,[FO_,IZ,DE],1e-3);g=defaultdict(list);[g[PA(q)].append(i) for i,q in enumerate(s)];h=np.array([q['h'] for q in s]);pe=np.zeros(len(s))
    for I in g.values():
        I=np.array(I)
        for i in I:o=I[h[I]!=h[i]];pe[i]=r[o].sum()/(len(o)+4)
    c=r-pe;S=np.array([q['S'].get((q['a'],q['b']),0.) for q in s]);print('  varianza del ancho limpio',r.var().round(4),'| la que explica la pareja en otros pliegos',np.cov(pe,r)[0,1].round(4),'| corr de S con el ancho propio de la pareja',np.corrcoef(S,pe)[0,1].round(2))
    for lo,hi,n in((1,20,'parejas con menos de 20 casos'),(20,100,'de 20 a 99'),(100,9999,'100 o mas')):
        I=[i for i,q in enumerate(s) if lo<=len(g[PA(q)])<hi];print('   ',n,'casos',len(I),'ancho limpio medio de las muy preferidas (S>.3) %.3f, neutras %.3f, evitadas (S<-.3) %.3f'%tuple(r[[i for i in I if f(S[i])]].mean() for f in(lambda x:x>.3,lambda x:abs(x)<=.3,lambda x:x<-.3)))
    # b) folios sueltos frente a apretados
    fo=sorted({q['p'] for q in s});w=aditivo(s,y,[IZ,DE,(lambda q:0)],1e-3);X=[]
    for f in fo:
        Y=[q for q in s if q['p']==f];H=hist(Y,np.zeros(len(Y),int),1,rg);T_=sum(H.values())[0];X.append((f,len(Y),w[[q['p']==f for q in s]].mean(),fuerza(cd,T_)))
    print('  por folio (ancho medio ajustado, fuerza):',[(a,n,round(b,2),round(c_,2)) for a,n,b,c_ in X]);a=np.array([[b,c_,n] for _,n,b,c_ in X]);co=lambda a:np.polyfit(a[:,0],a[:,1],1,w=np.sqrt(a[:,2]))[0];print('  pendiente entre folios %.2f'%co(a),ic([co(a[rg.integers(0,len(a),len(a))]) for _ in range(1000)]))
    # c) margen de precision de la soltura, renglon + folio juntos por variedad
    from calibra23 import inventa
else:
    print('== ¿un hueco muy ancho se parece a un comienzo o final de renglon? (la primera letra queda igualada; se mira la segunda)')
    for v in 'BA':
        Y=[q for q in s if q['v']==v];y=np.array([q['y'] for q in Y]);u=aditivo(Y,y,[FO_,IZ,DE]);t=tramo(u,[q['p'] for q in Y],4)
        def pct(f,g):
            A=[[f(q) for q,k in zip(Y,t) if k==i and g(q)] for i in range(4)];return [f'{100*np.mean(a):.0f} %({len(a)})' if a else '-' for a in A]
        print(' ',v,'d,y,s,t + ch,sh',pct(lambda q:q['w'][1:2]!='' and q['w'][1] in 'CS',lambda q:q['b'] in 'dyst'),'| s,d + a',pct(lambda q:q['w'][1:2]=='a',lambda q:q['b'] in 'ds'),'| -ly,-ldy entre las en y',pct(lambda q:bool(LY.search(q['x'])),lambda q:q['a']=='y'),'| palabra corta detras (1-3 signos)',pct(lambda q:len(q['w'])<=3,lambda q:1),'| corta delante',pct(lambda q:len(q['x'])<=3,lambda q:1))
    print('  misma palabra a los dos lados o casi (parecido):',end=' ')
    y=np.array([q['y'] for q in s]);t=tramo(aditivo(s,y,[FO_,IZ,DE]),[q['p'] for q in s],4);print([round(np.mean([ed1(q['x'],q['w']) for q,k in zip(s,t) if k==i]),3) for i in range(4)])
    print('== dibujos medidos en los 20 folios: ancho en anchos de signo');g=[]
    for a in('','l2/'):
        R=pickle.load(open('intermedios/'+a+'hu.pkl','rb'));d=defaultdict(list);W=R[3]
        for u in R[0]:d[u['p'],u['n']].append(u)
        for L in d.values():L.sort(key=lambda u:u['tr']);g+=[((b['x0']+b['seg'][0][0])-(a_['x0']+a_['seg'][-1][1]))/W for a_,b in zip(L,L[1:])]
    print('  n',len(g),'cuartiles',np.percentile(g,(5,25,50,75,95)).round(1))
