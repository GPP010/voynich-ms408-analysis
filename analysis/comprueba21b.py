"""Mas intentos de tumbar el duelo de palabras nuevas (posterior al sello): 'contexto' = autocopia con cambios verosimiles; 'reparto N' = otro reparto de hojas al azar"""
import sys,palabras21 as P,corre21c as C
from palabras21 import *
CAD=[None]
class CambioVerosimil:
    """autocopia fuerte: palabra del bloque con un signo cambiado, quitado o puesto, y cada cambio elegido segun lo verosimil que sea la palabra resultante en la cadena de signos del Voynich"""
    def __init__(s,W):
        f=sorted({c for w in W for c in w});ch=CAD[0];d=defaultdict(float)
        for u,p in Tabla(W).d.items():
            N=set()
            for i in range(len(u)+1):
                a,b=u[:i],u[i:]
                N.update(a+k+b for k in f)
                if i<len(u):N.update(a+k+b[1:] for k in f);N.add(a+b[1:])
            N.discard('');N.discard(u);N=list(N);q=np.array([ch(w) for w in N]);z=q.sum()
            if z>0:
                for w,x in zip(N,q/z):d[w]+=p*x
        s.d=dict(d)
    def __call__(s,w):return s.d.get(w,0.)
    def mejores(s):return s.d
_pr=P.prepara
def prep(v,k):
    tr=lados(v,k)[0];ot=lados('B' if v=='A' else 'A',k)[0];CAD[0]=PPiezas(Comp(interior(tr)+interior(ot)),None);return _pr(v,k)
_l=P.lados
def otro(n):
    H={v:sorted({l['fold'] for l in _l(v,0)[0]+_l(v,0)[1]}) for v in 'AB'};todas=sorted(set(H['A'])|set(H['B']));r=random.Random(n);r.shuffle(todas);g={h:i%3 for i,h in enumerate(todas)}
    def f(v,k):T=_l(v,k);T=T[0]+T[1];return [l for l in T if g[l['fold']]!=k],[l for l in T if g[l['fold']]==k]
    return f
q=sys.argv[1] if len(sys.argv)>1 else ''
if q=='contexto':P.UnCambio=CambioVerosimil;P.prepara=prep;MOD[:]=['Pt','P20','P0','V1','Nt']
if q=='reparto':P.lados=otro(int(sys.argv[2]));MOD[:]=['Pt','P20','Vm','V1','Nt']
def j(a):return P.evalua(a)
if __name__=='__main__':
    with Pool(3) as p:Z=p.map(j,[(v,k) for v in 'AB' for k in range(3)],chunksize=1)
    rg=np.random.default_rng(3);F,B=C.bits(Z,True);m,R_=C.remu(F,B,rg);h,_,t=C.aciertos(Z,rg,4);print(q,sys.argv[2:],'nuevas',len(F),'| bits por palabra nueva',{x:round(-m[i],2) for i,x in enumerate(MOD)},'| aciertos entre 1000',{x:int(h[i][2]) for i,x in enumerate(MOD)},'de',t)
    for a in('Pt','P20'):
        for b in MOD[2:] :i,l=MOD.index(a),MOD.index(b);d=R_[:,i]-R_[:,l];print(f'   {a} - {b}: {m[i]-m[l]:+.2f} ({np.percentile(d,2.5):.2f} a {np.percentile(d,97.5):.2f}) bits')
