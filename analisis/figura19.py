"""Figuras de la seccion 19"""
from corre19b import *
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','text.color':'#0b0b0b','axes.labelcolor':'#52514e'});es=lambda x,n=2:f'{x:.{n}f}'.replace('.',',')
C=pickle.load(open(INT+'clase19.pkl','rb'));NZ=dict(Bot2='Botánica B',Baln='Balnearia',N1='Solo texto',Q2='Q2',Rec='Recetas',f58='f58',**{'O-S':'O–S','A-G':'A–G'})
fig,ax=plt.subplots(figsize=(10.6,6));fig.subplots_adjust(left=.07,right=.98,top=.77,bottom=.17)
for i,z in enumerate(NZ):
    a=C[z]
    for d,(c,m) in((-.2,(a[1],a[3])),(.2,(a[0],a[2]))):
        ax.bar(i+d,c,.36,color='#2a78d6',edgecolor='#fcfcfb',lw=2,label='a/o + l, r o -in (-al, -or, -aiin…)' if i==0 and d<0 else None);ax.bar(i+d,m,.36,bottom=c,color='#eda100',edgecolor='#fcfcfb',lw=2,label='-m' if i==0 and d<0 else None);ax.text(i+d,c/2,f'{c:.0f}',ha='center',va='center',color='white',fontsize=10)
        if m>=4:ax.text(i+d,c+m/2,f'{m:.0f}',ha='center',va='center',fontsize=10)
        ax.text(i+d,-1.6,'int.' if d<0 else 'cierre',ha='center',va='top',fontsize=8.5,color='#52514e')
ax.set_xticks(range(8),NZ.values());ax.tick_params(length=0);ax.tick_params(axis='x',pad=20);ax.tick_params(axis='y',labelcolor='#52514e');ax.grid(axis='y',color='#ecebe7');ax.set_axisbelow(True);ax.set_ylabel('% de las palabras en esa posición');fig.legend(loc='upper left',bbox_to_anchor=(.012,.905),ncol=2,frameon=False);fig.text(.018,.94,'Al final del renglón, -m ocupa el sitio de las demás consonantes finales',fontsize=14.5,weight='bold');fig.text(.018,.03,'int. = interior del renglón. cierre = última palabra. Renglones de 3 palabras o más.',fontsize=9.5,color='#52514e');fig.savefig('../regla_cierre.png',dpi=150)
Z=junta19();rows=[('N0','ita'),('Nc','ita'),('Ncd','lat'),('Ncd','ita'),('Pbase','-'),('P16','-'),('Ppares','-'),('Vb','-'),('Vb+','-')];NF=['Naibbe encadenada (recetario)','+ cierre (recetario)','+ cierre y e+d (latín)','+ cierre y e+d (recetario)','Piezas sin pesos','Piezas, 16 pesos por bloque','Piezas, todos los pares','Voynich barajado por bloque','Barajado + unión + cierre'];X=[]
for q in rows:h=puntos(med(Z[q]),T,R)[1];_,_,p8,p9=extra(Z[q]);X.append(list(h.values())+[p8,float(np.mean(p9))])
X=np.array(X);cm=LinearSegmentedColormap.from_list('a',['#f1f0ec','#b7d3f2','#2a78d6']);fig,ax=plt.subplots(figsize=(11.6,6.6));fig.subplots_adjust(left=.265,right=.985,top=.74,bottom=.07);yy=[0,1,2,3,4.35,5.35,6.35,7.7,8.7];xx=[0,1,2,3,4,5,6,7.3,8.3]
for i,y in enumerate(yy):
    for j,x in enumerate(xx):v=X[i,j];ax.add_patch(plt.Rectangle((x-.48,y-.46),.96,.92,color=cm(v)));ax.text(x,y,es(v),ha='center',va='center',color='white' if v>.82 else '#0b0b0b',fontsize=10.5)
    ax.text(9.55,y,es(X[i].sum()),ha='center',va='center',weight='bold',fontsize=12)
ax.set_xlim(-.55,10.1);ax.set_ylim(9.25,-.55);ax.set_yticks(yy,NF);ax.set_xticks([]);ax.tick_params(length=0)
for x,t in zip(xx+[9.55],['1\nentropía','2\nespacios','3\ncomienzo','4\npares\nprohib.','5\ncierre','6\nA y B','7\nsección','8\nplano','9\nbloques','Total\nde 9']):ax.text(x,-.62,t,ha='center',va='bottom',fontsize=10,color='#52514e')
fig.text(.018,.945,'Las piezas con pesos por bloque ganan el duelo, pero fallan el comienzo de renglón',fontsize=14.5,weight='bold');fig.text(.018,.905,'0 = falla, 1 = cumple. Media de 8 textos por modelo.',fontsize=10.5,color='#52514e');fig.savefig('../duelo_reglas.png',dpi=150)
fig,axs=plt.subplots(1,2,figsize=(11.6,5.4));fig.subplots_adjust(left=.085,right=.985,top=.74,bottom=.13,wspace=.2);S=[('Voynich',None,'#0b0b0b','D'),('Naibbe (6 versiones)',[q for q in FAM if q[0][0]=='N'],'#eda100','o'),('Piezas: sin pesos, 16 pesos, pares',[('Pbase','-'),('P16','-'),('Ppares','-')],'#2a78d6','s'),('Voynich barajado (2 versiones)',[('Vb','-'),('Vb+','-')],'#1baf7a','^')]
for ax,c,t in zip(axs,F9['P'],('A, mano 1: Botánica / Farmacéutica','B, mano 2: Botánica / Balnearia')):
    v=F9['P'][c];ax.fill_between([.5*v[0],1.5*v[0]],-.004,v[1]+.005,color='#e9e8e3',zorder=0,lw=0)
    for n,qs,col,mk in S:
        p=[v] if qs is None else [extra(Z[q])[1][c] for q in qs];ax.scatter([x[0] for x in p],[x[1] for x in p],s=90 if qs else 110,c=col,marker=mk,edgecolor='#fcfcfb',lw=1.5,zorder=3 if qs else 4,label=n if c==list(F9['P'])[0] else None)
        if mk=='s':[ax.annotate(l,x,(0,9),textcoords='offset points',ha='center',fontsize=9,color='#52514e') for l,x in zip(('','16 pesos','pares'),p)]
    ax.set_title(t,loc='left',fontsize=11.5);ax.grid(color='#ecebe7');ax.set_axisbelow(True);ax.tick_params(length=0,labelcolor='#52514e');ax.set_xlabel('Lo que dicen las piezas (bits)');ax.set_ylim(-.004,.05);ax.set_xlim(-.02,.225);ax.xaxis.set_major_formatter(lambda x,_:es(x));ax.yaxis.set_major_formatter(lambda x,_:es(x))
axs[0].set_ylabel('Lo que añade la palabra entera (bits)');fig.legend(loc='upper left',bbox_to_anchor=(.012,.915),ncol=4,frameon=False,fontsize=10,handletextpad=.3);fig.text(.018,.94,'Solo las piezas con pesos por bloque caen en la zona del Voynich',fontsize=14.5,weight='bold');fig.text(.985,.945,'gris: zona que cumple',ha='right',fontsize=9.5,color='#52514e');fig.savefig('../plano_reglas.png',dpi=150)
