"""Figuras de la seccion 18"""
from termina18 import *
import pickle,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','text.color':'#0b0b0b'})
G=nombre();coma=lambda x:f'{x:.0f}'
F=[('-edy, -eedy',['edy']),('-ey, -eey',['ey','eey']),('-y tras otro signo (-chy…)',['y']),('-dy sin e',['dy']),('-ody',['ody']),('-ol, -eol',['ol','eol']),('-or',['or']),('-al',['al']),('-ar',['ar']),('-aiin, -ain',['ain']),('-am, -m',['m']),('-o',['o']),('-s',['s'])]
S=[('f58','f58 (A, mano 3)','#2a78d6','D',120),('Q2','Q2, Botánica B (mano 3)','#eda100','o',62),('Rec','T1–T6, Recetas (mano 3)','#1baf7a','s',56),('Baln','Balnearia (mano 2)','#4a3aa7','^',66)]
fig,ax=plt.subplots(figsize=(10.6,8.6));fig.subplots_adjust(left=.235,right=.965,top=.83,bottom=.085);V={}
for b,*_ in S:c=np.bincount([x[2] for x in pals(junta(G[b]))],minlength=NG);V[b]=100*c/c.sum()
for i,(n,g) in enumerate(F):
    v=[sum(V[b][IG[k]] for k in g) for b,*_ in S];ax.plot([min(v),max(v)],[i,i],color='#d9d8d4',lw=2,zorder=1,solid_capstyle='round')
    for (b,l,c,m,s),x in list(zip(S,v))[::-1]:ax.scatter(x,i,s=s,c=c,marker=m,edgecolor='#fcfcfb' if b!='f58' else '#0b0b0b',linewidth=1.3,zorder=4 if b=='f58' else 3,label=l if i==0 else None)
    if n in('-edy, -eedy','-al','-ar','-aiin, -ain'):ax.annotate(f'{v[0]:.1f}'.replace('.',','),(v[0],i),(0,-19),textcoords='offset points',ha='center',fontsize=9.5,color='#52514e')
ax.set_yticks(range(len(F)),[f[0] for f in F]);ax.invert_yaxis();ax.tick_params(length=0,labelcolor='#0b0b0b');ax.tick_params(axis='x',labelcolor='#52514e');ax.set_xlim(-.8,28);ax.grid(axis='x',color='#ecebe7',lw=1);ax.set_axisbelow(True);ax.spines['bottom'].set_visible(False);ax.set_xlabel('% de las palabras de párrafo. Etiqueta: valor de f58',color='#52514e')
h,l=ax.get_legend_handles_labels();o=[[x[1] for x in S].index(q) for q in l];fig.legend([h[o.index(i)] for i in range(4)],[S[i][1] for i in range(4)],loc='upper left',bbox_to_anchor=(.012,.925),ncol=4,frameon=False,fontsize=10,handletextpad=.3,columnspacing=1.3)
fig.text(.018,.95,'f58 no es solo B sin -edy: dobla la -al y pierde la mitad de -aiin',fontsize=14.5,weight='bold');fig.savefig('../terminaciones_f58.png',dpi=150)
C=pickle.load(open('intermedios/cierre18.pkl','rb'));N=[('Bot2','Botánica B (mano 2)'),('Baln','Balnearia (mano 2)'),('N1','Solo texto (mano 2)'),('Q2','Botánica B, Q2 (mano 3)'),('Rec','Recetas (mano 3)'),('f58','f58 (mano 3, A)'),('O-S','A, cuadernos O–S (mano 1)'),('A-G','A, cuadernos A–G (mano 1)')]
fig,ax=plt.subplots(figsize=(10.6,5.8));fig.subplots_adjust(left=.265,right=.95,top=.79,bottom=.115)
for i,(b,n) in enumerate(N):
    m,y=C[b][3],C[b][4];ax.barh(i,m,.56,color='#2a78d6',edgecolor='#fcfcfb',lw=2,label='-m' if i==0 else None);ax.barh(i,y,.56,left=m,color='#eda100',edgecolor='#fcfcfb',lw=2,label='-ly, -ldy' if i==0 else None)
    ax.text(m/2,i,coma(m),ha='center',va='center',color='white',fontsize=10.5);ax.text(m+y/2,i,coma(y),ha='center',va='center',color='#0b0b0b',fontsize=10.5)
ax.set_yticks(range(len(N)),[n for _,n in N]);ax.invert_yaxis();ax.tick_params(length=0);ax.tick_params(axis='x',labelcolor='#52514e');ax.grid(axis='x',color='#ecebe7',lw=1);ax.set_axisbelow(True);ax.spines['bottom'].set_visible(False);ax.set_xlabel('% de los renglones',color='#52514e');fig.legend(loc='upper left',bbox_to_anchor=(.012,.905),ncol=2,frameon=False)
fig.text(.018,.93,'En Balnearia, -ly y -ldy cierran los renglones que en la Botánica B cierra -m',fontsize=14.5,weight='bold');fig.savefig('../cierre_balnearia.png',dpi=150)
