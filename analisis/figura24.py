"""Seccion 24: grafica. Arriba, total de 9 en diez repartos de hojas nuevos. Abajo, el desempate entre distancia y parejas habituales."""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,pickle,re,numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12});TI,SE,FO,AZ,VE,GR='#0b0b0b','#52514e','#fcfcfb','#2a78d6','#1baf7a','#8f8e88'
TIT1='Las reglas nuevas suben el modelo de 8,35 a 8,80 de 9, sin llegar a cerrarlo';res=pickle.load(open('intermedios/tab24.pkl','rb'));c=lambda x,d=2:f'{x+0.:.{d}f}'.replace('-0.00','0.00').replace('.',',').replace('-','−')
fig=plt.figure(figsize=(12.4,9.8),facecolor=FO);a=fig.add_axes([.33,.53,.585,.33]);b=fig.add_axes([.33,.09,.585,.27])
for x in(a,b):x.set_facecolor(FO);[x.spines[k].set_visible(False) for k in('top','right','left')];x.spines['bottom'].set_color('#b9b8b2');x.tick_params(length=0,colors=TI);x.grid(axis='x',color='#e6e5e0',lw=1);x.set_axisbelow(True)
N=[('antes','Modelo de la sección 22',GR),('abc','+ comienzo, cierre y uniones evitadas',AZ),('abcd','+ enlace con apoyo interno (principal)',AZ),('abd','El principal, sin uniones evitadas',AZ),('baraj','Palabras reales barajadas,\ncon las mismas reglas',GR)]
for i,(k,n,co) in enumerate(N):
    t=res[k][0];y=-i;j=np.zeros(len(t))
    for v in set(t.round(2)):I=np.where(t.round(2)==v)[0];j[I]=(np.arange(len(I))-(len(I)-1)/2)*.11
    a.plot(t,y+j,'o',ms=8,color=co,mec=FO,mew=1);a.plot([t.mean()]*2,[y-.38,y+.38],color=TI,lw=2.4);a.text(9.13,y,c(t.mean()),va='center',ha='left',weight='bold',fontsize=13)
a.axvline(9,color=TI,lw=1.2);a.set_ylim(-4.6,.6);a.set_xlim(7.3,9.05);a.set_yticks([-i for i in range(5)]);a.set_yticklabels([n for _,n,_ in N]);a.set_xticks([7.5,8,8.5,9]);a.set_xticklabels(['7,5','8','8,5','9'])
fig.text(.03,.965,TIT1,fontsize=16.5,weight='bold',color=TI);fig.text(.03,.932,'Pruebas cumplidas, de 9. Cada punto, un reparto de hojas nuevo; raya negra y número, la media.',fontsize=11.5,color=SE)
L=open('r120.txt').read();R=[]
for k,n in(('TODO (decide)','Todos los espacios (decide)'),('B  ','Currier B'),('sin el sitio','Sin contar el sitio en el renglón'),('con dudosos','Con los espacios dudosos')):m=re.search(re.escape(k)+r'.*?previsto (-?[\d.]+) \((-?[\d.]+) a (-?[\d.]+)\)',L);R.append((n,*map(float,m.groups()),AZ))
R=[('Con el hueco real (sección 23)',-.66,-.88,-.37,VE)]+R
for i,(n,m,l,h,co) in enumerate(R):b.plot([l,h],[-i,-i],color=co,lw=2.8,solid_capstyle='round');b.plot(m,-i,'o' if i else 'D',ms=10,color=co,mec=FO,mew=2,zorder=3);b.text(.8,-i,c(m),va='center',ha='left')
b.axvline(0,color=TI,lw=1.2);b.axvline(-.6,color=TI,lw=1.2,ls=(0,(4,3)));b.set_ylim(-4.6,.9);b.set_xlim(-1.05,.78);b.set_yticks([-i for i in range(5)]);b.set_yticklabels([r[0] for r in R]);b.set_xticks([-1,-.6,0,.5]);b.set_xticklabels(['−1','−0,6\nsi es la distancia','0\nsi son parejas habituales','0,5'])
fig.text(.03,.445,'Con el hueco que tocaría por la compresión del renglón, no se ve que el enlace baje',fontsize=15,weight='bold');fig.text(.03,.413,'Cambio de la fuerza del enlace por cada ancho de signo más de hueco. Raya: intervalo del 95 %.',fontsize=11.5,color=SE)
plt.savefig('../tres_reglas_y_desempate.png',dpi=140,facecolor=FO)
