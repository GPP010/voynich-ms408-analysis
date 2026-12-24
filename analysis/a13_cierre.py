"""Curva con mas reglas, prueba de raices solo con B no visto y ganancia real frente a recombinada."""
from a10_reglas import *; from a11_pares import rho
def curva(s):
    t,meta=load();A=grupos(t,meta,'H','A');B=grupos(t,meta,'H','B');f=lambda g,ks:[w for k in ks for _,w in g[k]]
    a,at=partir(A,s);b,bt=partir(B,s); rs=fit(f(A,a),f(B,b),26); P=norm(f(A,at));Pt=norm(f(A,a));Q=norm(f(B,bt));Qt=norm(f(B,b)); c=[(jsd(Pt,Qt),jsd(P,Q))]
    for r in rs: P=fdist(P,r);Pt=fdist(Pt,r); c.append((jsd(Pt,Qt),jsd(P,Q)))
    return s,c,jsd(Qt,Q)
if __name__=='__main__':
    with Pool(4) as p:
        for s,c,u in p.map(curva,[408,1,2,5]): print(f'semilla {s} JSD n reglas: entreno/prueba',{i:(round(c[i][0],3),round(c[i][1],3)) for i in (0,1,2,4,8,12,16,20,26) if i<len(c)},'| B entreno vs B prueba',round(u,3))
