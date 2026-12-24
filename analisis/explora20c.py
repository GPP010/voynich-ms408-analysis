"""Exploratorio, parte 2: cuantos cambios de tabla hacen falta; que aporta la regla izquierda; que parte del comienzo de renglon explica. Uso: explora20c.py N|P|V"""
from corre20b import *
from huella import inicio
B_=dict(pu=1.,arr=1,izq='blo');VAR=dict(N=[('Naibbe, 60 cambios',dict(B_,n=60)),('Naibbe, 120 cambios',dict(B_,n=120)),('Naibbe, todas las tablas, sin regla izquierda',dict(B_,n=None,izq=None))],P=[('Piezas, todos los pares, sin regla izquierda',dict(pu=.67,izq=None,npar=None)),('Piezas, todos los pares, regla comun',dict(pu=.67,izq='com',npar=None)),('Piezas, 80 pesos',dict(pu=.67,izq='com',npar=80))])
def _x(a):
    g,i,s=a;par={(v,k):VAR[g][i][1] for v in 'AB' for k in range(3)};L=cruzado20(g,'ita' if g=='N' else '-',s,par);return i,medir20(L,s)
if __name__=='__main__':
    g=sys.argv[1]
    if g=='V':
        r=random.Random(3);H=lambda w:w[0] in HU
        for v in 'AB':
            L=corpus(v);b=bloquea(L);RI={x:regla_izq(b[x]) for x in b};o=[]
            def cam(L,f):return [{**l,'ws':[f(l['ws'][0],l)]+l['ws'][1:]} if not l['ini'] and ok(l['ws'][0]) else l for l in L]
            sin=cam(L,lambda w,l:w[1:] if DH.match(w) and r.random()<.85 else w);ini=lambda L:np.mean([inicio(L,random.Random(i)) for i in range(4)]);I={x:[w for l in b[x] for w in l['ws'][1:-1] if ok(w)] for x in b};solo=cam(L,lambda w,l:pon_izq(r.choice(I[blk(l)]),RI[blk(l)],r));sh=lambda f:cam(L,lambda w,l:w if f(w) else r.choice([y for y in I[blk(l)] if not f(y)]));print(f'{v}: comienzo de renglon {ini(L):.3f} bits | al quitar el signo {ini(sin):.3f} | palabras del interior con solo la regla {ini(solo):.3f} | reales solo ch,sh,a con o sin signo {ini(sh(lambda w:H(w) or bool(DH.match(w)))):.3f} | reales solo las demas {ini(sh(lambda w:not(H(w) or DH.match(w)))):.3f}')
            f=[l['ws'][0] for l in L if not l['ini'] and ok(l['ws'][0]) and not(H(l['ws'][0]) or DH.match(l['ws'][0]))]
            for x in b:
                f=Counter(w[:2] for l in b[x] if not l['ini'] for w in l['ws'][:1] if ok(w) and not(H(w) or DH.match(w)));i=Counter(w[:2] for w in I[x] if not(H(w) or DH.match(w)));nf=sum(not l['ini'] for l in b[x]);ni=len(I[x]);d=sorted({*f,*i},key=lambda k:-abs(f[k]/nf-i[k]/ni))[:9];print('   resto de comienzos',x,' '.join(f'{k}:{100*f[k]/nf:.0f}/{100*i[k]/ni:.0f}' for k in d))
        sys.exit()
    with Pool(4) as p:Z=p.map(_x,[(g,i,s) for s in range(4) for i in range(len(VAR[g]))],chunksize=1)
    for i,(n,_) in enumerate(VAR[g]):Ms=[m for j,m in Z if j==i];M=med(Ms);h=puntos(M,T,R)[1];ras,pl,p8,p9=extra(Ms);print(f'{n:46}',' '.join(f'{h[k]:.2f}' for k in h),f'suma7 {sum(h.values()):.2f} plano {p8:.2f} bloques {np.mean(p9):.2f} total {sum(h.values())+p8+np.mean(p9):.2f} | uni {M["A"]["uni"]:.2f} {M["B"]["uni"]:.2f} ini {M["A"]["ini"]:.2f} {M["B"]["ini"]:.2f} sec {M["A"]["sec"]:.2f} {M["B"]["sec"]:.2f} plano',' '.join('%.3f%+.3f'%x for x in pl.values()))
