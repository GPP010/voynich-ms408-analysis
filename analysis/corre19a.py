"""Parte 1 sellada: ¿mismo marcador de cierre?, ¿que terminacion baja al final del renglon?"""
from marca19 import *
from multiprocessing import Pool
NB=300;Z0=zonas()
def orpar(L,rx):
    f=[bool(rx.search(l['ws'][-1])) for l in L if l['fin'] and ok(l['ws'][-1])];n=[bool(rx.search(l['ws'][-1])) for l in L if not l['fin'] and ok(l['ws'][-1])];return razon(sum(f),len(f),sum(n),len(n)),1/(1/(sum(f)+.5)+1/(sum(n)+.5)),100*np.mean(f) if f else np.nan,100*np.mean(n)
def todo_(Z):
    o={}
    for z,L in Z.items():
        C=casos(L)
        for q,rx in(('m',EM),('ly',LY)):o['c',z,q]=cierre(C,rx);o['p',z,q]=orpar(L,rx)
        o['f',z]=fuente(L)
    for q in('m','ly'):
        w=np.array([1/(1/(len(L)*o['c',z,q][1]/100+.5)+1/(8*len(L)*o['c',z,q][2]/100+.5)) for z,L in Z.items()]);o['C1',q]=float((w*[o['c',z,q][0] for z in Z]).sum()/w.sum());w=np.array([o['p',z,q][1] for z in Z]);o['C3',q]=float((w*[o['p',z,q][0] for z in Z]).sum()/w.sum())
    n=np.array([len(L) for L in Z.values()]);o['F']=(np.array([o['f',z] for z in Z])*n[:,None]).sum(0)/n.sum();return o
def b_(s):rg=np.random.default_rng(s);return todo_({z:remues(L,rg) for z,L in Z0.items()})
def reparto(f):
    """parte de lo que ganan -m y -ly que pierde cada cola"""
    g=f[IC['m']]+f[IC['ly']];return -f[:8]/g if g>0 else np.full(8,np.nan)
def R_(L):
    F=[l['ws'][-1] for l in L if ok(l['ws'][-1])];return [raiz(w) for w in F if EM.search(w)],[raiz(w) for w in F if LY.search(w)]
if __name__=='__main__':
    with Pool(8) as p:B=p.map(b_,range(NB),chunksize=5)
    o=todo_(Z0);ic=lambda f:'(%.2f a %.2f)'%tuple(np.nanpercentile([f(b) for b in B],(5,95)));ex=math.exp
    print('== C1. ¿Se concentran al cierre? razon de probabilidades cierre/interior')
    for q in('m','ly'):print(f' -{q}: conjunta {ex(o["C1",q]):.1f} {ic(lambda b:ex(b["C1",q]))} | '+' | '.join(f'{z} {o["c",z,q][1]:.1f}/{o["c",z,q][2]:.1f} % x{ex(o["c",z,q][0]):.1f} {ic(lambda b:ex(b["c",z,q][0]))}' for z in ZON))
    print('== C3. Ultimo renglon del parrafo frente a los demas');
    for q in('m','ly'):print(f' -{q}: razon conjunta {ex(o["C3",q]):.2f} {ic(lambda b:ex(b["C3",q]))} | '+' | '.join(f'{z} {o["p",z,q][2]:.1f}/{o["p",z,q][3]:.1f} %' for z in ZON))
    print('== C2. ¿Mismas raices?');rg=np.random.default_rng(1);P={z:R_(L) for z,L in Z0.items()};res={}
    for n,f in(('raiz entera (vocal incluida)',lambda x:x[1]+x[0]),('solo lo que precede a la vocal',lambda x:x[1]),('solo la vocal',lambda x:x[0])):
        r,p=conjunta([([f(x) for x in a],[f(x) for x in b]) for a,b in P.values()],rg);res[n]=dictamen(r,p);print(f' {n}: afinidad/techo {r:.2f} p={p:.3f} -> {res[n]} | '+' | '.join((lambda t:f'{z} {t[0]:.2f} p={t[1]:.3f} (n={len(a)},{len(b)})')(raices_iguales([f(x) for x in a],[f(x) for x in b],rg)) for z,(a,b) in P.items() if len(b)>=5))
    print(' vocal delante: ',' | '.join(f'{z} -m a{sum(x[0]=="a" for x in a)} o{sum(x[0]=="o" for x in a)} otra{sum(x[0]=="-" for x in a)}; -ly a{sum(x[0]=="a" for x in b)} o{sum(x[0]=="o" for x in b)} otra{sum(x[0]=="-" for x in b)}' for z,(a,b) in P.items()))
    c1={q:ex(o['C1',q])>=3 and np.percentile([ex(b['C1',q]) for b in B],5)>1.5 for q in('m','ly')};c3={q:np.percentile([b['C3',q] for b in B],95)<0 for q in('m','ly')};r=res['raiz entera (vocal incluida)'];print('VEREDICTO C1',c1,'C2',r,'C3',c3,'->','MISMO MARCADOR' if all(c1.values()) and all(c3.values()) and r=='mismas' else 'MISMA FUNCION, FORMAS DISTINTAS' if all(c1.values()) and all(c3.values()) and r=='distintas' else 'NO ES EL MISMO CIERRE' if not all(c1.values()) else 'SIN DECIDIR')
    print('\n== Regla de reescritura: a igual prefijo (hasta la ultima a/o), cambio al cierre en puntos por renglon');print('           ',' '.join(f'{c:>6}' for c in CO))
    for z in ZON+['F']:f=o['F'] if z=='F' else o['f',z];print(f' {"todo" if z=="F" else z:10s}',' '.join(f'{x:6.1f}' for x in f))
    print(' parte de lo ganado por -m y -ly que pierde cada cola (IC 90 %)');tops=[]
    for z in ZON+['F']:
        g=lambda b:reparto(b['F'] if z=='F' else b['f',z]);f=g(o);S=np.array([g(b) for b in B]);k=np.argsort(-f)[:3];n=sum(map(len,P[z])) if z!='F' else 999;print(f' {"todo" if z=="F" else z:6s} n={n}',' '.join(f'-{CO[i]} {f[i]:.2f} ({np.nanpercentile(S[:,i],5):.2f} a {np.nanpercentile(S[:,i],95):.2f})' for i in k))
        if z!='F' and n>=40:tops.append(CO[k[0]])
        if z=='F':fijo=f[k[0]]>=.5 and np.nanpercentile(S[:,k[0]],5)>.25
    print('VEREDICTO reescritura:','REGLA FIJA -'+tops[0] if fijo and len(set(tops))==1 else 'NO HAY UNA TERMINACION FIJA','| primera en cada zona con n>=40:',tops)
    print('\n== En mitad del renglon');
    for q,rx in(('m',EM),('ly',LY)):
        C=[c for L in Z0.values() for c in casos(L)];f=lambda s:(100*np.mean([bool(rx.search(c[1])) for c in s]),len(s));print(f' -{q}: penultima %.2f%% (n=%d) antepenultima %.2f%% (n=%d) resto %.2f%% (n=%d) | antes de un dibujo %.1f%% (n=%d) | antes de espacio dudoso %.1f%% (n=%d), firme %.1f%%'%(*f([c for c in C if c[4]==1]),*f([c for c in C if c[4]==2]),*f([c for c in C if c[4]>2]),*f([c for c in C if c[5]=='|']),*f([c for c in C if c[5]==',']),f([c for c in C if c[5]=='.' and c[4]])[0]))
