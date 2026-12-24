"""EXPLORATORIO (seccion 12), 20 folios: horcas, segunda letra y mapa de y|. Salida: r33.txt"""
import warnings;warnings.filterwarnings('ignore')
import pickle,os,numpy as np
from collections import Counter
D_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'intermedios','')
A1=pickle.load(open(D_+'alta.pkl','rb'));A2=pickle.load(open(D_+'l2/alta.pkl','rb'))
for q in A1:q['lote']=1
for q in A2:q['lote']=2
Q=A1+A2;PG=sorted({q['p'] for q in Q});LI=sorted({(q['p'],q['n']) for q in Q});IX={l:i for i,l in enumerate(LI)};nL=len(LI);LP=np.array([PG.index(l[0]) for l in LI]);NB=2000;rg=np.random.default_rng(2012)
for q in Q:q['L']=IX[q['p'],q['n']];q['f']=PG.index(q['p'])
W0=np.zeros((nL,NB))
for f in range(len(PG)):i=np.flatnonzero(LP==f);W0[i]=rg.multinomial(len(i),np.ones(len(i))/len(i),NB).T
W0=np.c_[np.ones(nL),W0]
ic=lambda r,a=95:np.nanpercentile(r[1:],[(100-a)/2,100-(100-a)/2])
t=lambda r:f"{r[0]:+.2f} [{ic(r)[0]:+.2f},{ic(r)[1]:+.2f}]"
def acu(z,m):
    x=np.zeros((nL,2))
    for q in z:
        if np.isfinite(q[m]):x[q['L']]+=(q[m],1)
    s=np.stack([x[LP==f,0]@W0[LP==f] for f in range(len(PG))]);n=np.stack([x[LP==f,1]@W0[LP==f] for f in range(len(PG))]);return s,n
def dif(z1,z2,m='Dnuc'):
    """diferencia media dentro de folio, misma ponderacion que en la seccion 11"""
    (s1,n1),(s2,n2)=acu(z1,m),acu(z2,m);w=np.where((n1>0)&(n2>0),n1*n2/np.maximum(n1+n2,1),0);d=np.where(w>0,s1/np.maximum(n1,1e-9)-s2/np.maximum(n2,1e-9),0);return (w*d).sum(0)/w.sum(0),int(n1[:,0].sum()),int(n2[:,0].sum())
def reg(z,m,cols,fe=('f','a')):
    """regresion lineal con efectos fijos; cols: funciones -> variable. Devuelve coeficientes x remuestreos"""
    z=[q for q in z if np.isfinite(q[m]) and all(np.isfinite(c(q)) for c in cols)];lv=[sorted({q[k] for q in z}) for k in fe];K=len(cols)+sum(map(len,lv));X=np.zeros((len(z),K));y=np.array([q[m] for q in z])
    for i,q in enumerate(z):
        X[i,:len(cols)]=[c(q) for c in cols];o=len(cols)
        for k,l in zip(fe,lv):X[i,o+l.index(q[k])]=1;o+=len(l)
    L=np.array([q['L'] for q in z]);u=np.unique(L);A=np.stack([X[L==l].T@X[L==l] for l in u]);B=np.stack([X[L==l].T@y[L==l] for l in u]);G=np.tensordot(W0[u].T,A,1);H=W0[u].T@B;return np.einsum('nij,nj->ni',np.linalg.pinv(G,rcond=1e-9,hermitian=True),H)[:,:len(cols)].T,len(z)
