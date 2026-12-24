"""Figuras de la seccion 20"""
from corre20b import *
from margen20 import tabla20,tasas,indice_corte,RXD
import marca19 as MM
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','text.color':'#0b0b0b','axes.labelcolor':'#52514e'});es=lambda x,n=2:f'{x:.{n}f}'.replace('.',',');G='#52514e'
NZ=dict(Bot2='Botánica B',Baln='Balnearia',N1='Solo texto',Q2='Q2',Rec='Recetas',f58='f58',**{'O-S':'O–S','A-G':'A–G'})
def titulo(f,t,s=None):
    f.text(.018,.945,t,fontsize=14.5,weight='bold')
    if s:f.text(.018,.9,s,fontsize=10.5,color=G)
def f1():
    T=tabla20();F,I,nf,ni=tasas(T);fig,ax=plt.subplots(figsize=(10.6,6));fig.subplots_adjust(left=.07,right=.98,top=.77,bottom=.17)
    for i,z in enumerate(NZ):
        for d,D,n in((-.2,I,ni),(.2,F,nf)):
            c,m=(100*sum(v for (x,_),v in D[z].items() if (x is not None)==s)/n[z] for s in(0,1));ax.bar(i+d,c,.36,color='#2a78d6',edgecolor='#fcfcfb',lw=2,label='ch-, sh- o a- (chedy, shol, aiin…)' if i==0 and d<0 else None);ax.bar(i+d,m,.36,bottom=c,color='#eda100',edgecolor='#fcfcfb',lw=2,label='lo mismo con d-, y-, s- o t- delante' if i==0 and d<0 else None);ax.text(i+d,c/2,f'{c:.0f}',ha='center',va='center',color='white',fontsize=10)
            if m>=4:ax.text(i+d,c+m/2,f'{m:.0f}',ha='center',va='center',fontsize=10)
            ax.text(i+d,-1.6,'int.' if d<0 else 'inicio',ha='center',va='top',fontsize=8.5,color=G)
    ax.set_ylim(0,58);ax.set_xticks(range(8),NZ.values());ax.tick_params(length=0);ax.tick_params(axis='x',pad=20);ax.tick_params(axis='y',labelcolor=G);ax.grid(axis='y',color='#ecebe7');ax.set_axisbelow(True);ax.set_ylabel('% de las palabras en esa posición');fig.legend(loc='upper left',bbox_to_anchor=(.012,.905),ncol=2,frameon=False);titulo(fig,'Al empezar renglón, la mayoría de las palabras en ch-, sh- y a- llevan un signo delante');fig.text(.018,.03,'int. = interior del renglón. inicio = primera palabra, sin las que abren párrafo. Renglones de 3 palabras o más.',fontsize=9.5,color=G);fig.savefig('../regla_inicio.png',dpi=150)
def f2():
    T=tabla20();rg=np.random.default_rng(3);sig=[T[i+1][4] if i+1<len(T) and T[i+1][5]==t[5] else '$' for i,t in enumerate(T)];TD=[(*t[:4],s,t[5]) for t,s in zip(T,sig)];fig,ax=plt.subplots(figsize=(10.6,5.6));fig.subplots_adjust(left=.27,right=.97,top=.79,bottom=.13)
    co=lambda x:lambda w:bool(re.match(x,w));Q=[('d-, s- + a- (daiin, sar)',co('[ds]a'),0),('d-, s- + ch-, sh-',co('[ds][CS]'),0),('y-, t- + ch-, sh-',co('[yt][CS]'),0),('y- + k, t, p, f',co('y[ktpfKTPF]'),0),('-m',lambda w:w[-1]=='m',1),('-ly, -ldy',lambda w:bool(MM.LY.search(w)),1)]
    for i,(n,f,d) in enumerate(Q):
        y=i+(.6 if d else 0);(k,R,m),ic=indice_corte(TD if d else T,f,lambda t,d=d:t[2]==(2 if d else 0),lambda t:t[2]==1 and t[4]=='|',rg);print(n,R.round(1),round(k,2),ic.round(2));ax.plot([min(R),max(R)],[y,y],color='#d5d4ce',lw=2,zorder=1)
        for v,c,mk,l in((R[2],'#2a78d6','o','interior del renglón'),(R[0],'#eda100','D','margen (inicio o cierre)'),(R[1],'#4a3aa7','s','junto a un dibujo')):ax.scatter(v,y,s=95,color=c,marker=mk,edgecolor='#fcfcfb',lw=1.5,zorder=3,label=l if i==0 else None)
    ax.set_yticks([0,1,2,3,4.6,5.6],[q[0] for q in Q]);ax.set_ylim(6.1,-.5);ax.set_xlim(0,14);ax.tick_params(length=0);ax.grid(axis='x',color='#ecebe7');ax.set_axisbelow(True);ax.set_xlabel('% de las palabras en esa posición (cinco zonas con dibujos)');fig.legend(loc='upper left',bbox_to_anchor=(.012,.88),ncol=3,frameon=False);titulo(fig,'Tras un dibujo, unos signos suben como en el margen y otros no');fig.savefig('../margen_y_dibujo.png',dpi=150)
