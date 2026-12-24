"""Parte 3: duelo. 'ref' -> objetivo y tolerancias; 'ajuste' -> parametros por parte; 'final' -> texto cruzado y puntuacion (r45.txt)"""
from duelo14 import *
def _r(a):
    q,i=a
    if q=='boot':
        A,B=remuestra('A',i),remuestra('B',i);return q,i,mide14(A,B,i)
    if q=='claro':return q,i,todo(*claro14(*i),i[1])
    if q=='voy':
        d,k=i
        if k is None:return q,i,mide14(corpus('A',d),corpus('B',d))
        return q,i,todo(lados('A',k)[0],lados('B',k)[0])
def ref():
    with Pool(9) as p:Z=p.map(_r,[('voy',(d,None)) for d in('espacio','union')]+[('voy',('espacio',k)) for k in range(3)]+[('claro',(l,s)) for l in('lat','ita') for s in range(4)]+[('boot',i) for i in range(200)],chunksize=1)
    B=[z[2] for z in Z if z[0]=='boot'];C=[z[2] for z in Z if z[0]=='claro'];V={z[1]:z[2] for z in Z if z[0]=='voy'};KS={'A':[k for h in SUB for k in SUB[h]],'B':[k for h in SUB for k in SUB[h]],'AB':['comun','div']}
    se={v:{k:float(np.nanstd([b[v][k] for b in B])) for k in KS[v]} for v in KS};cero={v:{k:float(np.nanmedian([c[v][k] for c in C])) if k in CLARO else 0. for k in KS[v]} for v in KS};T=V['espacio',None]
    inf={(v,k) for v in KS for k in KS[v] if abs(T[v][k]-cero[v][k])>max(1.96*se[v][k],1e-9)};R=dict(se=se,cero=cero,V=V,B=B,claro=C,inf=inf);pickle.dump(R,open(INT+'ref14.pkl','wb'))
    for v in KS:
        print(v,' '.join(f'{k:>7}' for k in KS[v]))
        for n,q in(('Voynich',T[v]),('dud. unidos',V['union',None][v]),('cero',cero[v]),('error tip.',se[v])):print(f'  {n:12}',' '.join(f'{q[k]:7.2f}' for k in KS[v]))
    print('B, seccion con mano 2 sola (H/B):',round(T['B']['_secm2'],2),'error',round(float(np.nanstd([b['B']['_secm2'] for b in B])),2),'| no informativas:',[(v,k) for v in KS for k in KS[v] if (v,k) not in inf])
    h=[puntos(b,T,R)[1] for b in B];print('Voynich remuestreado, puntos medios por huella',{k:round(float(np.nanmean([x[k] for x in h])),2) for k in range(1,8)},'% que cumple',{k:round(100*float(np.mean([x[k]>=.75 for x in h]))) for k in range(1,8)})
E_=[dict(k=k,arr=a) for k in(0,1,2,4) for a in(0,1)];PU=[dict(c=c,arr=a) for c in(.3,.6,1.) for a in(0,1)];RE=[dict(fil=f,tramo=t) for f in(300,1440) for t in(20,200)]
FAM={('N','lat'):E_,('N','ita'):E_,('Np','lat'):PU,('Np','ita'):PU,('Ns','lat'):E_,('Ns','ita'):E_,('R','-'):RE,('Rs','-'):[{**f,**e} for f in RE for e in E_],('Rs0','-'):RE,('Vs+','-'):[dict(k=k) for k in(1,2,4)]}
nm=lambda m:{'Np':'N','Rs0':'Rs','Vs+':'Vs','N0':'N','V0':'V'}.get(m,m)
def _a(a):
    m,l,i,k,s=a;z=[hazp(nm(m),l,v,k,s,'ajuste',**FAM[m,l][i])[0] for v in 'AB'];return a,todo(*z,s)
def ajuste():
    R=pickle.load(open(INT+'ref14.pkl','rb'));P=ref_par={}
    with Pool(9) as p:Z=p.map(_a,[(m,l,i,k,s) for (m,l),g in FAM.items() for i in range(len(g)) for k in range(3) for s in range(2 if len(g)<20 else 1)],chunksize=2)
    G=defaultdict(list);[G[a[:4]].append(M) for a,M in Z]
    for q,g in FAM.items():
        P[q]={}
        for k in range(3):d=[desajuste(media(G[(*q,i,k)]),R['V']['espacio',k],R) for i in range(len(g))];P[q][k]=g[int(np.argmin(d))]
        print(q,[P[q][k] for k in range(3)])
    P['N0','lat']=P['N0','ita']={k:{} for k in range(3)};P['V0','-']=P['Vs','-']={k:{} for k in range(3)};pickle.dump(P,open(INT+'par14.pkl','wb'))
def _f(a):
    m,l,s,c=a;P=pickle.load(open(INT+'par14.pkl','rb'));L=cruzado(nm(m),l,s,P[m,l],c);M=mide14(*L,s)
    if not c and s<3:
        for q,(v,x,y) in CON.items():
            g=[defaultdict(list),defaultdict(list)]
            for z in L['AB'.index(v)]:
                if z['sec'] in(x,y):g[z['sec']==y][z['fold']]+=z['ws']
            e=mide_exceso(g[0],g[1],tercios,1,s);M['_E',q]=(e['Ip'],e['E'],e['exc'])
    return a,M
ORDEN=[('N0','lat'),('N0','ita'),('N','lat'),('N','ita'),('Np','lat'),('Np','ita'),('Ns','lat'),('Ns','ita'),('R','-'),('Rs0','-'),('Rs','-'),('V0','-'),('Vs','-'),('Vs+','-')]
def final(parte):
    Q=[(m,l,s,c) for m,l in ORDEN for c in(False,True) for s in range(8)];Q=[q for q in Q if q[3]==(parte=='capa')]
    with Pool(9) as p:Z=p.map(_f,Q,chunksize=1)
    pickle.dump(Z,open(INT+f'fin14_{parte}.pkl','wb'))
if __name__=='__main__':
    {'ref':ref,'ajuste':ajuste,'final':lambda:final('sin'),'capa':lambda:final('capa')}[sys.argv[1]]()
