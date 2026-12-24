"""Potencia de la seccion 16. Usa de O, Q y S solo cuantos casos hay y su composicion, nunca los sucesos. Salida r55.txt"""
from habitos16 import *
O=casos();M=Hab(O);C={g:{h:[x for x in O[h] if x[0]==g] for h in HAB} for g in('L','P')};LO={g:{h:(M.lo(h,C[g][h]),[x[1] for x in C[g][h]]) for h in HAB} for g in C}
REF={g:M.mide(lambda x,g=g:x[0]==g) for g in('H2','B2','S3')}
def simula(sh,r,tan=True):
    """sh: cambio por habito. tan: tambien en Farmaceutica"""
    o={}
    for g in('L','P'):
        o[g]={}
        for h in HAB:
            lo,hj=LO[g][h];t=math.sqrt(M.tau[h][0]);e={k:r.normal(0,t) if t else 0. for k in sorted(set(hj))};q=lo+np.array([e[k] for k in hj])+(sh[h] if g=='L' or tan else 0)+r.normal(0,math.sqrt(M.tau[h][0]/M.tau[h][1]+1/M.tau[h][2]));y=(r.random(len(q))<1/(1+np.exp(-q))).astype(int);o[g][h]=M.err(h,lo,y,hj)
    return o
def corre(a):
    n,sh,tan,N=a;r=np.random.default_rng(len(n)+16);V=Counter();om=0;ig=Counter()
    for _ in range(N):o=simula(sh,r,tan);v,i=veredicto(o['L'],o['P']);V[v]+=1;om+=i['pL']<.05;ig.update(i['iguales'])
    return n,{k:round(100*V[k]/N) for k in('tanda','contenido','inconcluyente')},round(100*om/N),{h:round(100*ig[h]/N) for h in HAB}
def pareja(c):
    m=Hab(O,c);z=m.mide(lambda x:x[0]=='E' and x[1] in c);return c,omni(z)[1],{h:z[h]['d'] for h in HAB}
if __name__=='__main__':
    print('esperado en A-G; diferencia normal entre hojas (tau, log-razon):',{h:round(math.sqrt(M.tau[h][0]),2) for h in HAB})
    print('error previsto de delta en L y P (sin mirar sucesos):',{g:{h:round(simula({k:0 for k in HAB},np.random.default_rng(1))[g][h]['se'],2) for h in HAB} for g in('L','P')})
    for g in REF:print('referencia B',g,{h:f"{v['d']:+.2f}±{v['se']:.2f}" for h,v in REF[g].items()})
    sg=dict(zip(HAB,(1,-1,1,-1,1)));K=[('sin cambio',{h:0. for h in HAB},True)]+[(f'los 5 habitos x{x} (razon)',{h:math.log(x)*sg[h] for h in HAB},True) for x in(1.25,1.5,2,2.5)]+[('3 habitos x2',{h:LN2*(i<3) for i,h in enumerate(HAB)},True),('2 habitos x2',{h:LN2*(i<2) for i,h in enumerate(HAB)},True)]+[(f'como de A-G a Botanica B, {int(f*100)} %',{h:f*REF['H2'][h]['d'] for h in HAB},True) for f in(.5,1)]+[('los 5 x2 solo en Botanica tardia',{h:LN2*sg[h] for h in HAB},False)]
    with Pool(9) as p:
        for z in p.imap(corre,[(*k,1000) for k in K]):print(f"{z[0]:42} veredicto % {z[1]} | conjunta L p<0,05: {z[2]} % | 'igual' % {z[3]}",flush=True)
        hs=sorted({x[1] for x in O['raros'] if x[0]=='E'});Q=p.map(pareja,list(itertools.combinations(hs,2)),chunksize=6);U=p.map(pareja,[(h,) for h in hs])
    q=np.array([x[1] for x in Q]);print(f'control real: {len(q)} parejas de hojas de A-G tratadas como si fueran la Botanica tardia: conjunta p<0,05 en {100*(q<.05).mean():.1f} %, p<0,10 en {100*(q<.1).mean():.1f} %');print('hojas sueltas de A-G con p<0,05:',[(x[0][0],round(x[1],3)) for x in U if x[1]<.05])
