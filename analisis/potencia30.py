"""Seccion 30, Fase 1: potencia de cada comparacion. NO cruza ninguna etiqueta real con el texto: las etiquetas se barajan antes y el efecto se inyecta.
Uso: potencia30.py cuenta | potencia | latin
Medida comun: T = suma de z_i z_j K_ij (i distinto de j); K = parecido de dos unidades (pagina o rotulo) tras quitar lo esperado por frecuencia. Dos K: palabras enteras y piezas. Se toma la mayor de las dos, tipificada con las mismas permutaciones, asi que cada rasgo cuenta como UNA prueba."""
import os
for _v in('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS'):os.environ[_v]='1'
import sys,re,math,itertools,zlib,numpy as np
from multiprocessing import Pool
from collections import Counter,defaultdict
from inventario30 import *
NP=999;NS=200
def filtra(P):
    """renglones de parrafo -> palabras utiles: sin las que tocan un dibujo, sin las de un espacio dudoso, sin primera ni ultima del renglon, sin signos ilegibles. En el primer renglon de parrafo p,f pasan a t,k"""
    o=[];c=Counter()
    for l in P:
        x=re.sub(r'<(?!->|~>)[^>]*>','',l['x']);tr=re.split(r'<->|<~>',x);n=len(tr);lin=[]
        for k,s in enumerate(tr):
            w=[];t=[a for a in s.split('.') if a.strip()]
            for i,a in enumerate(t):
                for b in a.split(','):
                    y=pal(b);y=y[0] if len(y)==1 else ''
                    if y:w.append([y,',' in a,(k>0 and i==0) or (k<n-1 and i==len(t)-1)])
            lin+=w
        for i,(y,d,co) in enumerate(lin):
            c['todas']+=1
            if '?' in y:c['ilegible']+=1
            elif co:c['junto a dibujo']+=1
            elif d:c['espacio dudoso']+=1
            elif i in(0,len(lin)-1):c['margen']+=1
            else:
                if '<%>' in l['x']:y=y.translate(str.maketrans('pfPF','tkTK'))
                o.append(y);c['utiles']+=1
    return o,c
def piezas(w):g=[a for a in w if a in 'tkpfTKPF'];return ['i'+w[:2],'f'+w[-2:],'h'+(g[0] if g else '-'),'m'+w[0]+w[-1]]
def nucleo(U,f):
    """U: lista de listas de palabras. Residuo de frecuencia; producto entre unidades, diagonal a 0"""
    ix={};a=[];b=[]
    for i,u in enumerate(U):
        for w in u:
            for q in f(w):a.append(i);b.append(ix.setdefault(q,len(ix)))
    M=np.zeros((len(U),len(ix)));np.add.at(M,(a,b),1);e=M.sum(1,keepdims=True)*M.sum(0)/max(M.sum(),1);R=(M-e)/np.sqrt(e+1e-9);K=R@R.T;np.fill_diagonal(K,0);return K
KS=lambda U:[nucleo(U,lambda w:[w]),nucleo(U,piezas)]
def permuta(lab,est,r,n):
    """n permutaciones de las etiquetas dentro de cada estrato, centradas; la primera es la original"""
    Z=np.repeat(np.asarray(lab,float)[None],n+1,0)
    for s in set(est):
        i=np.flatnonzero(np.asarray(est)==s);k=np.argsort(r.random((n,len(i))),1);Z[1:,i]=np.asarray(lab,float)[i][k];Z[:,i]-=Z[0,i].mean()
    return Z
CORTE=.05/4
def regla30(K,Z,gr):
    """regla completa: p <= 0,0125 y, al quitar cada grupo (pliego o mes), p <= 0,05. Devuelve 1 o 0"""
    if prueba(K,Z)>CORTE:return 0
    gr=np.asarray(gr)
    for g in dict.fromkeys(gr.tolist()):
        i=np.flatnonzero(gr!=g);z=Z[:,i]
        if prueba([k[np.ix_(i,i)] for k in K],z)>.05:return 0
    return 1
def prueba(K,Z):
    T=np.array([((Z@k)*Z).sum(1) for k in K]);T=(T-T.mean(1,keepdims=True))/(T.std(1,keepdims=True)+1e-9);m=T.max(0);return (m>=m[0]-1e-9).mean()
def inyecta(U,lab,q,modo,r,voc):
    """una parte q de las palabras pasa a depender de la clase. 'palabras': 25 palabras propias de cada clase; 'familias': la mitad de los comienzos para cada clase"""
    W=list(voc);p=np.array([voc[w] for w in W],float)
    if modo=='palabras':
        c=np.flatnonzero(p>1) if (p>1).sum()>=50 else np.arange(len(W));s=r.choice(c,50,replace=False);S=[s[:25],s[25:]]
    else:
        h=sorted({w[:2] for w in W});m=dict(zip(h,r.random(len(h))<.5));k=np.array([m[w[:2]] for w in W]);S=[np.flatnonzero(k),np.flatnonzero(~k)]
    o=[]
    for u,l in zip(U,lab):
        s=S[int(l)];x=r.choice(s,len(u),p=p[s]/p[s].sum());y=r.random(len(u))<q;o.append([W[x[i]] if y[i] else w for i,w in enumerate(u)])
    return o
