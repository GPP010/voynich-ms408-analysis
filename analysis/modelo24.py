"""Seccion 24, parte 1: piezas con tres reglas nuevas, aprendidas siempre en los pliegos de ajuste.
a) comienzo: la clase de la primera palabra sale de su frecuencia, aparte en el margen de la pagina y tras un dibujo.
b) cierre: la ultima palabra se elige entera, por clase de comienzo (d-, ch-/sh-, otra) y ultimo signo, aparte en el margen y ante un dibujo.
c) uniones evitadas: las parejas de signos que el modelo fabrica dentro de palabra mas del doble de veces que el ajuste se rechazan en proporcion.
El enlace entre palabras se aprende del ajuste con fuerza 1 (sin parametro libre)."""
import os,sys
import huella,duelo14
from textos import *
from a17_espacios import huecos
def voy_marg(lang):
    """como textos.voy_sin, con dos marcas: mi = empieza en el margen de la pagina, md = acaba en el margen"""
    from voy import clean
    t,meta=load(' ~');inf={}
    for x in t:inf.setdefault((x.page,x.line),x)
    L=[]
    for l in open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1'):
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if not m or m[4]!='P' or (m[1],m[2]) not in inf or inf[m[1],m[2]].lang!=lang:continue
        x=inf[m[1],m[2]];v=meta[x.page];S=re.split(r'<->|<~>',m[6])
        for k,s in enumerate(S):
            ws=[(compact(w.replace('~','')),w[0]=='~') for w in clean(s,' ~') if w.replace('~','')]
            if ws:L.append(dict(page=x.page,fold=v['Q']+v.get('B','?'),sec=x.sec+x.hand,ini=x.parstart and k==0,ws=[w for w,_ in ws],du=[d for _,d in ws],mi=k==0,md=k==len(S)-1))
    return L
from duelo22 import *
from corre22b import med,extra,R,T,motivos
_o=huella.voy_sin
huella.voy_sin=voy_marg;C24={v:duelo14.corpus(v) for v in 'AB'};huella.voy_sin=_o
duelo14.corpus=lambda v,dud='espacio':C24[v]
corpus=duelo14.corpus;_P0=dict(duelo14.PAR)
def reparte(n):
    """reparto n de los pliegos en tres partes, dentro de cada seccion y mano. 0 = el de siempre"""
    duelo14.PAR.clear();duelo14.PAR.update(_P0 if n==0 else duelo14.partes(24000+n))
LIM=lambda L:[w for l in L for w in l['ws'][1:-1] if ok(w)]
def cfin(w):return ('d' if w[0]=='d' else 'c' if w[0] in 'CS' else 'o')+('Y' if LYx.search(w) else w[-1] if w[-1] in 'lrnymods' else '-')
NB=20000
def evitadas(B,W,tope=.5,nmin=3):
    """parejas de signos dentro de palabra: {pareja: visto/fabricado} si es < tope y el modelo fabrica al menos nmin por cada len(W) palabras"""
    a=Counter(p for w in B for p in zip(w,w[1:]));b=Counter(p for w in W for p in zip(w,w[1:]));f=len(W)/len(B);return {p:(b[p]+.1)/(n*f+.1) for p,n in a.items() if n*f>=nmin and (b[p]+.1)/(n*f+.1)<tope}
def filtra(B,E,r):
    o=[]
    for w in B:
        q=1.
        for p in zip(w,w[1:]):q*=E.get(p,1.)
        if q==1 or r.random()<q:o.append(w)
    return o
def tabla24(L,K=5.):
    """enlace como tabla22, pero las casillas con pocos datos se encogen hacia lo que anuncian las uniones de dentro de palabra (recta aprendida en el ajuste), no hacia cero"""
    X=[(a,b) for a,b,_ in pares_tr(L)];O=Counter(X);A=Counter(a for a,_ in X);B=Counter(b for _,b in X);n=len(X);E={(a,b):A[a]*B[b]/n for a in A for b in B};I,_=huella.oe(huella.internos(L));J={k:huella.lo(v)*math.log(2) for k,v in I.items() if v[1]>=3};q=[k for k in E if k in J and E[k]>=3];x=np.array([J[k] for k in q]);y=np.array([math.log((O[k]+.5)/(E[k]+.5)) for k in q]);w=np.array([E[k] for k in q]);w=np.minimum(w,30);mx,my=(w*x).sum()/w.sum(),(w*y).sum()/w.sum();be=(w*(x-mx)*(y-my)).sum()/(w*(x-mx)**2).sum();al=my-be*mx
    return {k:math.log((O[k]+K*math.exp(al+be*J[k] if k in J else 0.))/(e+K)) for k,e in E.items()}
