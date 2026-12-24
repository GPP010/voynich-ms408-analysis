"""Seccion 30, Fase 2: cruce de etiquetas visuales y texto. Sellado antes de etiquetar. Uso: cruce30.py prueba | acuerdo | cruza
Etiquetas en etiquetas30.json: {'agua':[{pagina:clase},{...}], 'escena':[...], 'ninfa':{'vestida':[{rotulo:0/1/null},{...}],'tocado':[...],'tina':[...]}}: dos pasadas de cada una. Rotulo = pagina.numero"""
from potencia30 import *
import json
N=100000
def kappa(a,b):
    k=[x for x in a if a[x] is not None and b.get(x) is not None];x=[a[i] for i in k];y=[b[i] for i in k];o=np.mean([p==q for p,q in zip(x,y)]);e=sum(x.count(c)*y.count(c) for c in set(x+y))/len(k)**2;return (o-e)/(1-e) if e<1 else 0.,len(k)
def casan(a,b):return {x:a[x] for x in a if a[x] is not None and a[x]==b.get(x)}
def binaria(e):
    """clase mas cercana a la mitad de las paginas, frente al resto. Empate: la primera por orden alfabetico"""
    c=Counter(e.values());k=min(sorted(c),key=lambda x:abs(c[x]-len(e)/2));return k,{p:int(v==k) for p,v in e.items()}
def repartos(lab,est):
    o=1
    for s in set(est):l=[a for a,b in zip(lab,est) if b==s];o*=math.comb(len(l),sum(l))
    return o
