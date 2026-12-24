"""Figura: contrastes prerregistrados, prediccion (8 folios) frente a resultado (12 folios nuevos)."""
import warnings;warnings.filterwarnings('ignore')
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from img_contrastes import *
B='#2a78d6';INK='#0b0b0b';SEC='#52514e';BG='#fcfcfb';PR=dict(C1=-.56,C2=-.24,C3=-.21,C4=-.27,C5=-.40)
NO={'C1':'y|k  frente a  y|o','C2':'y|l  frente a  y|o','C3':'y|a  frente a  y|o','C4':'n|a  frente a  n|o','C5':'o|l  frente a  y,r,l|l'}
fig,ax=plt.subplots(figsize=(9.6,4.9),dpi=160);fig.patch.set_facecolor(BG);ax.set_facecolor(BG)
ax.axvspan(-.15,.15,color='#eeede7',zorder=0,lw=0);ax.axvline(0,color=SEC,lw=1,zorder=1)
for i,(k,n) in enumerate(NO.items()):
    c=next(x for x in CO if x.startswith(k));r,a,b=dif(c,'Dnuc',W0);d=dec(r).capitalize();x,z=ic(r),ic(r,99)
    ax.plot(z,[i,i],color=B,lw=1.4,zorder=2,solid_capstyle='butt');ax.plot(x,[i,i],color=B,lw=5,zorder=3,solid_capstyle='round',alpha=.45);ax.scatter([r[0]],[i],s=80,color=B,zorder=4,edgecolor=BG,lw=1.5);ax.scatter([PR[k]],[i+.27],s=52,facecolor=BG,edgecolor=INK,lw=1.5,zorder=5,marker='D')
    ax.text(.2,i,f"{r[0]:.2f}".replace('.',',').replace('-','−'),va='center',fontsize=10.5,color=INK);ax.text(.33,i,d,va='center',fontsize=10,color=INK);ax.text(.63,i,f'{a} / {b}',va='center',fontsize=9.5,color=SEC)
for x,t_ in((.2,'dif.'),(.33,'según lo sellado'),(.63,'casos')): ax.text(x,-.72,t_,fontsize=9,color=SEC,weight='bold')
ax.text(-.14,4.62,'sin relevancia (±0,15)',fontsize=8.2,color=SEC,va='center')
ax.set_yticks(range(5));ax.set_yticklabels(NO.values(),fontsize=11,color=INK);ax.set_ylim(4.8,-.95);ax.set_xlim(-.82,.78);ax.set_xticks([-.75,-.6,-.45,-.3,-.15,0,.15]);ax.xaxis.set_major_formatter(lambda v,_:f'{v:.2f}'.replace('.',',').replace('-','−'))
ax.grid(axis='x',color='#e1e0d9',lw=.8,zorder=0);ax.tick_params(length=0,colors=SEC);ax.set_yticks(range(5));[l.set_color(INK) for l in ax.get_yticklabels()];[s.set_visible(False) for s in ax.spines.values()]
ax.set_xlabel('Diferencia de hueco en la franja central (anchos de signo; negativo = espacio más estrecho)',fontsize=9.5,color=SEC)
h=[plt.Line2D([],[],marker='o',ls='',color=B,ms=8),plt.Line2D([],[],color=B,lw=5,alpha=.45),plt.Line2D([],[],color=B,lw=1.4),plt.Line2D([],[],marker='D',ls='',mfc=BG,mec=INK,mew=1.5,ms=7)]
fig.legend(h,['12 folios nuevos','IC 95 %','IC 99 %','Predicción (8 folios previos)'],loc='upper left',bbox_to_anchor=(.175,.915),ncol=4,frameon=False,fontsize=9,labelcolor=SEC)
fig.text(.185,.94,'Ante k, l y a el espacio se estrecha, como se predijo',fontsize=13,color=INK,weight='bold');fig.subplots_adjust(left=.185,right=.985,top=.86,bottom=.115);fig.savefig('../contrastes_letra_siguiente.png',facecolor=BG)
