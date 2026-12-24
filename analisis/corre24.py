"""Seccion 24, medidas selladas. Uso: corre24.py modelo PARTE(0-4) | tabla | desempate"""
import sys
ND,NS=10,5      # repartos de hojas nuevos, textos por reparto
def variantes():
    return {'antes':('P',dict(a=0,b=0,c=0,d=0,mar=0)),'abcd':('P',{}),'abd':('P',dict(c=0)),'abc':('P',dict(d=0)),'baraj':('V',dict(c=0))}
NOM24={'antes':'Piezas, seccion 22 (clase de comienzo, sin reglas nuevas)','abcd':'PRINCIPAL: a + b + c + uniones compartidas','abd':'sin c','abc':'solo a + b + c','baraj':'Palabras reales barajadas, a + b + uniones'}
def modelo(k):
    from modelo24 import mide24,INT,pickle
    from multiprocessing import Pool
    C=variantes();J=[(n,(d,s,*C[n])) for d in range(1+2*k,3+2*k) for n in C for s in range(NS)]
    with Pool(4) as p:X=p.map(mide24,[j[1] for j in J],chunksize=1)
    pickle.dump([(n,a[0],a[1],M) for (n,a),M in zip(J,X)],open(INT+f'fin24_{k}.pkl','wb'))
