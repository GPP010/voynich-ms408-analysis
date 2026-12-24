"""Figuras de la seccion 17 (lee intermedios/esc17.pkl)."""
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from escala17 import *
import pickle
BG='#fcfcfb';INK='#0b0b0b';SUB='#52514e';AZ='#2a78d6';AM='#eda100';P=pickle.load(open('intermedios/esc17.pkl','rb'));l,b,U=P['l'],P['b'],P['U'];MK={'1':'o','2':'s','3':'D','5':'^','?':'X'};nom=[u['u'][0] for u in U];col=lambda i:AZ if U[i]['lang']=='A' else AM
co=lambda d:plt.FuncFormatter(lambda v,_:f'{v:.{d}f}'.replace('.',',').replace('-','−'))
def lim(ax):[s.set_visible(False) for s in ax.spines.values()];ax.set_facecolor(BG);ax.tick_params(length=0,colors=SUB);ax.set_axisbelow(True)
def ley(ax,**k):
    H=[plt.Line2D([],[],ls='',marker='o',c=c,ms=9,mec=BG,label=n) for c,n in((AZ,'Currier A'),(AM,'Currier B'))]+[plt.Line2D([],[],ls='',marker=m,c=SUB,ms=8,mec=BG,label=n) for m,n in(('o','mano 1'),('s','mano 2'),('D','mano 3'),('^','mano 5'),('X','sin atribuir'))];return ax.legend(handles=H,frameon=False,fontsize=9.4,ncol=7,labelcolor=INK,handletextpad=.2,columnspacing=1.3,**k)
FI=[('Botánica A–G',['A:A-G']),('Botánica O, Q y\nFarmacéutica O, S',['A:O-S']),('f58, mano 3',['A:mano3']),('Botánica B',['B:Bot2','B:Bot3','B:Bot5']),('Solo texto y f115',['B:Texto2','B:Texto5','B:Rec?']),('Recetas',['B:Rec3']),('Balnearia',['B:Baln2'])]
fig,ax=plt.subplots(figsize=(11.6,6.6),dpi=150);fig.patch.set_facecolor(BG);lim(ax);H_=[2.1,1,.7,1,.8,1,.9];y=0;ys=[]
for (n,bs),h in zip(FI,H_):
    y0=y+h/2;ys.append(y0);k=[i for i in range(len(b)) if b[i] in bs];k.sort(key=lambda i:l[i]);ax.axhline(y0,color='#e6e5e0',lw=1,zorder=0)
    of=[0]*len(k) if len(k)<12 else [(-.54,-.18,.18,.54)[q%4] for q in range(len(k))]
    for q,i in enumerate(k):
        d=nom[i]=='G3' or b[i] in('A:O-S','A:mano3');s=dict(d_=nom[i]);ax.plot([l[i]-1.645*math.sqrt(P['nv'][i]/2),l[i]+1.645*math.sqrt(P['nv'][i]/2)],[y0+of[q]]*2,color=col(i),lw=1.4,alpha=.35,zorder=1);ax.scatter(l[i],y0+of[q],s=95 if d else 62,c=col(i),marker=MK[U[i]['mano']],edgecolors=INK if d else BG,linewidths=1.3,zorder=3)
        t={'G3':'G3 (f51, f54)','H2':'H2'}.get(nom[i],nom[i]);ax.annotate(t,(l[i],y0+of[q]),xytext=(0,-11 if q%2==0 or len(k)>=12 else 9),textcoords='offset points',ha='center',va='center',fontsize=7.6 if not d else 8.8,color=INK if d else SUB,weight='bold' if d else 'normal')
    y+=h
