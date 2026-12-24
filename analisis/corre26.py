"""Seccion 26, medidas selladas del Voynich. Uso: corre26.py plantas | orden | pico"""
import sys
from multiprocessing import Pool
def efecto(a):
    """parejas señuelo con k palabras de la pagina de Botanica metidas en la de Farmaceutica: efecto medido"""
    from potencia26 import random,senuelo,P7,AMP,B,F,EST,VETA,Vocab,np
    m,k,s=a;r=random.Random(f'ef{a}');P=senuelo(r,P7 if m=='firmes' else AMP);G={q:list(x) for q,x in F.items()}
    for h,q in P:
        for w in r.sample(sorted(set(B[h])),k):G[q][r.randrange(len(G[q]))]=w
    return a,Vocab(B,G,1,0).prueba(P,EST,np.random.default_rng(s),400,VETA)[0]
def plantas():
    from potencia26 import B,F,EST,VETA,P7,AMP,FIRMES,DUDOSAS,Vocab,rotulos,tabla_rot,prueba_rot,np,defaultdict,ok,frec
    g=np.random.default_rng(26);R,_=rotulos();V=Vocab(B,F);VK=[(h,k) for h,q,k,*_ in FIRMES+DUDOSAS];T=tabla_rot(R,B);F3=[(h,k) for h,_,k,*_ in FIRMES if h in B];A8=[(h,k) for h,_,k,*_ in FIRMES+DUDOSAS if h in B];res={}
    print('== paginas: palabras compartidas (peso -ln frecuencia), menos paginas al azar del mismo bloque y mano, descontado el parecido de signos')
    for n,P in(('firmes',P7),('todas',AMP)):e,p,sd=V.prueba(P,EST,g,20000,VETA);res['paginas '+n]=p;print(f'  {n:7} {len(P)} parejas: efecto {e:.2f} (azar ±{sd:.2f}), p = {p:.4f}')
    print('== rotulo del fragmento frente al texto de la pagina de Botanica')
    for n,P in(('firmes',F3),('todas',A8)):e,p,m=prueba_rot(T,P,EST,g,20000,VK);res['rotulos '+n]=p;print(f'  {n:7} {m} rotulos: efecto {e:.2f}, p = {p:.4f}')
    o=sorted(res.values());h=all(False for _ in ());pas=[];v=sorted(res,key=res.get)
    for i,k in enumerate(v):
        if res[k]<=.05/(4-i):pas.append(k)
        else:break
    print('VEREDICTO:','PARECIDO DE CONTENIDO en '+', '.join(pas) if pas else 'INDICIO en '+', '.join(k for k in v if res[k]<=.05) if o[0]<=.05 else 'NO SE VE')
    with Pool(8) as p:Z=p.map(efecto,[(m,k,s) for m in('firmes','todas') for k in(0,1,2,3,4,5) for s in range(60)],chunksize=4)
    for m,P in(('firmes',P7),('todas',AMP)):e=V.prueba(P,EST,g,8000,VETA)[0];print(f'  cota {m}: % de simulaciones con k palabras por planta que quedan por debajo de lo visto:',{k:round(100*np.mean([x<=e for (a,b,_),x in Z if a==m and b==k])) for k in range(6)})
    print('== informan');W=Vocab(B,F,1,1);S0=Vocab(B,F,0,0)
    for n,P in(('firmes',P7),('todas',AMP)):print(f'  {n}: con palabras a un signo p = {W.prueba(P,EST,g,8000,VETA)[1]:.3f} | sin descontar signos p = {S0.prueba(P,EST,g,8000,VETA)[1]:.3f} | solo el mismo cuaderno',end=' ')or print('p = %.3f'%V.prueba(P,cuad(EST),g,8000,VETA)[1])
    print('  firmes, quitando cada pareja: p',{h:round(V.prueba([x for x in P7 if x[0]!=h],EST,g,8000,VETA)[1],3) for h,_ in P7})
    print('  puesto de cada pareja entre las paginas de su bloque (1 = la mas parecida):',{f'{h}-{q}':f"{1+sum(V.M[V.ih[x],V.iq[q]]>V.M[V.ih[h],V.iq[q]] for x in B if EST[x]==EST[h])} de {sum(EST[x]==EST[h] for x in B)}" for h,q in P7})
    print('  rotulos firmes, puesto:',{f'{h}-{k} {R[k]}':f"{1+sum(T[k][x]>T[k][h] for x in B if EST[x]==EST[h])}" for h,k in F3 if k in T});print('  rotulos dudosos, puesto:',{f'{h}-{k} {R[k]}':f"{1+sum(T[k][x]>T[k][h] for x in B if EST[x]==EST[h])} de {sum(EST[x]==EST[h] for x in B)}" for h,k in A8 if k in T and (h,k) not in F3})
    c,_=frec(list(B.values())+list(F.values()));[print(f'  {h}-{q}: comparten',sorted(((w,c[w]) for w in set(B[h])&set(F[q]) if c[w]<=25),key=lambda z:z[1])) for h,q in P7]
    from textos25 import voy_marg;H5=defaultdict(list);[H5[l['page']].extend(w for w in l['ws'] if ok(w)) for l in voy_marg('B') if l['sec']=='H5'];T5=tabla_rot({k:R[k] for k in(61,54) if k in R},H5);print('  f48r y f48v (B, mano 5), rotulo frente a las paginas de Botanica de esa mano:',{k:{h:round(x,1) for h,x in z.items()} for k,z in T5.items()},{k:R.get(k) for k in(61,54)})