def datos():
    L=lee();o={};pg=[p for p in dict.fromkeys(l['p'] for l in L if bal(l['p'])) if p!='f76r'];B=dict(re.findall(r'<(f\w+)>\s+<![^>]*\$B=(\w)',open('../datos/ZL3b-n.txt',encoding='latin-1').read()));c=Counter();U=[]
    for p in pg:u,k=filtra([l for l in L if l['p']==p and l['t'][0]=='P']);U.append(u);c+=k
    o['pag']=(U,[B[p] for p in pg],pg,c);q=[l for l in L if bal(l['p']) and l['t'] in('Ln','Lt')];q=[(l,[w for w in pal(l['x']) if '?' not in w]) for l in q];q=[x for x in q if x[1]];o['tubo']=([x[1] for x in q],[x[0]['p'] for x in q],[int(x[0]['t']=='Lt') for x in q])
    z=[];g=0
    for l in L:
        if l['p'] in ZOD and l['t'][0]=='L':
            if l['e']=='@':g=l['c']
            w=[x for x in pal(l['x']) if '?' not in x]
            if w and 'star' not in g:z.append((w,l['p'],int('nner' in g),g))
    o['zod']=z
    A={}
    for p in ZOD:A[p]=[w for l in L if l['p']==p and l['t'][0]=='C' for w in pal(l['x'])[1:] if '?' not in w]+[w for x in z if x[1]==p for w in x[0]]
    o['mes']=A;return o
D=datos()
def una(a):
    """una simulacion: ¿sale p <= cortes?"""
    t,q,modo,s=a;r=np.random.default_rng(zlib.crc32(f'{t}{round(q*1000)}{modo}{s}'.encode()))
    if t in('agua o escena, cambia de cara','agua o escena, igual en toda la hoja'):
        U,bi,pg,_=D['pag'];hoja=[p[:-1] for p in pg]
        if 'cambia' in t:lab=r.permutation([0]*10+[1]*9);est=bi;Z=permuta(lab,est,r,NP)
        else:
            h=list(dict.fromkeys(hoja));y=dict(zip(h,r.permutation([0]*5+[1]*5)));lab=np.array([y[x] for x in hoja]);H=np.array(list(itertools.combinations(range(10),5)));V=np.zeros((len(H),10));V[np.arange(len(H))[:,None],H]=1;ix=np.array([h.index(x) for x in hoja]);V=V[:,ix];k=int(np.flatnonzero((V==lab).all(1))[0]);V[[0,k]]=V[[k,0]];Z=V.astype(float)   # las 252 particiones, exacto;Z-=Z.mean(1,keepdims=True)
        voc=Counter(w for u in U for w in u)
    elif t=='rotulo de ninfa o de tubo':U,est,lab=D['tubo'];lab=revuelve(lab,est,r);Z=permuta(lab,est,r,NP);voc=Counter(w for u in U for w in u)
    elif t[:6]=='anillo':z=D['zod'];U=[x[0] for x in z];est=[x[1]+('L' if 'longitud' in t and sum(map(len,x[0]))>5 else '') for x in z];lab=revuelve([x[2] for x in z],est,r);Z=permuta(lab,est,r,NP);voc=Counter(w for u in U for w in u)
    elif t[:7]=='ninfa: ':
        f=int(re.search(r'(\d+) %',t)[1])/100;z=D['zod'];U=[x[0] for x in z];est=[x[1]+str(x[3]) for x in z];lab=(r.random(len(U))<f).astype(int);Z=permuta(lab,est,r,NP);voc=Counter(w for u in U for w in u)
    gr=bi if t[:2]=='ag' else [x[:5] for x in est]   # grupos que se quitan de uno en uno
    return regla30(KS(inyecta(U,lab,q,modo,r,voc)),Z,gr)
def revuelve(lab,est,r):
    lab=np.array(lab);est=np.array(est)
    for s in set(est):i=np.flatnonzero(est==s);lab[i]=r.permutation(lab[i])
    return lab