sel=lambda a,b,z=None:[q for q in (z or Q) if q['a'] in a and q['b'] in b]
seg=[q for q in Q if q['e']==1];NOM=dict(C='ch',S='sh',T='cth',K='ckh',P='cph',F='cfh')
if __name__=='__main__':
    print('EXPLORATORIO. espacios',len(Q),'folios',len(PG),'renglones',nL,'dudosos',sum(q['e']==2 for q in Q))
    print('\n== 1a. por letra siguiente, tras y: medias. alta_p = del borde del cuerpo de la anterior al punto alto mas a la izquierda; vol = voladizo a la izquierda; cen = entre centros')
    for g in('ktpf','lqd','oaCS','TKPF','srymi'):
        for b in g:
            z=sel('y',b)
            if len(z)>4:print(f"  {NOM.get(b,b):<4}n {len(z):>3} "+' '.join(f"{m} {np.nanmean([q[m] for q in z]):+.2f}" for m in('Dnuc','caja','alta_p','vol','cen','euc','anN')))
    GR={'horcas k,t,p,f':'ktpf','asta/lazo l,q,d':'lqd','bajas a,ch,sh':'aCS','horca con banco':'TKPF'};O=sel('y','o')
    print('\n== 1b. grupos frente a y|o, dentro de folio')
    for n,g in GR.items():
        print(' ',n,'|',' | '.join(f"{m} {t(dif(sel('y',g),O,m)[0])}" for m in('Dnuc','caja','cen','euc')),'n',len(sel('y',g)))
    print('  cada horca frente a y|o:',' | '.join(f"{b} {t(dif(sel('y',b),O)[0])} (n {len(sel('y',b))})" for b in 'ktpf'))
    print('  t,p,f (con voladizo) - k (sin el), tras y:',{m:t(dif(sel('y','tpf'),sel('y','k'),m)[0]) for m in('Dnuc','caja','alta_p','cen','euc')});print('  idem tras cualquier letra, ajustado por letra anterior y folio:',{m:t(reg(sel('ynrlsod','ktpf'),m,[lambda q:float(q['b']!='k')])[0][0]) for m in('Dnuc','caja','alta_p')})
    print('  horca con banco - ch, tras y:',t(dif(sel('y','TKPF'),sel('y','C'))[0]),'| horca con banco - horca simple:',t(dif(sel('y','TKPF'),sel('y','ktpf'))[0]))
    print('\n== 1c. ¿se iguala la franja alta? alta_p de cada horca frente a la caja (cuerpo) de y|o, misma escala')
    for b in 'ktpf':
        z=[dict(q,v=q['alta_p']) for q in sel('y',b)];o=[dict(q,v=q['caja']) for q in O];print(' ',b,t(dif(z,o,'v')[0]))
    print('\n== 1d. dentro de cada horca: caja segun voladizo (1 = compensa todo; 0 = nada), con folio, letra anterior y tipo de horca fijos')
    r,n=reg(sel('ynrlsod','ktpf'),'caja',[lambda q:q['vol']],('f','a','b'));print('  con tipo de horca fijo',t(r[0]),'n',n);r,n=reg(sel('ynrlsod','ktpf'),'caja',[lambda q:q['vol']]);print('  entre horcas y dentro',t(r[0]),'n',n)
    print('\n== 1e. ¿importa que la letra ANTERIOR suba? (r,n,s con rasgo alto; y,l,o sin el) diferencia horca - o')
    for a in('y','l','o','n','r','s'):
        r,n1,n2=dif(sel(a,'ktpf'),sel(a,'o'));z=sel(a,'ktpf');print(f"  tras {a}: {t(r) if n1 and n2 else '-'} n {n1}/{n2}; tinta alta en la anterior {np.mean([q['altoP'] for q in Q if q['a']==a]):.0%}; franja alta fila a fila, horca {np.nanmean([q['alta_f'] for q in z]):.2f} (medible {np.mean([q['alta_f']==q['alta_f'] for q in z]):.0%})")
    a_,b_=dif(sel('nr','ktpf'),sel('nr','o'))[0],dif(sel('y','ktpf'),sel('y','o'))[0];a2=reg(sel('nr','ktpfo'),'Dnuc',[lambda q:float(q['b']!='o')])[0][0];print('  interaccion (n,r) - y [kerning predice > 0]:',t(a2-b_))
    a3=reg(sel('ynr','ktpfo'),'Dnuc',[lambda q:float(q['b']=='k'),lambda q:float(q['b'] in 'tpf'),lambda q:float(q['b']=='k' and q['a'] in 'nr'),lambda q:float(q['b'] in 'tpf' and q['a'] in 'nr')])[0];print('  separado: k tras y',t(a3[0]),'| t,p,f tras y',t(a3[1]),'| extra de k tras n,r',t(a3[2]),'| extra de t,p,f tras n,r',t(a3[3]))
    print('\n== 1f. centros: ¿el hueco es solo consecuencia del ancho de la letra? caja ~ ancho del cuerpo siguiente (centros fijos predice -0,5)')
    r,n=reg([q for q in Q if q['a'] in 'ynrlsod' and q['b'] in 'oalqdktCSTK'],'caja',[lambda q:q['anN']]);print('  pendiente entre letras',t(r[0]),'n',n)
    r,n=reg(O,'caja',[lambda q:q['anN']],('f',));print('  dentro de y|o',t(r[0]),'n',n);ab=[q for q in Q if q['a'] in 'ynrlsod' and q['b'] in 'aoktpflqdCS']
    r,n=reg(ab,'Dnuc',[lambda q,b=b:float(q['b']==b) for b in 'aktpflqdCS']);print('  frente a o, todas las letras anteriores ajustadas:',' | '.join(f"{NOM.get(b,b)} {t(r[i])}" for i,b in enumerate('aktpflqdCS')),'n',n)
    r,n=reg(ab,'Dnuc',[lambda q,b=b:float(q['b']==b) for b in 'aktpflqdCS']+[lambda q:q['anN']]);print('  idem ajustando ademas el ancho de la letra siguiente:',' | '.join(f"{NOM.get(b,b)} {t(r[i])}" for i,b in enumerate('aktpflqdCS')))
    print('\n== 2. segunda letra');se=lambda q:q['w'][1] if len(q['w'])>1 else '-'
    for a,nm in(('y','y|l'),('o','o|l'),('ynrlsd','otras|l (y,n,r,l,s,d)')):
        z=sel(a,'l');print(' ',nm,'n',len(z),dict(Counter(NOM.get(se(q),se(q)) for q in z).most_common()));G={'k,t':[q for q in z if se(q) in 'kt'],'o,e,a,ch,sh':[q for q in z if se(q) in 'oeaCS'],'l sola':[q for q in z if se(q)=='-']}
        print('    medias',{k:(len(v),round(np.nanmean([q['Dnuc'] for q in v]),2),'dudosos %d'%sum(q['e']==2 for q in v)) for k,v in G.items() if v})
        for x,y in(('k,t','o,e,a,ch,sh'),('l sola','o,e,a,ch,sh')):
            r,n1,n2=dif(G[x],G[y]);print(f"    {x} - {y}: {t(r)} n {n1}/{n2}  solo seguros {t(dif([q for q in G[x] if q['e']==1],[q for q in G[y] if q['e']==1])[0])}")
        if a!='o':
            for k,v in G.items():print(f"    {nm} + {k}  frente a x|o:",t(dif(v,O)[0]) if a=='y' else '')
    z=sel('ynrlsd','l');r,n=reg([q for q in z if se(q) in 'ktoeaCS'],'Dnuc',[lambda q:float(se(q) in 'kt')]);print('  x|l, k,t - bajas, ajustado por letra anterior y folio:',t(r[0]),'n',n)
    for b,x,y in(('o','kt','eaCSlrdo'),('o','kt','lr'),('C','kt','eoy'),('d','a','yoC'),('a','l','ri')):
        z=sel('y',b);p,q_=[q for q in z if se(q) in x],[q for q in z if se(q) in y];r,n1,n2=dif(p,q_);print(f"  comparacion: y|{NOM.get(b,b)} + {x} - + {y}: {t(r)} n {n1}/{n2}")
    print('\n== 3. mapa de y|, 20 folios: media ajustada por folio (y|o fijada en su media)');mo=np.nanmean([q['Dnuc'] for q in O]);F=[]
    ab=[q for q in Q if q['a']=='y'];Ls=[b for b,n in Counter(q['b'] for q in ab if np.isfinite(q['Dnuc'])).items() if b!='o'];r,n=reg(ab,'Dnuc',[lambda q,b=b:float(q['b']==b) for b in Ls],('f',))
    ss=[q for q in ab if q['e']==1];rs=reg(ss,'Dnuc',[lambda q,b=b:float(q['b']==b) for b in Ls],('f',))[0]
    h=[reg([q for q in ab if q['lote']==k],'Dnuc',[lambda q,b=b:float(q['b']==b) for b in Ls],('f',))[0] for k in(1,2)];v=[reg([q for q in ab if q['lang']==k],'Dnuc',[lambda q,b=b:float(q['b']==b) for b in Ls],('f',))[0] for k in 'AB']
    for i,b in enumerate(Ls):
        z=sel('y',b);F.append((mo+r[i][0],b,len(z),r[i],np.nanmean([q['Dnuc'] for q in z]),sum(q['e']==2 for q in z),rs[i],[x[i] for x in h],[x[i] for x in v]))
    F.append((mo,'o',len(O),np.zeros(NB+1),mo,sum(q['e']==2 for q in O),np.zeros(NB+1),[np.zeros(NB+1)]*2,[np.zeros(NB+1)]*2));F.sort();ok=[f for f in F if f[2]>=5];rk=np.argsort(np.argsort(np.stack([f[3] for f in ok]),0),0)+1
    for f in F:
        c=lambda b,k,s:sum(q[k]==s for q in sel('y',b));pu=[i for i,g in enumerate(ok) if g[1]==f[1]];print(f"  y|{NOM.get(f[1],f[1]):<4} {f[0]:.2f} | bruta {f[4]:.2f} | n {f[2]:>3} dudosos {f[5]:>2} ({f[5]/f[2]:.0%}) | frente a o {t(f[3])}"+(f" | puesto {rk[pu[0],0]} [{np.percentile(rk[pu[0],1:],2.5):.0f}-{np.percentile(rk[pu[0],1:],97.5):.0f}] | seguros {f[6][0]:+.2f} | 8 previos {f[7][0][0]:+.2f} ({c(f[1],'lote',1)}) 12 nuevos {f[7][1][0]:+.2f} ({c(f[1],'lote',2)}) | A {f[8][0][0]:+.2f} ({c(f[1],'lang','A')}) B {f[8][1][0]:+.2f} ({c(f[1],'lang','B')})" if pu else '  (muy pocos casos)'))
    g=[f for f in ok if min(sum(q['lote']==k for q in sel('y',f[1])) for k in(1,2))>=8];rank=lambda x:np.argsort(np.argsort(x));print('  acuerdo de orden entre los 8 previos y los 12 nuevos: rho %.2f con %d letras'%(np.corrcoef(rank([f[7][0][0] for f in g]),rank([f[7][1][0] for f in g]))[0,1],len(g)),[NOM.get(f[1],f[1]) for f in g])
    pickle.dump([(f[0],f[1],f[2],f[5],f[3]) for f in F],open(D_+'mapa.pkl','wb'))
