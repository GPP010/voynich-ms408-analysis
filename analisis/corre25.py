"""Seccion 25, medida sellada del Voynich. Uso: corre25.py"""
import sys
VAR=['base','sin_f_extremos','tope_alto','tope_bajo']
def uno(a):
    from textos25 import mide25,viste,MO,corpus,por_bloque;import largo25
    v,que=a;L=corpus(v)
    if que[0]=='hoja':L=[l for l in L if l['fold']!=que[1]]
    if que[0]=='tope':largo25.CAP=que[1]
    if que[0]=='sin':L=[l for l in L if largo25.blk(l)!=que[1]]
    if que[0]=='solo':L=[l for l in L if largo25.blk(l)==que[1]]
    if que[0]=='bordes':L=[{**l,'ws':['?']+l['ws'][1:-1]+['?'] if len(l['ws'])>2 else ['?']*len(l['ws'])} for l in L]
    M=mide25(L,1,200 if que[0]=='base' else 40);largo25.CAP=.005;return a,M
if __name__=='__main__':
    from juicio25 import *
    from textos25 import corpus,blk
    from multiprocessing import Pool
    J=[]
    for v in 'AB':
        L=corpus(v);J+=[(v,('base',0))]+[(v,('hoja',f)) for f in sorted({l['fold'] for l in L})]+[(v,('tope',.0025)),(v,('tope',.01)),(v,('bordes',0))]+[(v,(k,b)) for b in sorted({blk(l) for l in L}) for k in('sin','solo')]
    with Pool(8) as p:Z=dict(p.map(uno,J,chunksize=1))
    C=carga();B=bandas(C);res={}
    for v in 'AB':
        M=Z[v,('base',0)];H=[m for (w,q),m in Z.items() if w==v and q[0]=='hoja'];n=len(H);se={x:float(np.sqrt((n-1)/n*np.nansum((np.array([h[x] for h in H])-np.nanmean([h[x] for h in H]))**2))) for x in NOM};r,t,s,T=juzga(M,v,B,se);res[v]=(M,se,r)
        print(f'== Voynich {v} ({n} hojas): {r} | agrupacion {t}, orden {s}')
        for x in NOM:b=B[v,x];print(f"   {x:34} {M[x]:7.2f} ± {se[x]:.2f} (error, quitando hojas) | Piezas {b['plano'][0]:.2f} a {b['plano'][1]:.2f} | mensaje desde {b['suelo']:.2f} | bloques {b['bloque'][0]:.2f} a {b['bloque'][1]:.2f} | {T.get(x,'')}")
        P=[m for (a,w,s_),m in C.items() if a=='pag' and w==v];print('   frente a Piezas con habitos de pagina (97,5 %):',{x[:14]:(round(M[x],2),round(float(np.percentile([p[x] for p in P],97.5)),2)) for x in NOM})
        print('   iguales %.2f, parecidas %.2f | Heaps'%(M['_ig4'],M['_ve4']),np.round(M['_heaps'],2),'tipos',M['_tipos'],'una vez',np.round(M['_hapax'],2),'| parejas y trios vistos/esperados',np.round(M['_seq'],1),'| claves vistas/azar/paginas',np.round(M['_cla'],1));print('   perfil (renglon, parrafo, pagina, folio, pliego):',np.round(M['_perfil'],2),'| por distancia',np.round(M['_dist'][1:],2))
        print('   veredicto quitando cada hoja:',dict(Counter(juzga(h,v,B,se)[0] for h in H)))
        for (w,q),m in Z.items():
            if w==v and q[0] in('tope','bordes','sin','solo'):print(f'   {str(q):18}',' '.join(f'{m[x]:7.2f}' for x in NOM),juzga(m,v,B,se)[0])
    pickle.dump((Z,res,B),open(INT+'voy25.pkl','wb'))
