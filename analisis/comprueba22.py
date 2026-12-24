"""Intentos de tumbar la seccion 22 (posteriores al sello). Uso: enlace | cierre"""
from cierre22 import *
ic=lambda v:'(%.2f a %.2f)'%tuple(np.percentile(v,(2.5,97.5)))
def enlace():
    P=parrafos();rg=np.random.default_rng(31)
    print('1. Otros repartos de hojas, sin marcas de margen: entre renglones');E=parejas(P,True)
    for s in(1,2,3):S,_=tablas_cv(P,E,seed=s);o,B,n=mide(P,E,S,rg,nb=200,clases=['dentro','entre renglones']);print(f"   reparto {s}: {o['entre renglones']:.2f} {ic(B['entre renglones'])}, dentro {o['dentro']:.2f}")
    print('2. ¿Falta el enlace en cualquier borde? Parejas del borde DENTRO del renglon');X=defaultdict(list)
    for q,p in enumerate(P):
        for j,l in enumerate(p['L']):
            ws,sp=l['ws'],l['sep'];n=len(ws)
            for i,k in((1,'primera > segunda'),(n-1,'penultima > ultima')):
                if n>=4 and ok(ws[i-1]) and ok(ws[i]) and sp[i]=='.':X[k].append((q,ws[i-1],ws[i]))
            if j+1<len(p['L']) and ok(ws[-1]):
                m=p['L'][j+1]['ws']
                if ok(m[0]):X['entre renglones largos' if n>=6 else 'entre renglones cortos'].append((q,ws[-1],m[0]))
                if len(m)>1 and ok(m[1]):X['ultima > segunda del siguiente'].append((q,ws[-1],m[1]))
    E2={'dentro':E['dentro']};[E2.__setitem__(k,[(q,)+z for q,a,b in v for z in [dos(a,b,True)] if z]) for k,v in X.items()];S,_=tablas_cv(P,E)
    for v in('todo','A','B'):o,B,n=mide(P,E2,S,rg,lambda p:v=='todo' or p['lang']==v,nb=200,clases=list(E2));print('  ',v,' | '.join(f'{k} {o[k]:.2f} {ic(B[k])} n={n[k]}' for k in o))
    print('3. De parrafo a parrafo en la misma pagina, y comienzo sin apertura');Q=[];hoj=[]
    print('4. Con espacio dudoso el enlace es mas fuerte: ¿por ser parejas raras? Fuerza con tabla aprendida solo en espacios firmes ya; numero',n.get('dentro'))
def cierre():
    P=parrafos();O=fines(P);rg=np.random.default_rng(32);man=lambda x:'mano 1' if x[0][1]=='1' else 'otras manos'
    print('1. Por mano, entre palabras que podrian llevarla: % (casos)')
    for nom,f in(('-m',esm),('-ly,-ldy',esl)):
        for m in('mano 1','otras manos'):
            U=cubo_f([x for x in O if man(x)==m],f,True);print(f'   {nom:8} {m:12}',' | '.join(f'{k} {100*v[0]/max(v[1],1):.1f} ({v[0]:.0f}/{v[1]:.0f})' for k in POS for v in [tasa(U,k)]))
    print('2. Fin de parrafo / fin de renglon a igual largo relativo (tramos de 0,1) e igual seccion y mano')
    for nom,f in(('-m',esm),('-ly,-ldy',esl)):
        for m in('todas','mano 1','otras manos'):
            Y=[((x[0],int(min(x[4],1.2)*10)),x[1],x[2],x[3],1) for x in O if x[2] in POS[1:3] and x[4]==x[4] and m in('todas',man(x))];z=compara(cubo_f(Y,f,True),POS[2],POS[1],rg,500);n=sum(1 for y in Y if y[2]==POS[2] and CM.match(y[3]));print(f'   {nom:8} {m:12} razon {z[0]:.2f} ({z[1][0]:.2f} a {z[1][1]:.2f}) n={n}')
    print('3. ¿A que se parece la ultima palabra del parrafo? % en cada posicion, mismas secciones y manos');R={'empieza por ch-,sh-':lambda w:w[0] in 'CS','empieza por q-':lambda w:w[0]=='q','de 1 a 3 signos':lambda w:len(w)<=3,'de 5 o mas signos':lambda w:len(w)>=5,'acaba en -y':lambda w:w[-1]=='y','acaba en i*n':lambda w:w[-1]=='n','acaba en -m':esm,'acaba en -ly,-ldy':esl}
    for n,f in R.items():
        U=cubo_f(O,f,False);v=[tasa(U,POS[2])];w=defaultdict(float)
        for q,c in U.items():
            if q[0]==POS[2]:w[q[1]]+=c[1]
        def tt(k):
            S=defaultdict(lambda:np.zeros(2));[S.__setitem__(q[1],S[q[1]]+c) for q,c in U.items() if q[0]==k];z=[(w[e],S[e][0]/S[e][1]) for e in w if S[e][1]>=10];return 100*sum(a*b for a,b in z)/sum(a for a,_ in z)
        a=compara(U,POS[2],POS[0],rg,300);b=compara(U,POS[2],POS[1],rg,300);print(f'   {n:22} interior {tt(POS[0]):.1f} | fin de renglon {tt(POS[1]):.1f} | fin de parrafo {100*v[0][0]/v[0][1]:.1f} || parrafo/interior {a[0]:.2f} ({a[1][0]:.2f} a {a[1][1]:.2f}) | parrafo/renglon {b[0]:.2f} ({b[1][0]:.2f} a {b[1][1]:.2f})')
    print('4. Palabras cortas al final por largo del renglon: renglones no finales; % de 1 a 3 signos en la ultima palabra')
    for a,b in((0,.8),(.8,.95),(.95,1.05),(1.05,3)):X=[x for x in O if x[2]==POS[1] and a<=x[4]<b];print(f'   {a}-{b}: {100*np.mean([len(x[3])<=3 for x in X]):.0f} % (n={len(X)}), -m entre las que podrian {100*np.mean([esm(x[3]) for x in X if CM.match(x[3])]):.0f} %')
    print('5. Penultima linea y -m al final de pagina con el parrafo cerrado')
    X=Counter()
    for i,p in enumerate(P):
        if p['ci'] and len(p['L'])>2:
            for n,l in(('ultima',p['L'][-1]),('penultima',p['L'][-2])):
                w=l['ws'][-1]
                if ok(w) and len(l['ws'])>=3 and CM.match(w):X[n,esm(w)]+=1
    print('  ',{n:f"{100*X[n,True]/(X[n,True]+X[n,False]):.0f} % ({X[n,True]}/{X[n,True]+X[n,False]})" for n in('penultima','ultima')})
if __name__=='__main__':{'enlace':enlace,'cierre':cierre}[sys.argv[1]]()