MESN=np.array([3,4,4,5,5,6,7,8,9,10,11,12]);PAG=np.arange(12)
def calendario(a):
    """la parte q de las palabras de cada pagina sale de un vocabulario de estacion que rota con el mes. Se descuenta la distancia en paginas (deriva al escribir) y se permutan los meses entre paginas"""
    _,q,modo,s=a;r=np.random.default_rng(s*7+round(q*1000));U=[D['mes'][p] for p in ZOD];U=[U[i] for i in r.permutation(12)];voc=Counter(w for u in U for w in u);W=list(voc);p=np.array([voc[w] for w in W],float);an=r.random(len(W))*12 if modo=='palabras' else np.array([dict(zip(h,x))[w[:2]] for h in [sorted({w[:2] for w in W})] for x in [r.random(len(h))*12] for w in W]);o=[]
    for u,m in zip(U,MESN):
        d=np.abs(an-m);d=np.minimum(d,12-d);k=p*np.exp(-(d/1.5)**2/2);x=r.choice(len(W),len(u),p=k/k.sum());y=r.random(len(u))<q;o.append([W[x[i]] if y[i] else w for i,w in enumerate(u)])
    i,j=np.triu_indices(12,1);X=np.c_[np.ones(len(i)),np.abs(PAG[i]-PAG[j]),np.abs(PAG[i]-PAG[j])==1];H=np.eye(len(i))-X@np.linalg.pinv(X);d=np.abs(MESN[:,None]-MESN);C=-np.minimum(d,12-d).astype(float);Q=[np.arange(12)]+[r.permutation(12) for _ in range(NP)];Y=np.array([C[k][:,k][i,j] for k in Q]);Y=Y@H if 'sin' not in a[0] else Y-Y.mean(1,keepdims=True);Y=Y/np.linalg.norm(Y,axis=1,keepdims=True);T=np.array([Y@k[i,j] for k in KS(o)]);T=(T-T.mean(1,keepdims=True))/T.std(1,keepdims=True);m=T.max(0);return (m>=m[0]-1e-9).mean()
PR=['agua o escena, cambia de cara','agua o escena, igual en toda la hoja','rotulo de ninfa o de tubo','anillo interior o exterior','anillo, comparando igual longitud','ninfa: rasgo en el 50 %','ninfa: rasgo en el 25 %','ninfa: rasgo en el 10 %','calendario','calendario sin descontar el orden de las paginas']
QQ=[0,.05,.1,.15,.2,.3,.4,.5,.7]
def f(a):return a,(lambda v:float(v<=CORTE) if a[0][:3]=='cal' else v)((calendario if a[0][:3]=='cal' else una)(a))
def latin(a):
    """control positivo: el molde de Balnearia con latin. Cada clase trata un tema: dos libros de Celso, o dos partes del mismo libro"""
    from textos25 import LIB,obra
    m,s=a;r=np.random.default_rng(s);U,bi,pg,_=D['pag'];lab=r.permutation([0]*10+[1]*9);b=r.choice([x for x in LIB if len(obra(x))>11000],2,replace=False)
    if m=='dos libros':T=[obra(b[0]),obra(b[1])]
    elif m=='dos partes del mismo libro':t=obra(b[0]);h=len(t)//2;T=[t[:h],t[h:]]
    else:t=obra(b[0]);T=[t,t]
    k=[0,0];o=[]
    if m=='un solo tema':
        d=0
        for u in U:o.append(T[0][d:d+len(u)]);d+=len(u)
        o=[o[i] for i in r.permutation(len(o))]
    else:
        for u,l in zip(U,lab):o.append(T[l][k[l]:k[l]+len(u)]);k[l]+=len(u)
    return m,prueba(KS(o),permuta(lab,bi,r,NP))
if __name__=='__main__':
    if sys.argv[1]=='cuenta':
        U,bi,pg,c=D['pag'];print('Balnearia con dibujo:',len(pg),'paginas',dict(c));print({p:len(u) for p,u in zip(pg,U)});u,e,l=D['tubo'];print('rotulos ninfa/tubo:',Counter(l),'en paginas con los dos:',{p:(sum(1 for x,y in zip(e,l) if x==p and not y),sum(1 for x,y in zip(e,l) if x==p and y)) for p in dict.fromkeys(e)});z=D['zod'];print('rotulos del Zodiaco utiles',len(z),'exterior/interior',Counter(x[2] for x in z),'distintos',len({' '.join(x[0]) for x in z}));print('palabras por mes',{p:len(w) for p,w in D['mes'].items()})
    elif sys.argv[1]=='latin':
        M=['dos libros','dos partes del mismo libro','un solo tema']
        with Pool(8) as p:R=p.map(latin,[(m,s) for m in M for s in range(80)],chunksize=5)
        for m in M:x=np.array([v for n,v in R if n==m]);print(f'latin en el molde de Balnearia, {m}: pasa el corte {np.mean(x<=CORTE):.2f}; p mediana {np.median(x):.3f}')
    else:
        t=PR if len(sys.argv)<3 else [PR[int(i)] for i in sys.argv[2]];J=[(x,q,m,s) for x in t for q in QQ for m in('palabras','familias') for s in range(NS)]
        with Pool(8) as p:R=defaultdict(list);[R[a[:3]].append(v) for a,v in p.imap_unordered(f,J,chunksize=40)]
        for x in t:
            for m in('palabras','familias'):
                y=[np.mean(R[x,q,m]) for q in QQ];k=next((i for i,v in enumerate(y) if v>=.8),None);mde='ninguno' if k is None else f'{100*(QQ[k-1]+(QQ[k]-QQ[k-1])*(.8-y[k-1])/(y[k]-y[k-1])):.0f} %';print(f'{x:38} {m:9} minimo con 80 %: {mde:8} |',' '.join(f'{100*q:.0f}%:{v:.2f}' for q,v in zip(QQ,y)))
