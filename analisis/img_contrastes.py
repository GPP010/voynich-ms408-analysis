"""Fase 2 del segundo prerregistro (H12): aplica al lote nuevo los contrastes sellados. Salida: r30.txt"""
import pickle,sys,os,numpy as np
from collections import Counter,defaultdict
from img_alinea import S
from voy import load,compact
R,J,Z,med=pickle.load(open(S+'hu.pkl','rb'));NB=2000;rg=np.random.default_rng(408)
VAR=dict(f58r='A',f1r='A',f56r='A',f8r='A',f21v='A',f99v='A',f76r='B',f75r='B',f104r='B',f108r='B',f111r='B',f48v='B');PG=list(VAR)
M=('Dnuc','Dmin','Dtot')
def limpia(J):
    o=[]
    for q in J:
        if q['e']==3 or '?' in(q['a'],q['b']) or q['malo']: continue
        q=dict(q);q['g']={m:q[m]/q['W'] for m in M};o.append(q)
    return o
Q=limpia(J);LI=sorted({(q['p'],q['n']) for q in Q});IX={l:i for i,l in enumerate(LI)};nL=len(LI);LP=np.array([l[0] for l in LI])
for q in Q:q['L']=IX[q['p'],q['n']]
def pesos(modo='renglon',nb=NB):
    W=np.zeros((nL,nb))
    if modo=='renglon':
        for p in PG: i=np.flatnonzero(LP==p);W[i]=rg.multinomial(len(i),np.ones(len(i))/len(i),nb).T
    else:
        w=rg.multinomial(len(PG),np.ones(len(PG))/len(PG),nb).T
        for j,p in enumerate(PG): W[LP==p]=w[j]
    return np.c_[np.ones(nL),W]            # columna 0 = datos tal cual
W0=pesos();WF=pesos('folio')
CO={'C1 y|k - y|o':('y','k','y','o'),'C2 y|l - y|o':('y','l','y','o'),'C3 y|a - y|o':('y','a','y','o'),'C4 n|a - n|o':('n','a','n','o'),'C5 o|l - y,r,l|l':('o','l','yrl','l'),'S1 y|q - y|o':('y','q','y','o'),'S2 y|ch,sh - y|o':('y','CS','y','o')}
esp=[q for q in Q if q['e'] in(1,2)];intra=[q for q in Q if q['e']==0]
def suma(Qs,m,W):
    """suma y recuento por folio con pesos de renglon: (folios, remuestreos)"""
    x=np.zeros((nL,2))
    for q in Qs:
        v=q['g'][m]
        if np.isfinite(v): x[q['L']]+=(v,1)
    s=np.zeros((len(PG),W.shape[1]));n=s.copy()
    for j,p in enumerate(PG): i=LP==p;s[j]=x[i,0]@W[i];n[j]=x[i,1]@W[i]
    return s,n
def base(b,m,W): # hueco medio dentro de palabra ante la letra b (todo el lote)
    s,n=suma([q for q in intra if q['b'] in b],m,W);return s.sum(0)/n.sum(0)
def dif(c,m,W,E=esp,pg=None,incr=False):
    a1,b1,a2,b2=CO[c];f=lambda a,b:suma([q for q in E if q['a'] in a and q['b'] in b],m,W);s1,n1=f(a1,b1);s2,n2=f(a2,b2)
    k=np.array([pg is None or p in pg for p in PG]);s1,n1,s2,n2=(z[k] for z in(s1,n1,s2,n2))
    with np.errstate(all='ignore'):
        w=np.where((n1>0)&(n2>0),n1*n2/np.maximum(n1+n2,1),0);d=np.where(w>0,s1/np.maximum(n1,1e-9)-s2/np.maximum(n2,1e-9),0);r=(w*d).sum(0)/w.sum(0)
    if incr: r=r-(base(b1,m,W)-base(b2,m,W))
    return r,int(n1[:,0].sum()),int(n2[:,0].sum())
ic=lambda r,a=95:np.nanpercentile(r[1:],[(100-a)/2,100-(100-a)/2])
t=lambda r:f"{r[0]:+.2f} [{ic(r)[0]:+.2f},{ic(r)[1]:+.2f}]"
def dec(r):
    a,b=ic(r),ic(r,99);z=[]
    if b[1]<0:z.append('CONFIRMADO')
    elif a[1]<0:z.append('INDICIO')
    if a[0]>-.15 and a[1]<.15:z.append('SIN DIFERENCIA RELEVANTE')
    if a[0]>0:z.append('CONTRARIO')
    return ' + '.join(z) or 'NO CONCLUYENTE'
