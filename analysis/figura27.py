import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter,FixedLocator,NullLocator
from juicio27 import *
from juicio27 import carga27
plt.rcParams.update({'font.family':'Helvetica','font.size':10,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#0b0b0b','figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','savefig.facecolor':'#fcfcfb'})
N='#0b0b0b';G='#52514e';C={'S1':'#2a78d6','S2':'#1baf7a'};NOMB={'S1':'S1, sin mensaje','S2':'S2, con mensaje'};me=lambda x,_=0:f'{x:g}'.replace('.',',').replace('-','−')
def limpia(a,eje='x'):
    for s in('top','right','left') if eje=='x' else('top','right'):a.spines[s].set_visible(False)
    for s in a.spines.values():s.set_color('#c9c8c3')
    a.tick_params(length=0);a.grid(axis=eje if eje!='ambos' else 'both',color='#e8e7e3',lw=.8);a.set_axisbelow(True)
Z,x,se,r,ver,B=pickle.load(open(INT+'voy27.pkl','rb'));_,xb,_,_,_,BB=pickle.load(open(INT+'voy27b.pkl','rb'))
# 1 ocho cifras
filas=[('Agrupación en la página',x,B,0),('Parejas repetidas, en bruto',xb,BB,1),('Parejas repetidas, sin partidas',x,B,1),('Orden propio de las parejas',x,B,2),('Distancia entre repeticiones',x,B,3),('Iguales cerca, en el renglón',x,B,4),('A un signo cerca, en el renglón',x,B,5),('Renglón menos salto',x,B,6),('Palabras nuevas',x,B,7)]
f,ax=plt.subplots(1,2,figsize=(12,6),sharey=True);f.subplots_adjust(left=.22,right=.98,top=.80,bottom=.12,wspace=.05)
for a,v in zip(ax,'AB'):
    limpia(a);a.set_title(f'Currier {v}',fontsize=11,loc='left');a.axvline(0,color=N,lw=2)
    for i,(n,y,b,k) in enumerate(filas):
        s=math.sqrt((b['S1',v][1][k]**2+b['S2',v][1][k]**2)/2)
        for m,dy in(('S1',.16),('S2',-.16)):
            c=(b[m,v][0][k]-y[v][k])/s;w=2.04*b[m,v][1][k]/s;fa=abs(c)>w;Y=len(filas)-1-i+dy;a.plot([c-w,c+w],[Y,Y],color=C[m],lw=3,solid_capstyle='round',alpha=.45 if not fa else 1);a.scatter([c],[Y],s=70,color=C[m] if fa else '#fcfcfb',ec=C[m],lw=1.8,zorder=3)
    a.set_xlim(-13.5,11);a.xaxis.set_major_formatter(FuncFormatter(me))
ax[0].set_yticks(range(len(filas)-1,-1,-1));ax[0].set_yticklabels([n for n,*_ in filas]);f.text(.6,.03,'Desviaciones respecto al Voynich (0 = igual que el Voynich)',ha='center',color=G)
h=[plt.Line2D([],[],marker='o',ls='',ms=8,color=C[m]) for m in C]+[plt.Line2D([],[],marker='o',ls='',ms=8,mfc='#fcfcfb',mec=G,mew=1.8),plt.Line2D([],[],marker='o',ls='',ms=8,color=G),plt.Line2D([],[],color=N,lw=2)]
f.legend(h,[*NOMB.values(),'hueco: encaja','relleno: falla','Voynich'],loc='upper left',bbox_to_anchor=(.01,.915),ncol=5,frameon=False,fontsize=10)
f.text(.02,.975,'El Voynich queda entre los dos en las parejas y el orden; en lo demás, casi empatan',fontsize=14,weight='bold',va='top');f.savefig('../duelo_claves.png',dpi=160);plt.close(f)
# 2 mapa
f,ax=plt.subplots(1,2,figsize=(12,5.6),sharey=True);f.subplots_adjust(left=.07,right=.98,top=.80,bottom=.12,wspace=.05)
for a,v in zip(ax,'AB'):
    limpia(a,'ambos');a.axhline(0,color='#c9c8c3',lw=1.2);a.set_title(f'Currier {v}',fontsize=11,loc='left')
    for m in C:X=matriz(carga27(m),m,v);a.scatter(X[:,0],X[:,2],s=34,color=C[m],alpha=.75,ec='#fcfcfb',lw=.7);a.annotate(NOMB[m],(X[:,0].mean(),(X[:,2].min()-.13) if m=='S1' else X[:,2].max()+.07),ha='center',va='bottom' if m=='S2' else 'top',fontsize=10)
    for m,n,c in(('nbpc','Naibbe publicada,\ntablas por página','#eda100'),('timm','Autocopia\nde Timm','#4a3aa7'),('celso','Celso en claro','#0f7a53')):X=matriz(carga27(m),m,v).mean(0);a.scatter([X[0]],[X[2]],s=90,color=c,marker='s',ec='#fcfcfb',lw=1.5);a.annotate(n,(X[0],X[2]),xytext=(8,0),textcoords='offset points',va='center',fontsize=9,color=G)
    a.errorbar([x[v][0]],[x[v][2]],xerr=se[v][0],yerr=se[v][2],color=N,lw=1.4,zorder=4);a.scatter([x[v][0]],[x[v][2]],s=120,marker='D',color=N,ec='#fcfcfb',lw=1.5,zorder=5);a.annotate('Voynich',(x[v][0],x[v][2]),xytext=(30,-2),textcoords='offset points',fontsize=11,weight='bold',va='center')
    a.set_xlim(.25,3.1);a.set_ylim(-1.15,2.4);a.set_xlabel('Agrupación de palabras en la página');a.xaxis.set_major_formatter(FuncFormatter(me));a.yaxis.set_major_formatter(FuncFormatter(me))
ax[0].set_ylabel('Orden propio de las parejas, sin partidas');f.text(.02,.975,'El Voynich está pegado al modelo sin mensaje, pero con algo más de orden',fontsize=14,weight='bold',va='top');f.text(.02,.915,'Mitades de hojas no usadas para ajustar. Cada punto, un texto; cuadrados, medias de 12 textos. Barras del Voynich: ±1 error.',color=G,va='top');f.savefig('../duelo_mapa.png',dpi=160);plt.close(f)
# 3 curvas
f,ax=plt.subplots(1,2,figsize=(12,4.8),sharey=True);f.subplots_adjust(left=.07,right=.98,top=.76,bottom=.14,wspace=.05);LA=['1–2','3–5','6–10','11–20','21–50','51–100','101–200','201–500']      # tramos de largo25.TR
for a,v in zip(ax,'AB'):
    limpia(a,'y');a.set_title(f'Currier {v}',fontsize=11,loc='left');a.axhline(1,color=G,lw=1);X=np.arange(8);g=lambda M:np.array(M['_25']['_dist'][1:9]) if len(M['_25']['_dist'])>9 else np.array(M['_25']['_dist'][:8])
    for m in C:
        Q=carga27(m);D=np.array([np.mean([g(Q[m,v,h,s]) for h in(0,1)],0) for s in range(1000,1032)]);a.fill_between(X,np.percentile(D,2.5,0),np.percentile(D,97.5,0),color=C[m],alpha=.18,lw=0);a.plot(X,D.mean(0),color=C[m],lw=2)
    y=np.mean([g(Z[v,h,None]) for h in(0,1)],0);a.plot(X,y,color=N,lw=2.4,marker='o',ms=6,mec='#fcfcfb');a.set_xticks(X);a.set_xticklabels(LA);a.set_xlabel('Distancia entre dos apariciones de la misma palabra (en palabras)');a.set_yscale('log');a.yaxis.set_major_locator(FixedLocator([1,2,4,8,16]));a.yaxis.set_minor_locator(NullLocator());a.yaxis.set_major_formatter(FuncFormatter(lambda t,_:'×'+me(t)))
ax[0].set_ylabel('Veces lo esperado');f.legend([plt.Line2D([],[],color=N,lw=2.4,marker='o')]+[plt.Line2D([],[],color=C[m],lw=2) for m in C],['Voynich']+list(NOMB.values()),loc='upper left',bbox_to_anchor=(.01,.90),ncol=3,frameon=False);f.text(.02,.975,'Los dos repiten de más a 1–2 palabras y de menos a 3–5',fontsize=14,weight='bold',va='top');f.savefig('../duelo_distancia.png',dpi=160);plt.close(f)
for v in 'AB':print(v,'Voynich',np.round(np.mean([Z[v,h,None]['_25']['_dist'] for h in(0,1)],0),2),{m:np.round(np.mean([M['_25']['_dist'] for a,M in carga27(m).items() if a[1]==v],0),2).tolist() for m in C})
