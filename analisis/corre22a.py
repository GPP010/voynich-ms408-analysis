"""Partes 1 y 2 selladas. Uso: enlace | comienzo | cierre"""
from cierre22 import *
ic=lambda v:'(%.2f a %.2f)'%tuple(v)
def enlace():
    P=parrafos();rg=np.random.default_rng(22);SEL={'todo':lambda p:True,'Currier A':lambda p:p['lang']=='A','Currier B':lambda p:p['lang']=='B','mano 1':lambda p:p['mano']=='1','mano 2':lambda p:p['mano']=='2','mano 3':lambda p:p['mano']=='3'};sal={}
    for li in(False,True):
        E=parejas(P,li);S,_=tablas_cv(P,E);print('== FUERZA DEL ENLACE final -> comienzo (1 = como la tabla de dentro del renglon)','SIN MARCAS DE MARGEN' if li else 'TAL CUAL')
        for g,s in SEL.items():o,B,n=mide(P,E,S,rg,s);r,i,v=veredicto(o,B);sal[li,g]=(o,B,n);print(f'  {g:10}',' | '.join(f'{k} {o[k]:.2f} {ic(np.percentile(B[k],(2.5,97.5)))} n={n[k]}' for k in o),f'|| entre renglones / dentro {r:.2f} {ic(i)} -> {v}')
    pickle.dump(sal,open('intermedios/enlace22.pkl','wb'));print('== CONTROL: barajar que renglon sigue a cual dentro del parrafo (informacion o parecido por encima del azar, p)');X=pares(P)
    for v in 'AB':
        ER=[x for x in X['entre renglones'] if P[x[0]]['lang']==v];g=Counter(x[0] for x in ER);D_=defaultdict(list);[D_[x[0]].append(x) for x in X['dentro']];DE=[x for q,n in g.items() for x in [D_[q][i] for i in rg.permutation(len(D_[q]))[:n]]]
        for n,Y in(('entre renglones',ER),('dentro, igual numero',DE)):R,m=baraja_renglones(Y,rg);print(f'  {v} {n:22} n={m}',' | '.join(f'{k}: {x[0]:+.4f} (p {x[1]:.3f})' for k,x in R.items()))
        o,z,p,n=vecinos([p for p in P if p['lang']==v],rg);print(f'  {v} palabras compartidas entre renglones a distancia 1, 2, 3 o mas: {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}; al azar {z[0]:.4f}; p={p:.3f} ({n} parrafos)')
def comienzo():
    P=parrafos();F=filas(P);rg=np.random.default_rng(23);res={}
    for nom,f in(('qo-',lambda w:w[0]=='q'),('o+galaza',lambda w:fina(w)=='o+galaza')):
        print('==',nom,'% por sitio:',SIT)
        for g,s in GRP.items():r,B,i,c=permiso(P,F,s,f,rg);res[nom,g]=(r,B);print(f'  {g:6}',' '.join(f'{x:5.1f}' for x in r),f'| indice 0 = tras consonante, 1 = tras -y: {i:.2f} {ic(c)} -> {dic_permiso(r,B,i,c)} | comienzo / tras consonante {r[1]/r[3]:.2f} {ic(np.percentile(B[:,1]/B[:,3],(2.5,97.5)))} | abre parrafo - comienzo {r[0]-r[1]:+.1f} {ic(np.percentile(B[:,0]-B[:,1],(2.5,97.5)))}')
    for g,s in GRP.items():
        U,t=cuenta_clases(P,F,s);r=t(U);H=sorted({k for k in U},key=str);es_=defaultdict(list);[es_[k[0]].append(k) for k in H];B=[t(U,Counter(v[i] for v in es_.values() for i in rg.integers(0,len(v),len(v)))) for _ in range(300)];d=np.array([b[1]-b[2] for b in B]);d0=np.array([b[0]-b[2] for b in B]);res['clases',g]=(r,d,d0);print(f'== CLASES {g}: interior | cambio en el resto de comienzos (IC 90 %) | cambio al abrir parrafo')
        for i in np.argsort(-(r[1]-r[2])):print(f'   {KF[i]:11} {r[2][i]:5.1f} | {r[1][i]-r[2][i]:+5.1f} ({np.percentile(d[:,i],5):+.1f} a {np.percentile(d[:,i],95):+.1f}) | {r[0][i]-r[2][i]:+5.1f} ({np.percentile(d0[:,i],5):+.1f} a {np.percentile(d0[:,i],95):+.1f})')
        for si in('comienzo de renglon','abre parrafo'):
            L,n=formas(P,F,s,si);k=sum(1 for x in L if x[1][0]>x[1][1]);print(f'  FORMAS confirmadas en las dos mitades, {si} (n={n:.0f}), vistas/esperadas: ganan',' '.join(f'{w} {a:.0f}/{e:.0f}' for w,(a,e) in L[:k][:22]),'|| pierden',' '.join(f'{w} {a:.0f}/{e:.0f}' for w,(a,e) in L[k:][::-1][:16]))
    pickle.dump(res,open('intermedios/comienzo22.pkl','wb'))