S_INI={m:(lambda L,m=m:[l['ws'][0] for l in L if not l['ini'] and l['mi']==m and ok(l['ws'][0])]) for m in(True,False)}
S_FIN={m:(lambda L,m=m:[l['ws'][-1] for l in L if l['md']==m and len(l['ws'])>=2 and ok(l['ws'][-1])]) for m in(True,False)}
S_AB=lambda L:[l['ws'][0] for l in L if l['ini'] and ok(l['ws'][0])]
def haz24(m,v,k_,seed,a=1,b=1,c=1,mar=1,d=1,KS=15.,detalle=None):
    """m: 'P' piezas, 'V' palabras reales del bloque. a, b, c: reglas puestas. mar=0: sin separar margen y dibujo. Sin a: comienzo por clase sin separar; sin b: solo la capa -m/-ly"""
    tr,te=lados(v,k_);ot=lados('B' if v=='A' else 'A',k_)[0];r=random.Random(f'24{m}{v}{k_}{seed}');bl=bloquea(tr);S=tabla24(tr) if d else tabla22(tr)[0];M=Comp(LIM(tr)+LIM(ot)) if m=='P' else None;G={};EV={}
    for x in bl:
        W=LIM(bl[x])
        if m=='P':
            phi=pesos_n(M,W,None);B=[M.saca(r,phi) for _ in range(NB)]
            if c:
                EV[x]=E=evitadas(B,LIM(tr) if c==2 else W);B=filtra(B,E,r)
        else:B=W
        I=defaultdict(list);[I[fina(w)].append(w) for w in B];F=defaultdict(list);[F[cfin(w)].append(w) for w in B]
        mm=[sobrescribe(w,'m',1) for w in B if re.search('([ao])(l|r|i*n)$',w)]
        for w in mm:F[cfin(w)].append(w)
        def tira(s,f,Q,K=KS):
            n=Counter(f(w) for w in s(bl[x]));t=Counter(f(w) for w in s(tr));N=sum(t.values()) or 1;k=[q for q in t if Q[q]];return (k,[n[q]+K*t[q]/N for q in k]) if k else None
        un=lambda d:(lambda L:d[True](L)+d[False](L))
        ini={z:tira(S_INI[z] if a and mar else un(S_INI),fina,I) for z in(True,False)};fin={z:tira(S_FIN[z] if mar else un(S_FIN),cfin,F) for z in(True,False)} if b else None
        G[x]=(B,I,F,ini,tira(S_AB,fina,I),fin)
    BB={y for _,y in S};mx={}
    def top(z):
        if z not in mx:mx[z]=max([math.exp(S.get((z,y),0.)) for y in BB])
        return mx[z]
    out=[]
    for l in te:
        B,I,F,ini,ab,fin=G[blk(l)];x=[];n=len(l['ws'])
        for j in range(n):
            if j==0:
                q=ab if l['ini'] else ini[l['mi']];w=r.choice(I[r.choices(*q)[0]]) if q else r.choice(B)
            else:
                z=x[-1][-1]
                q=fin[l['md']] if b and j==n-1 else None
                for _ in range(80):
                    w=r.choice(F[r.choices(*q)[0]]) if q else r.choice(B)
                    if r.random()*top(z)<math.exp(S.get((z,w[0]),0.)):break
            x.append(w)
        out.append(dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],mi=l['mi'],md=l['md'],ws=x,du=[False]*n))
    if not b:
        for x in bl:cierra([p for p,l in zip(out,te) if blk(l)==x],tasas_cierre(bl[x]),r,1)
    if detalle is not None:detalle[v,k_]=EV
    return out
def texto(m,seed,**o):return [sum((haz24(m,v,k,seed,**o) for k in range(3)),[]) for v in 'AB']
def mide24(a):
    n,seed,m,o=a;reparte(n);Z=texto(m,seed,**o);M=medir20(Z,seed);M['_perfil']=perfil22(Z[0]+Z[1]);return M
def puntua24(L):
    M=med(L);P,h=puntos(M,T,R);_,_,p8,p9=extra(L);return sum(h.values())+p8+float(np.mean(p9)),list(h.values())+[p8,float(np.mean(p9))],M,P
