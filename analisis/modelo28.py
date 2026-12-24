"""Seccion 28: S1 y S2 de la seccion 27 con tres cambios iguales para los dos.
- Memoria suave: la fuente esta a k palabras (1 a 5) en el mismo renglon, con probabilidad proporcional a alcance^(k-1).
- Rima: la fuente es siempre cercana (0,6^(k-1), fijado con la radiografia); con cierta probabilidad la palabra se elige entre las que acaban en los mismos dos signos que la fuente. En S2 sigue llevando mensaje: el escriba elige un homofono que rime, si lo hay.
- Palabras partidas: una palabra que se puede partir en dos trozos que existen sueltos en la mitad de ajuste se escribe a veces con un espacio dentro.
Mandos (6): pagina, repite, varia, rima, alcance, parte."""
from modelo27 import *
import modelo27
MANDOS28=['pagina','repite','varia','rima','alcance','parte'];FM=5
_ex={}
def extra28(h,seed):
    """por bloque: palabras por final de dos signos y maneras de partir cada palabra"""
    if (h,seed) not in _ex:
        if len(_ex)>7:_ex.clear()
        o={}
        for x,B in bolsa27(h,seed).items():
            c=Counter(w for l in mitad(x[0],h) for w in l['ws'] if ok(w));R=defaultdict(list);[R[w[-2:]].append(i) for i,w in enumerate(B.W)];P={}
            for i,w in enumerate(B.W):
                z=[(B.ix[w[:k]],B.ix[w[k:]],c[w[:k]]*c[w[k:]]) for k in range(1,len(w)) if c[w[:k]] and c[w[k:]] and w[:k] in B.ix and w[k:] in B.ix]
                if z:P[i]=([(a,b) for a,b,_ in z],np.cumsum([q for *_,q in z]).tolist())
            o[x]=({k:np.array(v) for k,v in R.items()},P)
        _ex[h,seed]=o
    return _ex[h,seed]
def elige(r,z,c=None):
    z=z.cumsum()
    if not len(z) or z[-1]<=0:return None
    i=min(int(np.searchsorted(z,r.random()*z[-1],'right')),len(z)-1);return i if c is None else int(c[i])
