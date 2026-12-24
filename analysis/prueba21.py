"""Comprobaciones antes de sellar: la probabilidad exacta coincide con lo que el modelo genera; suma como mucho 1; y la regla ampliada no rompe el descifrado. Solo pliegos de ajuste"""
from palabras21 import *
if __name__=='__main__':
    v,k='B',0;D_=prepara(v,k);r=random.Random(1);print('bloques',D_['b'],'vocabulario',len(D_['V']))
    for m in MOD:
        P,R_=O=D_['O'][m,'B2'];K=P.mejores();print(f'{m:4} masa cubierta por los candidatos {sum(P(w) for w in K):.3f} ({len(K)})',' suma al comienzo %.3f y al cierre %.3f'%tuple(sum(f(w) for w in set(K)|{y+w for w in K if w[0] in HU for y in SG}|{'y'+w[1:] for w in K if OG.match(w)}|{q[1]+t for w in K for q in [CO_.match(w)] if q for t in('m','ly')}) for f in(R_['ini'],R_['fin'])))
    P=D_['O']['Pt','B2'][0];C=Counter(P.M.saca(r,P.phi) for _ in range(20000));print('Piezas: generada / exacta',[(w,round(n/200,2),round(100*P(w),2)) for w,n in C.most_common(8)])
    b=bloquea(D_['tr']);W=interior(b['B2']);tx=letras('ita',v,'B2',0);Tb,_=cambia_tablas(W,tx,BAR[v],20);RI=regla_amp(b['B2'],True);print('regla ampliada B2',RI)
    for n in(1,2):
        with ampliada(n):o=naibbe20([dict(n=8,ini=0) for _ in range(250)],tx,random.Random(3),BAR[v],Tb,pmi(W),ta=(.1,.1),RI=RI if n==2 else {q:z for q,z in RI.items() if q!='x'});dh=D20.DH
        i=mal=amb=0;U1=None;w0=nrm(tx)
        for l in o:
            c,U1=lee(l,1,Tb,U1);w=l[0]
            if dh.match(w):c[0]=U1.get('o'+w[1:] if YG.match(w) else w[1:],set())
            for q in c:
                amb+=len(q)>1;g=[y for y in q if w0.startswith(y,i)]
                if not g:mal+=1;continue
                i+=len(max(g,key=len))
        print('descifrado con regla ampliada',n,': errores',mal,'ambiguas',amb,'de 2000; y+galaza al comienzo',sum(bool(YG.match(l[0])) for l in o))
