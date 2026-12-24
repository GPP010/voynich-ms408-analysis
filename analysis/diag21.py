"""Que sigue fallando en la huella 3 tras la regla ampliada (exploratorio): clases de palabra al comienzo, uniones y su fuerza"""
from duelo21 import *
from sust21 import clase,KC
import huella,inspect
def lineas():return corpus('A')+corpus('B')
def perfil(L):
    o={}
    for v,S in(('A',[l for l in L if l['sec'] in ('H1','P1')]),('B',[l for l in L if l['sec'] in('H2','B2','S3')])):
        f=Counter(clase(l['ws'][0]) for l in S if not l['ini'] and len(l['ws'])>=4 and ok(l['ws'][0]));i=Counter(clase(w) for l in S if len(l['ws'])>=4 for w in l['ws'][1:-1] if ok(w));a,b=sum(f.values()),sum(i.values());o[v]=[100*(f[k]/a-i[k]/b) for k in KC]
    return np.array([o['A'],o['B']])
def uno(a):
    m,l,n,s,par=a
    with ampliada(n):L=cruzado20(m[0],l,s,par)
    return (m,n),perfil(L[0]+L[1]),[medir20(L,s)[v]['uni'] for v in 'AB'],[medir20(L,s)[v]['ini'] for v in 'AB']
if __name__=='__main__':
    P=parametros();print('fuerza de union elegida (pu):',{f'{q[0]}':{f'{v}{k}':P[q][v,k]['pu'] for v in 'AB' for k in range(3)} for q in(('Pt','-'),('P20','-'),('Vm','-'))})
    J=[('Pt','-',n,s,P['Pt','-']) for n in(0,1,2) for s in range(4)]+[('Pt','-',2,s,{k:{**x,'pu':u if k[0]=='A' else x['pu']} for k,x in P['Pt','-'].items()}) for u in(0.,.33) for s in range(4)]
    with Pool(4) as p:Z=p.map(uno,J,chunksize=1)
    V=perfil(lineas());print('clases:',KC);et=['regla 20','ampliada','ampliada doble','doble, union A=0','doble, union A=0,33']
    for i,v in enumerate('AB'):
        print(v,'Voynich           ',V[i].round(1))
        for j,e in enumerate(et):print('  Piezas',f'{e:20}',np.mean([z[1][i] for z in Z[4*j:4*j+4]],0).round(1),'uni %.3f ini %.3f'%tuple(np.mean([z[q][i] for z in Z[4*j:4*j+4]]) for q in(2,3)))
    print('objetivos',{v:(round(T[v]['uni'],3),round(T[v]['ini'],3)) for v in 'AB'})