def genera28(m,v,h,sem,mandos,donde='prueba',bolsa=None,lg=None,info=None,desord=0):
    la,pr,pv,pm,al,pt=mandos;bs=sem if bolsa is None else bolsa;BB=bolsa27(h,bs);EX=extra28(h,bs);r=random.Random(f'h{m}{v}{h}{sem}{donde}');mo=moldeh(v,1-h if donde=='prueba' else h);out=[]
    if m=='S2':gr,K,mi,_,_=clave(h,bs,lg);tx={}
    don={};pag={};cnt=Counter();GW=[al**k for k in range(FM)];GR=[.6**k for k in range(FM)]
    for l in mo:
        x=(v,blk(l));B=BB[x];RI,PA=EX[x]
        if l['page'] not in pag:
            if l['fold'] not in don:C=[f for f in sorted(B.est) if f!=l['fold']] or sorted(B.est);don[l['fold']]=r.choice(C)
            e=B.est[don[l['fold']]];s=e[r.choice(sorted(e))]*la;e=np.exp(np.clip(s,-30,12));pag.clear();pag[l['page']]={'med':B.med*e,'ab':B.ab*e,('i',True):B.ini[True]*e,('i',False):B.ini[False]*e,('f',True):B.fin[True]*e,('f',False):B.fin[False]*e}
        E=pag[l['page']];n=l['n'];ws=[];pal=[];jun=[]          # escritas, palabras enteras, y si la escrita sigue pegada a la anterior
        if m=='S2' and x not in tx:t=r.choice(claro27(lg));d=r.randrange(len(t));tx[x]=[t[d:]+t[:d],0]
        while len(ws)<n:
            j=len(ws);u=E['ab' if l['ini'] else ('i',l['mi'])] if j==0 else E['f',l['md']] if j==n-1 else E['med']
            if j:u=u*B.enl[B.ult[ws[-1]]]
            w=None;fin=None
            if pal:
                q=r.random()
                if q<pr+pv+pm:
                    g=(GW if q<pr+pv else GR)[:len(pal)];a=pal[-1-r.choices(range(len(g)),g)[0]]
                    if q<pr:w=a if u[a]>0 else None
                    elif q<pr+pv:
                        c=B.ve.get(a);w=None if c is None else elige(r,u[c],c)
                    else:fin=RI[B.W[a][-2:]]
                    if w is not None:cnt['nul']+=1
            if w is None and m=='S1':
                if fin is not None:w=elige(r,u[fin],fin)
                if w is None:w=elige(r,u)
            if w is None:
                T,i=tx[x];uno=r.random()<17/36;veto=set()
                for a in pal[-FM:]:veto.add(a);veto.update(B.ve.get(a,()))
                VT=np.zeros(len(u),bool)
                if veto:VT[list(veto)]=1
                k=0;OP=[(k_,mi[x].get(T[i:i+k_])) for k_ in((1,2) if uno else (2,1))]
                if fin is not None:
                    F=np.zeros(len(u),bool);F[fin]=1
                    for k_,c in OP:
                        if c is not None:
                            w=elige(r,u[c]*(F[c]&~VT[c]),c)
                            if w is not None:k=k_;break
                if w is None:
                    for k_,c in OP:
                        if c is not None:
                            w=elige(r,u[c]*~VT[c],c)
                            if w is not None:k=k_;break
                if w is None:       # ninguna palabra permitida en este sitio: vale cualquier homofono de la bolsa
                    for k_,c in OP:
                        if c is not None:
                            w=elige(r,B.ff[c]*~VT[c],c)
                            if w is not None:k=k_;break
                if k:
                    tx[x][1]=(i+k)%(len(T)-3);cnt['men']+=k
                    if info is not None:info.setdefault('men',[]).append((x,T[i:i+k]))
                elif j:w=pal[-1];cnt['nul']+=1       # sin homofono libre: nula
                else:w=elige(r,u);tx[x][1]=(i+1)%(len(T)-3);cnt['per']+=1
            pal.append(w);z=PA.get(w)
            if z is not None and j+1<n-1 and r.random()<pt:a,b=z[0][bisect_right(z[1],r.random()*z[1][-1]) if len(z[0])>1 else 0];ws+=[a,b];jun+=[0,1];cnt['par']+=1
            else:ws.append(w);jun.append(0)
        if info is not None:info.setdefault('pal',[]).append([B.W[w] for w in pal]);info.setdefault('ws',[]).append([B.W[w] for w in ws])
        if desord:r.shuffle(ws)
        out.append(dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],mi=l['mi'],md=l['md'],ws=['?' if q else B.W[w] for w,q in zip(ws,l['mal'])],du=[False]*n))
    if info is not None:info.update(cnt=cnt,total=sum(l['n'] for l in mo))
    return out
def lee28(R,gr,K):
    """descifra S2 con la clave, sabiendo que trozos van juntos: quita las nulas (iguales o a un signo de alguna de las cinco anteriores del renglon) y lee el grupo de cada palabra"""
    return [gr[K[w]] for ws in R for j,w in enumerate(ws) if not any(w==a or a_un_signo(w,a) for a in ws[max(0,j-FM):j])]
def junta28(ws,K):
    """lector que no sabe donde estan los cortes: junta de izquierda a derecha dos trozos si juntos estan en la clave y alguno es corto (2 signos o menos)"""
    o=[];i=0
    while i<len(ws):
        if i+1<len(ws) and ws[i]+ws[i+1] in K and min(len(ws[i]),len(ws[i+1]))<=2:o.append(ws[i]+ws[i+1]);i+=2
        else:o.append(ws[i]);i+=1
    return o