def tabla():
    from modelo24 import puntua24,INT,pickle,np,defaultdict,T,R,puntos
    G=defaultdict(list)
    for k in range(ND//2):
        for n,d,s,M in pickle.load(open(INT+f'fin24_{k}.pkl','rb')):G[n,d].append(M)
    O={q:puntua24(L) for q,L in G.items()};C=list(variantes());Dd=range(1,ND+1);H_=['1','2','3','4','5','6','7','8','9'];res={}
    print('Media de',ND,'repartos nuevos,',NS,'textos cada uno. Pruebas 1 a 9 | total (minimo a maximo) | repartos con 8,9 o mas')
    for n in C:
        t=np.array([O[n,d][0] for d in Dd]);h=np.array([O[n,d][1] for d in Dd]);res[n]=(t,h);print(f'  {NOM24[n]:58}',' '.join(f'{x:.2f}' for x in h.mean(0)),f'| {t.mean():.2f} ({t.min():.2f} a {t.max():.2f}) | {(t>=8.9).sum()} | cumplidas en 8+ repartos:',[H_[i] for i in range(9) if (h[:,i]>=.99).sum()>=8])
        print('      ',' '.join(f'{v}.{k} {np.mean([O[n,d][2][v][k] for d in Dd]):.3f}/{T[v][k]:.3f} ({sum(O[n,d][3][v,k]>=1 for d in Dd)}/10)' for v,k in(('A','ini'),('B','ini'),('B','uni'),('A','ren'),('B','ren'),('A','rho'),('B','rho'),('A','rig'),('B','rig'))),'totales',t.round(2))
    def gana(a,b):
        t=res[a][0]-res[b][0];z=[np.mean([sum(puntos(O[a,d][2],r,R)[1].values())-sum(puntos(O[b,d][2],r,R)[1].values())+sum(O[a,d][1][7:])-sum(O[b,d][1][7:])>1e-9 for r in R['B']]) for d in Dd];return t.mean(),int((t>1e-9).sum()),float(np.mean(z))
    for a,b in(('abcd','antes'),('abd','antes'),('abc','antes'),('abcd','abd'),('abcd','abc'),('abcd','baraj')):g=gana(a,b);print(f'  {a} - {b}: {g[0]:+.2f}, mejor en {g[1]} de {ND} repartos, gana en el {100*g[2]:.0f} % de los remuestreos del Voynich')
    g=gana('abcd','antes');t,h=res['abcd'];print('VEREDICTO:','MEJORA FIRME' if g[1]>=9 and g[2]>=.95 else 'MEJORA SIN FIRMEZA' if g[0]>0 else 'NO MEJORA','|','9 DE 9 EN LA PRACTICA' if (t>=8.9).sum()>=8 else 'QUEDA HUECO EN LAS PRUEBAS '+', '.join(H_[i] for i in range(9) if (h[:,i]>=.99).sum()<8),'|','ESTABLE' if t.max()-t.min()<=.5 else 'INESTABLE ENTRE REPARTOS');pickle.dump(res,open(INT+'tab24.pkl','wb'))
def desempate():
    from prensa24 import base24,senales,previsto,contraste,regla24,pend24,trueques,habito_dentro,tramo,analiza,medias,np,pickle
    Z,J=base24();rg=np.random.default_rng(2424);G={}
    def caso(n,s,cols=range(7),nb=1000):
        o,u,R2,c=previsto(s,senales(s,J),cols);bo=pend24(trueques(s,u,rg),sorted({q['p'] for q in s}))[1];r=contraste(s,o,rg,nb);v,L,(l,h),e=regla24(*r,bo);print(f'  {n:34} n {len(s)} corr {c:.2f} | pendiente con el hueco previsto {r[0][1]:.2f} ({l:.2f} a {h:.2f}), error {e:.2f} | con el hueco propio {bo:.2f} | razon distancia/habito {L:.2f} -> {v}',flush=True);return o,u
    s=[q for q in Z if not q['dud']];print('== contraste sellado');o,u=caso('TODO (decide)',s);print('== solo informan');caso('B',[q for q in s if q['v']=='B']);caso('A',[q for q in s if q['v']=='A']);caso('sin el sitio en el renglon',s,range(5));caso('solo huecos dentro de palabra',s,[0]);caso('solo renglon (sin vecinos ni sitio)',s,[0,1,2]);caso('con dudosos',Z)
    y=np.array([q['y'] for q in s]);t=tramo(o,[q['p'] for q in s],3);m=medias(o,t,3);f,B=analiza(s,t,m-o.mean(),rg,400);print('== lectura directa: sitios apretados, medios, holgados');print('  hueco real',medias(y,t,3).round(2),'| fuerza',' | '.join(f'{f[i]:.2f} ({np.percentile(B[:,i],2.5):.2f} a {np.percentile(B[:,i],97.5):.2f})' for i in range(3)),'| holgado - apretado %.2f (%.2f a %.2f)'%(f[2]-f[0],*np.percentile(B[:,2]-B[:,0],(2.5,97.5))))
    S=np.array([q['S'].get((q['a'],q['b']),0.) for q in s]);print('  % de parejas preferidas, neutras, evitadas:',[[round(100*np.mean(g(S[t==k])),1) for g in(lambda x:x>.3,lambda x:abs(x)<=.3,lambda x:x<-.3)] for k in range(3)])
    print('  misma pareja: hueco medio apretado/medio/holgado y % de las palabras de ese final');
    for v,a,b in(('B','y','q'),('B','y','o'),('B','y','C'),('B','y','l'),('B','n','C'),('B','n','o'),('B','l','C'),('B','r','a')):
        I=[i for i,q in enumerate(s) if q['v']==v and q['a']==a];x=[[i for i in I if t[i]==k] for k in range(3)];z=[[i for i in w if s[i]['b']==b] for w in x];print(f'   {v} {a}|{b}',[f'{y[c].mean():.2f}' if c else '-' for c in z],[f'{100*len(c)/len(w):.0f} % ({len(c)})' for c,w in zip(z,x)])
    c=habito_dentro(J,rg);print('== dentro de palabra: cambio del hueco por unidad de preferencia de la pareja %.3f (%.3f a %.3f), %d huecos, %d parejas | entre palabras (seccion 23) -0.072'%(c[0],*c[1],c[2],c[3]));pickle.dump((f,B,medias(y,t,3)),open('intermedios/des24.pkl','wb'))
if __name__=='__main__':{'modelo':lambda:modelo(int(sys.argv[2])),'tabla':tabla,'desempate':desempate}[sys.argv[1]]()