def f3():
    Z=todas();rows=[('N0','ita'),('N20','ita'),('Nt','ita'),('Nmax','ita'),('P0','-'),('P20','-'),('P40','-'),('Pt','-'),('Vb','-'),('Vm','-')];NF=['Naibbe, dos márgenes','+ 20 cambios de tabla por bloque','+ todas las tablas cambiadas','+ pesos de pares (tope)','Piezas, sin pesos','Piezas, 20 pesos por bloque','Piezas, 40 pesos por bloque','Piezas, todos los pares','Voynich barajado (listón)','Barajado + unión + dos márgenes'];X=[]
    for q in rows:h=puntos(med(Z[q]),T,R)[1];_,_,p8,p9=extra(Z[q]);X.append(list(h.values())+[p8,float(np.mean(p9))])
    X=np.array(X);cm=LinearSegmentedColormap.from_list('a',['#f1f0ec','#b7d3f2','#2a78d6']);fig,ax=plt.subplots(figsize=(11.6,7));fig.subplots_adjust(left=.275,right=.985,top=.765,bottom=.04);yy=[0,1,2,3,4.35,5.35,6.35,7.35,8.7,9.7];xx=[0,1,2,3,4,5,6,7.3,8.3]
    for i,y in enumerate(yy):
        for j,x in enumerate(xx):v=X[i,j];ax.add_patch(plt.Rectangle((x-.48,y-.46),.96,.92,color=cm(v)));ax.text(x,y,es(v),ha='center',va='center',color='white' if v>.82 else '#0b0b0b',fontsize=10.5)
        ax.text(9.55,y,es(X[i].sum()),ha='center',va='center',weight='bold',fontsize=12)
    ax.set_xlim(-.55,10.1);ax.set_ylim(10.25,-.55);ax.set_yticks(yy,NF);ax.set_xticks([]);ax.tick_params(length=0)
    for x,t in zip(xx+[9.55],['1\nentropía','2\nespacios','3\ncomienzo','4\npares\nprohib.','5\ncierre','6\nA y B','7\nsección','8\nplano','9\nbloques','Total\nde 9']):ax.text(x,-.62,t,ha='center',va='bottom',fontsize=10,color=G)
    titulo(fig,TIT3,'0 = falla, 1 = cumple. Media de 8 textos por modelo. Naibbe con texto de recetario en italiano.');fig.savefig('../duelo_margenes.png',dpi=150)
def f4():
    Z=todas();tot=lambda q:(lambda h,e:sum(h.values())+e[2]+float(np.mean(e[3])))(puntos(med(Z[q]),T,R)[1],extra(Z[q]));fig,ax=plt.subplots(figsize=(10.6,5.8));fig.subplots_adjust(left=.07,right=.96,top=.79,bottom=.13)
    for qs,c,mk,n,lb,dy in(([('P0','-'),('P10','-'),('P20','-'),('P40','-'),('Pt','-')],'#2a78d6','s','Piezas',['sin pesos','10 por bloque','20','40','todos los pares'],[(0,-20),(-10,12),(0,10),(0,10),(0,10)]),([('N0','ita'),('N20','ita'),('Nt','ita'),('Nmax','ita')],'#eda100','o','Naibbe (recetario)',['tablas publicadas','20 cambios','todas las tablas','tope'],[(0,-34),(0,-18),(8,12),(0,-18)])):
        x=[npar(q) for q in qs];y=[tot(q) for q in qs];ax.plot(x,y,color=c,lw=2,marker=mk,ms=9,mec='#fcfcfb',mew=1.5,label=n);[ax.annotate(f'{l}: {es(b)}',(a,b),d,textcoords='offset points',ha='right' if d[0]<0 else 'center',fontsize=9.5,color=G) for a,b,l,d in zip(x,y,lb,dy)]
    for q,n in((('Vb','-'),'listón: Voynich barajado'),(('Vm','-'),'barajado + unión + dos márgenes')):v=tot(q);ax.axhline(v,color='#1baf7a',lw=1.5,ls=(0,(5,3)));ax.text(18 if v>7 else 2300,v+.06,f'{n}, {es(v)}',ha='left' if v>7 else 'right',fontsize=9.5,color=G)
    ax.set_xscale('log');ax.set_xlim(17,2400);ax.set_xticks([25,50,100,200,500,1000,2000],['25','50','100','200','500','1000','2000']);ax.minorticks_off();ax.set_ylim(4,9);ax.tick_params(length=0,labelcolor=G);ax.grid(color='#ecebe7');ax.set_axisbelow(True);ax.set_xlabel('Números tomados del Voynich (escala logarítmica)');ax.set_ylabel('Puntos de 9');fig.legend(loc='upper left',bbox_to_anchor=(.012,.89),ncol=2,frameon=False);titulo(fig,TIT4);fig.savefig('../puntos_y_parametros.png',dpi=150)
TIT3='Las piezas llegan a 7,97; la Naibbe se acerca solo con las tablas casi rehechas';TIT4='Con 100 o 200 números del Voynich, las piezas rinden más que la Naibbe'
if __name__=='__main__':[globals()[f]() for f in sys.argv[1:]]