def cuad(EST):
    from textos25 import corpus;f={l['page']:l['fold'][0]+EST[l['page']] for l in corpus('A') if l['page'] in EST};return f
def hoja_o(a):
    from orden26 import hace,vocab,indice,MODOS
    v,h=a;L=hace('voynich',v,0);voc=vocab('voynich',v,0,L);L=[l for l in L if l['fold']!=h];return a,[indice(L,voc,k) for k in(MODOS if h is None else MODOS[:1])]
def orden():
    from orden26 import hace,MODOS,MOD26,INT,pickle,np,MODN
    C=pickle.load(open(INT+'cal26o.pkl','rb'));J=[(v,h) for v in 'ABU' for h in [None]+sorted({l['fold'] for l in hace('voynich',v,0)})]
    with Pool(8) as p:Z=dict(p.map(hoja_o,J,chunksize=1))
    ver={}
    for v in 'ABU':
        b=Z[v,None];H=np.array([z[0][0] for (w,h),z in Z.items() if w==v and h]);n=len(H);e=np.sqrt((n-1)/n*((H-H.mean())**2).sum());q=lambda m,p,i=0:float(np.percentile([o[i] for (a,w,_),o in C if a==m and w==v],p));x=b[0][0]
        ver[v]='SIN ORDEN PROPIO' if x<min(q('nbpc',2.5),q('nbc',2.5)) else 'CON ORDEN PROPIO' if x>q('pag',97.5) else 'SIN DECIDIR'
        print(f'== {v} ({n} hojas): orden propio {x:.2f} ± {e:.2f} -> {ver[v]} | vistas, esperadas; inverso vistas, esperadas',np.round(b[0][1:],0),'|',{k:round(z[0],2) for k,z in zip(MODOS[1:],b[1:])});print('   ',{MODN[m]:f"{q(m,50):.2f} ({q(m,2.5):.2f} a {q(m,97.5):.2f})" for m in MOD26})
    print('VEREDICTO:',{'SIN ORDEN PROPIO':'CONFIRMADO en texto no usado','CON ORDEN PROPIO':'NO CONFIRMADO'}.get(ver['U'],'SIN DECIDIR'));pickle.dump((Z,ver),open(INT+'voy26o.pkl','wb'))
def hoja_p(a):
    from pico26 import mide26,corpus
    v,h=a;return a,mide26([l for l in corpus(v) if l['fold']!=h])
def pico():
    from pico26 import mide26,desglosa,corpus,INT,pickle,np,MODN,CLA,MED,Counter,defaultdict
    C=pickle.load(open(INT+'cal26p.pkl','rb'));J=[(v,h) for v in 'AB' for h in [None]+sorted({l['fold'] for l in corpus(v)})]
    with Pool(8) as p:Z=dict(p.map(hoja_p,J,chunksize=1))
    ZN={(0,):'mismo renglon',(2,):'cruza el salto',(0,1,2,3):'todo'};DN={(0,):'seguidas',(1,):'una en medio',(0,1):'1-2',(2,):'3-5'};out={}
    for v in 'AB':
        M=Z[v,None];H=[m for (w,h),m in Z.items() if w==v and h];n=len(H);print(f'== {v}')
        for q in MED+[('corte',c) for c in CLA]:
            x=np.array([h[q] for h in H]);e=float(np.sqrt((n-1)/n*((x-x.mean())**2).sum()));P=lambda m,p:float(np.percentile([o[q] for (a,w,_),o in C if a==m and w==v],p));t=P('pag',97.5);out[v,q]=(M[q],e,t);r='MAS QUE LAS COSTUMBRES' if M[q]-1.96*e>0 and M[q]>t else 'no supera'
            print(f"  {q[0]:11} {(DN[q[1]]+', '+ZN[q[2]]) if q[0]!='corte' else q[1]+': renglon menos salto':34} {M[q]:5.2f} ± {e:.2f} | n {M['_n'][q] if q in M['_n'] else ''} | costumbres {P('pag',50):.2f} (hasta {t:.2f}) | Celso {P('celso',50):.2f}, recetario {P('cocina',50):.2f}, bloques/pag {P('nbpc',50):.2f}, Timm {P('timm',50):.2f} -> {r}")
        k=out[v,('corte','todas')];s=out[v,('todas',(0,1),(2,))];print('  VEREDICTO del salto:','LO CORTA' if k[0]-1.96*k[1]>0 and s[0]<=s[2] else 'LO CRUZA' if s[0]-1.96*s[1]>0 and s[0]>s[2] else 'SIN DECIDIR')
        _,ev=desglosa(corpus(v),1)
        for nom in('todas','parecidas','frecuentes'):
            for d in(1,2):
                E=[e for e in ev if e[0]==nom and e[2]==d];c=Counter((e[4],e[6]) for e in E);print(f'  {nom}, distancia {d}: {len(E)} casos, {len(c)} tipos, {len({e[8] for e in E})} paginas; por lugar',dict(Counter(e[3] for e in E)),'| mas vistas:',[f'{a} {b} ×{k}' if a!=b else f'{a} ×{k}' for (a,b),k in c.most_common(18)])
    pickle.dump((Z,out),open(INT+'voy26p.pkl','wb'))
if __name__=='__main__':{'plantas':plantas,'orden':orden,'pico':pico}[sys.argv[1]]()