if __name__=='__main__':
    print('uniones',len(Q),'espacios',len(esp),'(dudosos',sum(q['e']==2 for q in esp),') intra',len(intra),'renglones',nL)
    print('\n== medias de los espacios por pareja (seguros+dudosos): n, dudosos, D_nuc, D_min, D_tot')
    for k in('yo','yk','yl','ya','yq','yC','yS','no','na','ol','rl','ll'):
        z=[q for q in esp if q['a']+q['b']==k];print(k,len(z),sum(q['e']==2 for q in z),*[f"{np.nanmean([q['g'][m] for q in z]):.2f}" for m in M],{v:sum(VAR[q['p']]==v for q in z) for v in 'AB'})
    print('\n== contrastes principales (D_nuc decide)');DEC={}
    for c in CO:
        r,n1,n2=dif(c,'Dnuc',W0);DEC[c]=dec(r);print(f"{c:<18} n {n1}/{n2}  D_nuc {t(r)} IC99 [{ic(r,99)[0]:+.2f},{ic(r,99)[1]:+.2f}] -> {DEC[c]}")
    conf=lambda k:'CONFIRMADO' in DEC[next(c for c in CO if c.startswith(k))];nul=lambda k:any(x in DEC[next(c for c in CO if c.startswith(k))] for x in('SIN DIF','CONTRARIO'))
    n3=sum(map(conf,('C1','C2','C3')));print('H12:','CONFIRMADA' if conf('C1') and (conf('C2') or conf('C3')) else 'PARCIAL' if n3==1 else 'REFUTADA' if nul('C1') and nul('C3') else 'NO CONCLUYENTE')
    print('\n== forma del trazo: tres medidas e incremento sobre dentro de palabra (D_nuc)')
    for c in CO:
        rn,rm,rt=(dif(c,m,W0)[0] for m in M);ri=dif(c,'Dnuc',W0,incr=True)[0];neg=lambda r:ic(r)[1]<0;nr=ic(rn)[0]>-.15 and ic(rn)[1]<.15
        v='SOLO FORMA' if (neg(rt) or neg(rm)) and nr else 'NO SOLO FORMA' if neg(rn) and neg(ri) else 'AMBIGUO'
        print(f"{c:<18} D_nuc {t(rn)} | D_min {t(rm)} | D_tot {t(rt)} | incremento {t(ri)} -> {v if dec(rn).startswith('CONF') or dec(rm).startswith('CONF') else '(sin confirmar) '+v}")
    print('\n== sensibilidad (D_nuc)');seg=[q for q in esp if q['e']==1]
    for c in CO:
        a=dif(c,'Dnuc',W0,seg);f=dif(c,'Dnuc',WF);v=[dif(c,'Dnuc',W0,pg=[p for p in PG if VAR[p]==x]) for x in 'AB'];l=[(dif(c,'Dnuc',W0[:,:1],pg=[p for p in PG if p!=o])[0][0],o) for o in PG]
        print(f"{c:<18} solo seguros n {a[1]}/{a[2]} {t(a[0])} IC99 [{ic(a[0],99)[0]:+.2f},{ic(a[0],99)[1]:+.2f}] | folios enteros {t(f[0])} | A n {v[0][1]}/{v[0][2]} {t(v[0][0]) if v[0][1] else '-'} | B n {v[1][1]}/{v[1][2]} {t(v[1][0])} | sin un folio: de {min(l)[0]:+.2f} ({min(l)[1]}) a {max(l)[0]:+.2f} ({max(l)[1]})")
    print('\n== por folio, D_nuc: diferencia (n1/n2)')
    for c in list(CO)[:5]: print(c,' '.join(f"{p}:{r[0]:+.2f}({a}/{b})" for p in PG for r,a,b in [dif(c,'Dnuc',W0[:,:1],pg=[p])] if a and b))
    # ---- 8a dentro de palabra
    print('\n== 8a. dentro de palabra: efecto de la letra derecha frente a o, ajustado por letra izquierda y folio (D_nuc)')
    def ocho(Qs,m='Dnuc'):
        Qs=[q for q in Qs if np.isfinite(q['g'][m])];rs=sorted({q['b'] for q in Qs}-{'o'});ls=sorted({q['a'] for q in Qs});ps=PG;K=len(rs)+len(ls)+len(ps);X=np.zeros((len(Qs),K));y=np.array([q['g'][m] for q in Qs])
        for i,q in enumerate(Qs):
            if q['b']!='o':X[i,rs.index(q['b'])]=1
            X[i,len(rs)+ls.index(q['a'])]=1;X[i,len(rs)+len(ls)+ps.index(q['p'])]=1
        L=np.array([q['L'] for q in Qs]);A=np.zeros((nL,K,K));B=np.zeros((nL,K))
        for i in range(nL): j=L==i;A[i]=X[j].T@X[j];B[i]=X[j].T@y[j]
        P=np.linalg.pinv;o=np.array([P(np.tensordot(w,A,1),rcond=1e-9)@(w@B) for w in W0.T]);return {b:o[:,rs.index(b)] for b in 'kla'},Counter(q['b'] for q in Qs)
    r8,n8=ocho([q for q in intra if q['b'] in 'klao']);[print(' ',b,'n',n8[b],'frente a o n',n8['o'],t(r8[b]),'-> componente caligrafico' if ic(r8[b])[1]<0 else '-> no se ve') for b in 'kla']
    x=np.array([q['g']['Dnuc'] for q in intra if q['b']=='o' and np.isfinite(q['g']['Dnuc'])]);print('  margen: hueco medio ante o dentro de palabra %.2f, media general intra %.2f'%(x.mean(),np.nanmean([q['g']['Dnuc'] for q in intra])))
    # ---- 8b segun la palabra
    print('\n== 8b. misma letra delante y mismos dos primeros signos detras, mismo folio (D_nuc)')
    fr={v:Counter(compact(k.w) for k in load()[0] if k.unit=='P' and k.lang==v and k.page not in VAR) for v in 'AB'};G=defaultdict(list)
    for q in esp:
        w=''.join(R[q['u']]['G'][q['j']:q['nw']])
        if '?' in w or not np.isfinite(q['g']['Dnuc']): continue
        G[q['p'],q['a'],w[:2]].append((w,q['g']['Dnuc'],q['L'],np.log(fr[VAR[q['p']]][w]+1)))
    cel=[]
    for k in sorted(G):
        c=Counter(z[0] for z in G[k]);z=[a for a in G[k] if c[a[0]]>1]
        if len({a[0] for a in z})>1: cel.append(z)
    y=np.concatenate([[a[1] for a in z] for z in cel]);g=np.concatenate([[i]*len(z) for i,z in enumerate(cel)]);wd=np.unique([f"{i}|{a[0]}" for i,z in enumerate(cel) for a in z],return_inverse=True)[1]
    y=y-(np.bincount(g,y)/np.bincount(g))[g];nw=np.bincount(wd);st=lambda y:(np.bincount(wd,y)**2/nw).sum()
    o=st(y);ps=0;fin=np.cumsum(np.bincount(g));orden=np.arange(len(y));nul_=[]
    for _ in range(5000): p=np.lexsort((rg.random(len(y)),g));nul_.append(st(y[p]))
    p=(1+sum(v>=o-1e-12 for v in nul_))/5001;tot=(y**2).sum();print(f"  identidad: {len(cel)} grupos, {len(nw)} palabras-grupo, {len(y)} espacios; varianza explicada {o/tot:.3f}, esperada al azar {np.mean(nul_)/tot:.3f}, p={p:.4f}")
    T=[(i,a[1],a[2],a[3]) for i,k in enumerate(sorted(G)) for a in G[k]];gi=np.array([a[0] for a in T]);yy,ll,xx=(np.array([a[j] for a in T]) for j in(1,2,3))
    def pend(w):
        n=np.bincount(gi,w);n=np.maximum(n,1e-9);a=xx-(np.bincount(gi,w*xx)/n)[gi];b=yy-(np.bincount(gi,w*yy)/n)[gi];return (w*a*b).sum()/(w*a*a).sum()
    s=np.array([pend(W0[ll.astype(int),j]) for j in range(W0.shape[1])]);u=len({gi[i] for i in range(len(gi)) if np.ptp(xx[gi==gi[i]])>0})
    print(f"  pendiente por unidad de ln(frecuencia+1): {s[0]:+.3f} IC95 [{ic(s)[0]:+.3f},{ic(s)[1]:+.3f}] IC99 [{ic(s,99)[0]:+.3f},{ic(s,99)[1]:+.3f}]; {len(T)} espacios, {u} grupos informativos")
    dep=p<.01 or ic(s,99)[0]>0 or ic(s,99)[1]<0;ind=p>.05 and ic(s)[0]>-.05 and ic(s)[1]<.05;print('  ->','DEPENDE DE LA PALABRA' if dep else 'NO DEPENDE DE FORMA APRECIABLE' if ind else 'NO CONCLUYENTE')
    pickle.dump(dict(W0=W0),open(S+'pesos.pkl','wb'))
