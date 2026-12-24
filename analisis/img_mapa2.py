"""EXPLORATORIO (seccion 12): intentos de tumbar los hallazgos de img_mapa.py. Salida: r34.txt"""
from img_mapa import *
rg=np.random.default_rng(34);se=lambda q:q['w'][1] if len(q['w'])>1 else '-'
def perm(z1,z2,N=3000):
    z=[q for q in z1+z2 if np.isfinite(q['Dnuc'])];y=np.array([q['Dnuc'] for q in z]);g=np.array([q in z1 for q in z]) if 0 else np.r_[np.ones(sum(np.isfinite(q['Dnuc']) for q in z1),bool),np.zeros(sum(np.isfinite(q['Dnuc']) for q in z2),bool)];f=np.array([q['f'] for q in z]);I=[np.flatnonzero(f==k) for k in np.unique(f)]
    def e(g):
        s=w=0
        for i in I:
            a,b=g[i].sum(),(~g[i]).sum()
            if a and b:k=a*b/(a+b);s+=k*(y[i][g[i]].mean()-y[i][~g[i]].mean());w+=k
        return s/w
    o=e(g);k=0
    for _ in range(N):
        h=g.copy()
        for i in I:h[i]=g[rg.permutation(i)]
        k+=abs(e(h))>=abs(o)-1e-12
    return (k+1)/(N+1)
def sin1(z1,z2):
    l=[]
    for f in range(len(PG)):
        a,b=[q for q in z1 if q['f']!=f],[q for q in z2 if q['f']!=f];r=dif(a,b)[0];l.append((r[0],ic(r)[0],ic(r)[1],PG[f]))
    return f"sin un folio: de {min(l)[0]:+.2f} (sin {min(l)[3]}) a {max(l)[0]:+.2f} (sin {max(l)[3]}); IC95 que incluyen 0: {sum(x[1]<0<x[2] for x in l)} de {len(l)}"
print('== A. y|l + k,t frente a y|l + bajas');z=sel('y','l');K=[q for q in z if se(q) in 'kt'];B=[q for q in z if se(q) in 'oeaCS']
print(' ',{m:t(dif(K,B,m)[0]) for m in('Dnuc','Dmin','caja','euc','cen')},'p perm',round(perm(K,B),4));print(' ',sin1(K,B))
for nm,k,vs in(('lote','lote',(1,2)),('mano','mano','235')):
    for v in vs:
        r,a,b=dif([q for q in K if q[k]==v],[q for q in B if q[k]==v]);print(f"   {nm} {v}: {t(r) if a and b else '-'} n {a}/{b}")
for s in('C','S','o'):r,a,b=dif([q for q in K if se(q)=='k'],[q for q in B if se(q)==s]);print(f"   lk - l{NOM.get(s,s)}: {t(r)} n {a}/{b}")
r,n=reg(K+B,'Dnuc',[lambda q:float(se(q) in 'kt'),lambda q:q['pos'],lambda q:len(q['w'])],('f',));print('   ajustando posicion en el renglon y longitud de palabra',t(r[0]),'n',n)
lm=lambda z:{l:[q['Dnuc'] for q in z if q['L']==l and np.isfinite(q['Dnuc'])] for l in {q['L'] for q in z}}
k_,b_=lm(K),lm(B);co=sorted(l for l in set(k_)&set(b_) if k_[l] and b_[l]);d=np.array([np.mean(k_[l])-np.mean(b_[l]) for l in co]);w=np.array([len(k_[l])*len(b_[l])/(len(k_[l])+len(b_[l])) for l in co]);i=rg.integers(0,len(co),(2000,len(co)));print('   dentro del mismo renglon',t(np.r_[(w*d).sum()/w.sum(),(w*d)[i].sum(1)/w[i].sum(1)]),'renglones con ambos',len(co))
print('   sin y|lk, y|l - y|o:',t(dif([q for q in z if se(q)!='k'],sel('y','o'))[0]),'| todo y|l - y|o:',t(dif(z,sel('y','o'))[0]))
print('\n== B. ¿el estrechamiento desaparece tras n,r solo ante horcas, o ante cualquier letra? diferencia con x|o')
for a in('y','l','nr'):
    print('  tras',a,' | '.join(f"{NOM.get(b,b) if len(b)==1 else b} {t(r[0])} n {sum(q['b'] in b for q in sel(a,b))}" for b in('k','tpf','l','q','d','a','C','S') if len(sel(a,b))>=5 for r,n in [reg(sel(a,b+'o'),'Dnuc',[lambda q:float(q['b']!='o')])]))