def cierre():
    P=parrafos();O=fines(P);rg=np.random.default_rng(24);D4=lambda x:'(d)' if x[2][:3]=='(d)' else x[2];sal={}
    for nom,f in(('-m',esm),('-ly,-ldy',esl)):
        for el in(True,False):
            U=cubo_f(O,f,el);V=cubo_f(O,f,el,D4);T_={k:tasa(U,k) for k in POS};print(f"== {nom} {'entre palabras que podrian llevarla' if el else 'entre todas'}:",' | '.join(f'{k} {100*v[0]/v[1]:.1f} % ({v[0]:.0f}/{v[1]:.0f})' for k,v in T_.items()));ba=compara(U,POS[2],POS[1],rg);bd=compara(V,POS[2],'(d)',rg,estr=False);ca=compara(U,POS[3],POS[1],rg);dc=compara(V,'(d)',POS[3],rg,estr=False)
            print(f'   parrafo/renglon {ba[0]:.2f} {ic(ba[1])} | parrafo/etiquetas+radios+circulos {bd[0]:.2f} {ic(bd[1])} | dibujo/renglon {ca[0]:.2f} {ic(ca[1])} | etiquetas+radios+circulos/dibujo {dc[0]:.2f} {ic(dc[1])} -> {lectura(ba,bd,ca)}');sal[nom,el]=({k:v for k,v in T_.items()},ba,bd,ca,{k:[tasa(U,k,Counter(h)) for h in []] for k in POS})
            for g in 'AB':
                X=[x for x,p in zip(O,O) if (x[0][0] in 'HP' and x[0][1]=='1')==(g=='A') and x[2] in POS[1:3]];Y=cubo_f(X,f,el);a,b=tasa(Y,POS[2]),tasa(Y,POS[1]);z=compara(Y,POS[2],POS[1],rg);print(f"     {'mano 1' if g=='A' else 'demas manos'}: parrafo {100*a[0]/a[1]:.1f} % renglon {100*b[0]/b[1]:.1f} % razon {z[0]:.2f} {ic(z[1])}")
        for b,Y in largo(O,rg,f).items():a,c=tasa(Y,POS[2]),tasa(Y,POS[1]);z=compara(Y,POS[2],POS[1],rg);print(f'   renglon {b:6}: fin de parrafo {a[0]:.0f}/{a[1]:.0f} ({100*a[0]/max(a[1],1):.1f} %) | fin de renglon {c[0]:.0f}/{c[1]:.0f} ({100*c[0]/max(c[1],1):.1f} %) | razon {z[0]:.2f} {ic(z[1])}')
    print('== OTRO CIERRE PROPIO DEL PARRAFO (frente a los demas finales de renglon; vistas/esperadas en las dos mitades)');F2=[]
    for q,p in enumerate(P):
        for j,l in enumerate(p['L']):
            w=l['ws'][-1]
            if len(l['ws'])>=3 and ok(w):F2.append((q,'fin' if j==len(p['L'])-1 and p['ci'] else 'interior',w))
    for n,tr in(('ultimo signo',lambda w:w[-1]),('dos ultimos',lambda w:w[-2:]),('tres ultimos',lambda w:w[-3:]),('primer signo',lambda w:w[0]),('palabra',lambda w:w),('largo',lambda w:str(min(len(w),9)))):
        L,_=formas(P,F2,lambda p:True,'fin',tr);print(f'  {n:13}',' '.join(f'{w} {a:.0f}/{e:.0f}' for w,(a,e) in L) or 'nada confirmado')
if __name__=='__main__':import pickle;{'enlace':enlace,'comienzo':comienzo,'cierre':cierre}[sys.argv[1]]()