ax.set_yticks(ys);ax.set_yticklabels([n for n,_ in FI],fontsize=10.4,color=INK);ax.set_ylim(y,-.15);ax.set_xlim(-.3,1.46);ax.set_xticks([0,.25,.5,.75,1,1.25]);ax.xaxis.set_major_formatter(co(2));ax.grid(axis='x',color='#efeeea',lw=.8)
ax.set_xlabel('Posición por piezas, sin contar la d- inicial (0 = media de Botánica A–G, 1 = media de Currier B). Una marca por hoja',color=SUB,fontsize=9.6);ley(ax,loc='upper left',bbox_to_anchor=(-.195,1.085))
fig.text(.012,.955,'Por sus piezas, las hojas llenan el camino entre A y B',fontsize=13.5,weight='bold',color=INK);fig.subplots_adjust(left=.155,right=.985,top=.875,bottom=.08);fig.savefig('../escala_ab.png',facecolor=BG);plt.close()
D_=Dat(NP=1);ho=P['hab'];Y={}
for h in('edy','d_inicial','m_cierre'):
    j,lo,y=D_.C[h];Y[h]=np.array([100*np.mean(1/(1+np.exp(-(lo+x)))) for x in ho[h][0]]) if h!='edy' else np.array([100*y[D_.lu[j]==i].mean() for i in range(D_.nu)])
fig,AX=plt.subplots(3,1,figsize=(10.8,9.6),dpi=150,sharex=True);fig.patch.set_facecolor(BG)
for ax,h,t,yl in zip(AX,('edy','d_inicial','m_cierre'),('Palabras en -edy: un interruptor. Ninguna hoja queda entre el 2 y el 8 %','d- inicial: baja por bloques. Balnearia es la más B por sus piezas, pero no por la d-','-m al cierre: sube dentro de A–G y cae en Balnearia'),('% de palabras','% con d-, a igual contexto','% de renglones')):
    lim(ax);ax.grid(axis='y',color='#efeeea',lw=.8);ax.set_title(t,loc='left',fontsize=11,color=INK,weight='bold',pad=6);ax.set_ylabel(yl,color=SUB,fontsize=9.4)
    for i in range(len(b)):ax.scatter(l[i],Y[h][i],s=66,c=col(i),marker=MK[U[i]['mano']],edgecolors=INK if nom[i]=='G3' or b[i]in('A:O-S','A:mano3') else BG,linewidths=1.1,zorder=4 if b[i]=='A:mano3' else 3)
    for n,bs in(('A–G',['A:A-G']),('O–S',['A:O-S']),('f58',['A:mano3']),('Botánica B',['B:Bot2']),('Recetas',['B:Rec3']),('Balnearia',['B:Baln2'])):
        k=np.isin(b,bs);m=np.average(Y[h][k],weights=[u['n'] for u,q in zip(U,k) if q]);x0,x1=l[k].min(),l[k].max();ax.plot([x0-.01,x1+.01],[m,m],color=INK,lw=1.6,alpha=.55,zorder=2) if k.sum()>1 else None
        dx={'f58':(0,0)}.get(n,(0,0));top=Y[h][k].max();lo_=Y[h][k].min();r=np.ptp(Y[h]);ab=(n in('Recetas',) and h!='m_cierre') or (n=='Balnearia' and h=='m_cierre') or (n=='Botánica B' and h=='m_cierre' and False);ax.text((x0+x1)/2 if n not in('Balnearia',) else x1+.03,(lo_-.085*r if ab else top+.075*r) if n!='Balnearia' else m,n,ha='center' if n!='Balnearia' else 'left',va='center',fontsize=9.2,color=INK)
    ax.set_ylim(Y[h].min()-.13*np.ptp(Y[h]),Y[h].max()+.15*np.ptp(Y[h]))
AX[2].set_xlabel('Posición por piezas (0 = Botánica A–G, 1 = Currier B). Borde negro: O–S, G3 (f51, f54) y f58. Raya: media del bloque',color=SUB,fontsize=9.6);AX[2].xaxis.set_major_formatter(co(2));AX[2].set_xlim(-.25,1.5)
ley(AX[0],loc='upper left',bbox_to_anchor=(-.07,1.3));fig.text(.012,.972,'La misma escala no ordena los tres hábitos',fontsize=13.5,weight='bold',color=INK);fig.subplots_adjust(left=.075,right=.985,top=.885,bottom=.06,hspace=.24);fig.savefig('../escala_habitos.png',facecolor=BG)