def _tro(a):K,lab,est,s,n=a;return [((Z@k)*Z).sum(1) for Z in [permuta(lab,est,np.random.default_rng(s),n)] for k in K]
def valor(U,lab,est,p,n=N,mapa=map):
    """p de una prueba con n permutaciones; y sus dos partes por separado (palabras, piezas), en desviaciones"""
    K=KS(U);R=list(mapa(_tro,[(K,lab,est,1000+i,n//20) for i in range(20)]));T=np.array([np.concatenate([[R[0][k][0]]]+[r[k][1:] for r in R]) for k in(0,1)]);s=T.std(1,keepdims=True);T=(T-T.mean(1,keepdims=True))/np.where(s>0,s,1);m=T.max(0);return float((m>=m[0]-1e-9).mean()),T[:,0].round(2).tolist()
SINED=lambda w:not('ed' in w or w.endswith('ly') or w.endswith('ldy'))
def filtra_m(P):
    """como filtra, pero con la primera y la ultima palabra del renglon"""
    import potencia30;o=[]
    for l in P:
        l2=dict(l,x='zzz.'+l['x']+'.zzz');u,_=filtra([l2]);o+=[w for w in u if w!='zzz']
    return o
def paginas(margen=0):
    L=lee();U,bi,pg,_=D['pag'];return [filtra_m([l for l in L if l['p']==p and l['t'][0]=='P']) for p in pg] if margen else U
def rotulos():
    """los mismos rotulos utiles que en la potencia, con su nombre pagina.numero"""
    g=0;o=[]
    for l in lee():
        if l['p'] in ZOD and l['t'][0]=='L':
            if l['e']=='@':g=l['c']
            w=[x for x in pal(l['x']) if '?' not in x]
            if w and 'star' not in g:o.append((l['p']+'.'+l['n'],w,l['p'],int('nner' in g),g))
    return o
def bateria(nombre,U,lab,est,gr,controles,mapa):
    p,z=valor(U,lab,est,None,mapa=mapa);q={}
    for g in dict.fromkeys(gr):
        i=[k for k,x in enumerate(gr) if x!=g];q['sin '+g]=valor([U[k] for k in i],[lab[k] for k in i],[est[k] for k in i],None,20000,mapa)[0]
    for c,(u,e) in controles.items():
        i=[k for k,x in enumerate(u) if x];q[c]=valor([u[k] for k in i],[lab[k] for k in i],[e[k] for k in i],None,20000,mapa)[0]
    ok=p<=CORTE and max(q.values())<=.05;print(f'{nombre}: p {p:.5f}; palabras {z[0]:+.2f}, piezas {z[1]:+.2f} desviaciones | clases {Counter(lab)} | {"CORRELACION VISUAL REAL" if ok else "DESCARTADA AL NIVEL MEDIDO"}');print('   ',{k:round(v,4) for k,v in q.items()},flush=True);return dict(p=p,z=z,q=q,ok=ok)
def elige(E,R):
    """rasgo de la ninfa: >=25 % en la clase menor, kappa >= 0,80 y mas variacion dentro de rueda y anillo"""
    o=[]
    for n,(a,b) in E['ninfa'].items():
        k,m=kappa(a,b);e=casan(a,b);x=[(r[2]+r[4],e[r[0]]) for r in R if r[0] in e];f=np.mean([y for _,y in x]) if x else 0;v=sum(min(c[0],c[1]) for c in [Counter(y for s,y in x if s==t) for t in {s for s,_ in x}]);print(f'ninfa, {n}: kappa {k:.2f} en {m}; {len(x)} etiquetas que casan; clase menor {min(f,1-f):.2f}; varia dentro de rueda y anillo {v}');o.append((v if k>=.8 and min(f,1-f)>=.25 else -1,n))
    return max(o)[1] if max(o)[0]>0 else None
def todo(E,mapa,solo=0):
    U,bi,pg,_=D['pag'];R=rotulos();S={};H=[]
    for n in('agua','escena'):
        k,m=kappa(*E[n]);e=casan(*E[n]);c,b=binaria(e);i=[j for j,p in enumerate(pg) if p in b];lab=[b[pg[j]] for j in i];est=['pliego '+bi[j] for j in i];r=repartos(lab,est);print(f'{n}: kappa {k:.2f}; {Counter(e.values())}; clase «{c}» frente al resto: {sum(lab)} de {len(lab)}; repartos dentro de pliego {r}');med=k>=.8 and r>=240
        if not med:print('   NO MEDIBLE, declarado antes del cruce')
        else:H.append((n,i,lab,est))
    a=elige(E,R);print('rasgo elegido:',a)
    if solo:return
    M=paginas(1)
    for n,i,lab,est in H:u=[U[j] for j in i];S[n]=bateria(n,u,lab,est,est,{'sin ed ni -ly':([[w for w in x if SINED(w)] for x in u],est),'con margenes':([M[j] for j in i],est)},mapa)
    u=[r[1] for r in R];pa=[r[2] for r in R];S['anillo']=bateria('anillo',u,[r[3] for r in R],pa,pa,{'sin ed ni -ly':([[w for w in x if SINED(w)] for x in u],pa),'igual longitud':(u,[p+('L' if sum(map(len,x))>5 else '') for p,x in zip(pa,u)])},mapa)
    if a:e=casan(*E['ninfa'][a]);q=[r for r in R if r[0] in e];u=[r[1] for r in q];es=[r[2]+r[4] for r in q];S['ninfa']=bateria('ninfa: '+a,u,[e[r[0]] for r in q],es,[r[2] for r in q],{'sin ed ni -ly':([[w for w in x if SINED(w)] for x in u],es)},mapa)
    return S
if __name__=='__main__':
    with Pool(8) as P:
        if sys.argv[1]=='prueba':
            r=np.random.default_rng(int(sys.argv[2]));U,bi,pg,_=D['pag'];R=rotulos();x={p:str(r.choice(['verde','azul','sin'])) for p in pg};y={a[0]:int(r.random()<.4) for a in R};import cruce30
            for z in R:pass
            F={'agua':[x,x],'escena':[x,x],'ninfa':{'tocado':[y,y]}};viejo=rotulos();s=revuelve([a[3] for a in viejo],[a[2] for a in viejo],r);globals()['rotulos']=lambda:[(a[0],a[1],a[2],int(b),a[4]) for a,b in zip(viejo,s)];todo(F,P.map)   # etiquetas al azar, tambien el anillo
        else:
            E=json.load(open('etiquetas30.json'));S=todo(E,P.map,sys.argv[1]=='acuerdo')
            if S:json.dump(S,open('cruce30.json','w'),indent=1)