print('  interaccion (extra tras n,r respecto a y):',' | '.join(f"{NOM.get(b,b) if len(b)==1 else b} {t(r[1])}" for b in('ktpf','a','C','S','d','q','l') if len(sel('nr',b))>=5 for r,n in [reg(sel('ynr',b+'o'),'Dnuc',[lambda q:float(q['b']!='o'),lambda q:float(q['b']!='o' and q['a'] in 'nr')])]))
z=sel('nr','ktpf');o=sel('nr','o');print('  casos x|horca tras n,r:',[(q['p'],q['n'],q['ant'],q['w'],round(q['Dnuc'],2),q['e']) for q in z])
l=[]
for f in range(len(PG)):
    r,n=reg([q for q in sel('ynr','ktpfo') if q['f']!=f],'Dnuc',[lambda q:float(q['b']!='o'),lambda q:float(q['b']!='o' and q['a'] in 'nr')]);l.append((r[1][0],ic(r[1])[0],PG[f]))
print('  interaccion de horcas sin un folio: de',min(l),'a',max(l))
print('  solo seguros',t(reg([q for q in sel('ynr','ktpfo') if q['e']==1],'Dnuc',[lambda q:float(q['b']!='o'),lambda q:float(q['b']!='o' and q['a'] in 'nr')])[0][1]),'| distancia minima entre tintas, horca - o: tras y',t(dif(sel('y','ktpf'),sel('y','o'),'euc')[0]),'tras n,r',t(reg(sel('nr','ktpfo'),'euc',[lambda q:float(q['b']!='o')])[0][0]))
print('\n== C. ¿es mas plana la escala en A que en B? media del estrechamiento frente a y|o');G='ktsqdCS'
for k,vs in(('lang','AB'),('mano','1235')):
    for v in vs:
        zz=[q for q in Q if q['a']=='y' and q['b'] in G+'o' and q[k]==v];r=np.mean([reg(zz,'Dnuc',[lambda q,b=b:float(q['b']==b) for b in G if any(x['b']==b for x in zz)],('f',))[0]],0).mean(0);print(f"   {k} {v}: {t(r)}")
r,n=reg([q for q in Q if q['a']=='y' and q['b'] in G+'o'],'Dnuc',[lambda q,b=b:float(q['b']==b) for b in G]+[lambda q:float(q['b']!='o' and q['lang']=='A')],('f',));print('   menos estrechamiento en A que en B (misma letra):',t(r[-1]))
print('\n== D. ¿coincide el mapa con las uniones que mas veces se escriben SIN espacio? 20 folios');C0=Counter();C1=Counter()
for s in('','l2/'):
    for q in pickle.load(open(D_+s+'hu.pkl','rb'))[1]:
        if q['a']=='y' and not q['malo'] and q['e']!=3:(C0 if q['e']==0 else C1)[q['b']]+=1
M=[(f[0],f[1],f[3][0]) for f in [(x[0],x[1],x[2],x[4]) for x in pickle.load(open(D_+'mapa.pkl','rb'))] if C1[f[1]]>=8 or f[1]=='f'];sh=[C0[b]/(C0[b]+C1[b]) for _,b,_ in M];rk=lambda x:np.array([np.mean([(u<v)+.5*(u==v) for u in x]) for v in x])
print('   sin espacio:',{NOM.get(b,b):f"{s:.0%} ({C0[b]}/{C0[b]+C1[b]})" for (_,b,_),s in zip(M,sh)});print('   rho (hueco, sin espacio): %.2f con %d letras; sin k %.2f'%(np.corrcoef(rk([m[0] for m in M]),rk(sh))[0,1],len(M),(lambda i:np.corrcoef(rk([M[j][0] for j in i]),rk([sh[j] for j in i]))[0,1])([j for j in range(len(M)) if M[j][1]!='k'])))
print('\n== E. dentro de la misma forma: a frente a o, ajustado por letra anterior y folio');r,n=reg(sel('ynrlsd','ao'),'Dnuc',[lambda q:float(q['b']=='a')]);print('   a - o',t(r[0]),'n',n,'| anchos del cuerpo a/o',[round(np.nanmedian([q['anN'] for q in Q if q['b']==b]),2) for b in 'ao'])
print('\n== F. o + l sola');print('  ',Counter((q['ant'],'dudoso' if q['e']==2 else 'seguro') for q in sel('o','l') if se(q)=='-').most_common(20))
print('\n== G. rasgo alto a la izquierda: distancia minima entre tintas (euc) frente a x|o; tras n,r y tras y')
for a in('y','nr'):print('  tras',a,' | '.join(f"{b if len(b)>1 else NOM.get(b,b)} {t(reg(sel(a,b+'o'),'euc',[lambda q:float(q['b']!='o')])[0][0])}" for b in('ktpf','l','q','d','a','C')))
