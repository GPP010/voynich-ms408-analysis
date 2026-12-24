"""Figura: mapa exploratorio de y| por letra siguiente, 20 folios."""
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from img_mapa import *
INK='#0b0b0b';SEC='#52514e';BG='#fcfcfb';CL={'Horca':('#2a78d6','ktpf','s'),'Asta, lazo o rasgo alto':('#1baf7a','lqdsr','D'),'Baja o redonda':('#eda100','oaCSy','o'),'Horca con banco':('#4a3aa7','TKPF','^')}
F=[f for f in pickle.load(open(D_+'mapa.pkl','rb')) if f[2]>=5];mo=next(f[0] for f in F if f[1]=='o');fig,ax=plt.subplots(figsize=(9.6,7.0),dpi=160);fig.patch.set_facecolor(BG);ax.set_facecolor(BG);ax.axvline(mo,color=SEC,lw=1,zorder=1)
for i,f in enumerate(F):
    c,_,mk=next(v for v in CL.values() if f[1] in v[1])
    if f[1]!='o':ax.plot(mo+ic(f[4]),[i,i],color=c,lw=2,zorder=2,solid_capstyle='round')
    ax.scatter([f[0]],[i],s=72,color=c,marker=mk,zorder=3,edgecolor=BG,lw=1.5);ax.text(1.99,i,f"{f[0]:.2f}".replace('.',','),va='center',fontsize=10,color=INK);ax.text(2.10,i,str(f[2]),va='center',fontsize=9.5,color=SEC)
ax.text(1.99,-.95,'media',fontsize=9,color=SEC,weight='bold');ax.text(2.10,-.95,'casos',fontsize=9,color=SEC,weight='bold')
ax.set_yticks(range(len(F)));ax.set_yticklabels(['y|'+NOM.get(f[1],f[1]) for f in F],fontsize=11);[l.set_color(INK) for l in ax.get_yticklabels()];ax.set_ylim(len(F)-.4,-1.3);ax.set_xlim(.8,2.2);ax.set_xticks([.8,1,1.2,1.4,1.6,1.8]);ax.xaxis.set_major_formatter(lambda v,_:f'{v:.1f}'.replace('.',','));ax.grid(axis='x',color='#e1e0d9',lw=.8,zorder=0);ax.tick_params(length=0,colors=SEC);[l.set_color(INK) for l in ax.get_yticklabels()];[s.set_visible(False) for s in ax.spines.values()]
ax.set_xlabel('Hueco medio en la franja central, en anchos de signo. Línea: IC 95 % de la diferencia con y|o',fontsize=9.5,color=SEC)
fig.legend([plt.Line2D([],[],marker=v[2],color=v[0],lw=2,ms=7) for v in CL.values()],list(CL),loc='upper left',bbox_to_anchor=(.075,.935),ncol=4,frameon=False,fontsize=9,labelcolor=SEC)
fig.text(.085,.953,'Exploratorio: k es el extremo estrecho y o el ancho; el resto se solapa',fontsize=12.5,color=INK,weight='bold');fig.subplots_adjust(left=.085,right=.985,top=.895,bottom=.08);fig.savefig('../mapa_y_letra_siguiente.png',facecolor=BG)
