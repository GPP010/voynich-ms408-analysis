"""EXPLORATORIO: Naibbe encadenada con cambios leves entre secciones. Mismo mensaje y regla de la seccion 14 (k=4, primera tabla al abrir renglon). Salida r52.txt"""
from duelo14 import *
def mueve(p,x):
    """pasa x cartas de las tablas mas usadas a las menos usadas"""
    p=list(p)
    for _ in range(x):p[p.index(max(p))]-=1;p[p.index(min(p))]+=1
    return p
def cambia(txt,s,r):
    """intercambia s parejas de letras (entre las 14 mas frecuentes) en la clave"""
    f=[c for c,_ in Counter(txt).most_common(14)];r.shuffle(f);t=str.maketrans({a:b for i in range(s) for a,b in((f[2*i],f[2*i+1]),(f[2*i+1],f[2*i]))});return txt.translate(t)
FOR=[('igual',None)]+[('mueve %d cartas'%x,('m',x)) for x in(5,10,20)]+[('pesos en orden inverso',('i',0)),('mitad de las tablas en cada seccion',('t',0)),('una tabla domina en cada seccion',('d',0))]+[('cambia %d parejas de letras'%s,('l',s)) for s in(1,2,3,5)]
def uno(a):
    con,l,i,s=a;v,s1,s0=CON[con];f=FOR[i][1];r=random.Random(f'{a}');mo=[m for m in molde_(corpus(v)) if m['sec'] in(s1,s0)];o=[None]*len(mo);S=[defaultdict(list),defaultdict(list)];L=[]
    for q,sx in enumerate((s1,s0)):
        ix_=[j for j,m in enumerate(mo) if m['sec']==sx];tx=nrm(letras(l,v,sx,s));p=list(BAR[v])
        if f and f[0]=='m' and q:p=mueve(p,f[1])
        if f and f[0]=='i' and q:p=[p[k] for k in(4,5,3,2,0,1)]
        if f and f[0]=='t':p=[26,26,26,0,0,0] if q else [0,0,0,26,26,26]
        if f and f[0]=='d':p=[53,5,5,5,5,5] if q else [5,5,5,5,53,5]
        if f and f[0]=='l' and q:tx=cambia(tx,f[1],r)
        T=pmi(naibbe_orig(tx[:9000],random.Random(1),v))
        try:z=naibbe_cad([mo[j] for j in ix_],tx,r,p,k=4,arr=1,T=T)
        except IndexError:return a,None
        for j,w in zip(ix_,z):S[q][mo[j]['fold']]+=w;o[j]={**{k:x for k,x in mo[j].items() if k!='n'},'ws':w,'du':[False]*len(w)}
    e=mide_exceso(S[0],S[1],tercios,1,s);return a,(e['Ip'],e['E'],h2(o),union(o,random.Random(1)),rho_io(o),prohibida(o),seccion(o,random.Random(1)))
if __name__=='__main__':
    with Pool(9) as p:Z=p.map(uno,[(c,l,i,s) for c in CON for l in('lat','ita') for i in range(len(FOR)) for s in range(6)],chunksize=1)
    G=defaultdict(list);[G[a[0],a[2]].append(m) for a,m in Z if m]
    print('Voynich: A Ip 0,104 E +0,0018 | B Ip 0,134 E +0,0101. Media (min-max) de 12 textos: 6 semillas x latin y recetario')
    for c in CON:
        for i,(n,_) in enumerate(FOR):
            m=np.array(G[c,i]);print(f"{c:12} {n:38} Ip {m[:,0].mean():+.3f} ({m[:,0].min():+.3f} a {m[:,0].max():+.3f}) E {m[:,1].mean():+.4f} ({m[:,1].min():+.4f} a {m[:,1].max():+.4f}) | h2 {m[:,2].mean():.2f} union {m[:,3].mean():.2f} rho {m[:,4].mean():.2f} proh {m[:,5].mean():.2f} seccion {m[:,6].mean():.2f}")
