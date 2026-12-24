"""Seccion 16: veredicto sellado, sensibilidades y secundarias. Salida r56.txt"""
from habitos16 import *
import pickle
fm=lambda m:' | '.join(f"{h} {v['y']}/{v['n']} (esp {v['e']:.1f}) d={v['d']:+.2f}±{v['se']:.2f}" for h,v in m.items())
def caso(nm,O,L=lambda x:x[0]=='L',P=lambda x:x[0]=='P',ver=1):
    M=Hab(O);l,p=M.mide(L),M.mide(P);v,i=veredicto(l,p);print(f"\n== {nm}: VEREDICTO {v} | conjunta L p={i['pL']:.3f} P p={omni(p)[1]:.4f} | Holm {({h:round(x,3) for h,x in i['holm'].items()})} | cambian {i['cambian']} | iguales {i['iguales']} | solos en L {i['solo_L']}")
    if ver:print('  L',fm(l));print('  P',fm(p));print('  bloque',{h:f'{a:+.2f}±{b:.2f}' for h,(a,b) in i['bloque'].items()})
    return M,l,p
if __name__=='__main__':
    O=casos();M,l,p=caso('PRINCIPAL',O)
    for g in('H2','B2','S3'):print('  ref',g,fm(M.mide(lambda x:x[0]==g)))
    tasa=lambda h,f:f"{100*np.mean([x[4] for x in O[h] if f(x)]):.1f}"
    for h in HAB:print('  tasa bruta %',h,{g:tasa(h,lambda x:x[0]==g) for g in('E','L','P','H2','B2','S3')})
    S=sum((l[h]['d']-p[h]['d'])**2/(l[h]['se']**2+p[h]['se']**2) for h in HAB);print(f'  L frente a P en habitos: chi2 {S:.1f} p={chi5(S):.3f} | L frente a E: chi2 {omni(l)[0]:.1f}')
    for h_ in('O1','Q1'):caso('sin '+h_,O,L=lambda x:x[0]=='L' and x[1]!=h_,ver=0)
    caso('L sin f90',O,L=lambda x:x[0]=='L' and x[2]!='f90',ver=0)
    caso('horcas sin primera palabra',{**O,'horca_1a':[x for x in O['horca_1a'] if not x[3][1]]})
    caso('d- solo raices en a',{**O,'d_inicial':[x for x in O['d_inicial'] if x[3][2][0]=='a']})
    # raros por tipo
    def raros(rx):
        r=re.compile(rx);return [(grupo(q),q['hoja'],q['fol'],('r',),int(bool(r.search(w.lower())))) for q in lineas16() if grupo(q) for w in q['raw']]
    for nm,rx in(('sin ligaduras',r"@\d+;|'|[bgjuvxz]"),('solo ligaduras',r'\{')):caso('raros '+nm,{**O,'raros':raros(rx)})
    print('\nraros por tipo, % de palabras:');
    for nm,rx in(('codigo @',r'@\d+;'),('ligadura {}',r'\{'),('apostrofo',"'"),('g','g'),('otras letras','[bjuvxz]')):
        R=raros(rx);print('  ',nm,{g:round(100*np.mean([x[4] for x in R if x[0]==g]),2) for g in('E','L','P','H2','B2','S3')})
    # secundarias
    X=lineas16();G=('E','L','P','H2','B2','S3');t=defaultdict(lambda:[0,0])
    for q in X:
        g=grupo(q)
        if not g:continue
        n=len(q['ws'])
        for i,w in enumerate(q['ws']):
            if not ok(w):continue
            k='cierre' if i==n-1 else 'ante dibujo' if q['sep'][i+1]=='|' else 'interior';t['-m '+k,g][0]+=w[-1]=='m';t['-m '+k,g][1]+=1
            if not q['ini']:t['horca otras lineas',g][0]+=bool(re.search('[pfPF]',w));t['horca otras lineas',g][1]+=1
    for k in('-m interior','-m ante dibujo','-m cierre','horca otras lineas'):print('  ',k,{g:f"{100*t[k,g][0]/max(1,t[k,g][1]):.1f}% ({t[k,g][0]}/{t[k,g][1]})" for g in G})
    print('   % con d- tras y,l,n,r,s (casos):',{g:' '.join(f"{c}:{100*np.mean(z):.0f}({len(z)})" for c in 'ylnrs' for z in[[x[4] for x in O['d_inicial'] if x[0]==g and x[3][1]==c]] if z) for g in G})
    # nota por folio en habitos: proyeccion sobre la direccion del bloque P (sin L)
    dp={h:p[h]['d'] for h in HAB};nota={}
    def pro(m,d=dp):a=sum(m[h]['d']*d[h]/m[h]['se']**2 for h in HAB);b=sum(d[h]**2/m[h]['se']**2 for h in HAB);return a/b,1/math.sqrt(b)
    print('\nnota de habitos (0=A-G, 1=Farmaceutica): L %.2f ± %.2f'%pro(l));F=sorted({x[2] for x in O['raros'] if x[0]=='E'},key=lambda f:orden()[f]);res=[]
    for f in F+['f87','f90','f93','f96']:
        hj=[x[1] for x in O['raros'] if x[2]==f][0];m=Hab(O,(hj,) if f in F else ()).mide(lambda x:x[2]==f and x[0] in 'EL');res.append((f,hj,*pro(m),omni(m)[1],m))
    for r in res:print('  ',r[0],r[1],f'{r[2]:+.2f}±{r[3]:.2f} conjunta p={r[4]:.2f}',end=';')
    e=[r[2] for r in res if r[0] in F];q=[r for r in res if r[0]=='f51'][0];print(f"\nf51: hoja {q[1]}, nota {q[2]:+.2f}, puesto {1+sum(x>q[2] for x in e)} de {len(e)}; ",fm(q[5]));m=Hab(O,(q[1],)).mide(lambda x:x[1]==q[1] and x[0]=='E');print('hoja entera',q[1],sorted({x[2] for x in O['raros'] if x[1]==q[1]}),'nota %.2f ± %.2f'%pro(m),fm(m))
    N=pickle.load(open('intermedios/notas15.pkl','rb'));pz={t[0]:t[4] for t in N['A'] if t[2]=='H1'};a=np.array([pz[r[0]] for r in res if r[0] in F and r[0] in pz]);b=np.array([r[2] for r in res if r[0] in F and r[0] in pz]);z=np.corrcoef(a,b)[0,1];rg=np.random.default_rng(0);print(f'dentro de A-G, nota de piezas frente a nota de habitos por folio: r={z:+.2f} p={np.mean([np.corrcoef(a,rg.permutation(b))[0,1]>=z for _ in range(4000)]):.3f}')
    pickle.dump(dict(l=l,p=p,ref={g:M.mide(lambda x:x[0]==g) for g in('H2','B2','S3')},fol=[(r[0],r[1],r[2],r[3],r[4]) for r in res]),open('intermedios/hab16.pkl','wb'))
    # piezas sin d- ni cierre
    U=[{**u,'ws':[w[1:] if w[0]=='d' and len(w)>1 else w for w in u['ws']]} for u in folios('A',('H1','P1'),'espacio',True)];m=Med(U);H_,P_,E_,L_=salto_A(m);print('nota de PIEZAS de L sin d- ni extremos de renglon: %.2f; f51 %.2f'%(m.lam(L_,E_,P_),m.lam([i for i in E_ if U[i]['fol']=='f51'],[i for i in E_ if m.h[i]!=[u['hoja'] for u in U if u['fol']=='f51'][0]],P_)))
    # espacios dudosos por orden: ¿cambia el transcriptor? por cuaderno, todas las manos
    lo=M.f['dudosos'];z=defaultdict(list);[z[x[0],x[1][0]].append(x) for x in O['dudosos']];print('dudosos, delta por grupo y cuaderno:',{k:round(delta([lo(x[3]) for x in v],[x[4] for x in v])[0],2) for k,v in sorted(z.items())})
