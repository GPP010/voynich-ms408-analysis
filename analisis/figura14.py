"""Figuras de la seccion 14: matriz de huellas y mapa piezas / palabra entera (lee r41, r42, r43, r46, r49)."""
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from puntua14 import *
BG='#fcfcfb';INK='#0b0b0b';SUBT='#52514e'
CO=[('Naibbe\npublicada',('N0','lat')),('Naibbe\nencadenada\n(latín)',('N','lat')),('Naibbe\nencadenada\n(recetario)',('N','ita')),('Naibbe enc.\n+ baraja por\nsección',('Ns','lat')),('Rejilla\núnica',('R','-')),('Rejilla por\nsecciones',('Rs0','-')),('Rejilla por\nsecciones\n+ unión',('Rs','-')),('Barajado en\nla variedad',('V0','-')),('Barajado en\nla sección',('Vs','-'))]
HU=['1  Entropía y posiciones','2  Espacios y uniones','3  Inicio según lo anterior','4  Pares prohibidos','5  Cierre de renglón','6  Variedades A y B','7  Vocabulario por sección'];CL={'cumple':('#1c5cab','#ffffff'),'parcial':('#9ec5f4',INK),'falla':('#f0efec',SUBT)}
fig,ax=plt.subplots(figsize=(11.8,5.7),dpi=150);fig.patch.set_facecolor(BG)
for j,(n,q) in enumerate(CO):
    a=puntos(med(Z[(*q,False)]),T,R)[1];b=puntos(med(Z[(*q,True)]),T,R)[1];x=j+(.25 if j>3 else 0)+(.25 if j>6 else 0);ax.text(x+.48,-.15,n,ha='center',va='bottom',fontsize=8.8,color=INK)
    for i in range(1,8):
        v=ver(a[i]);f,c=CL[v];ax.add_patch(plt.Rectangle((x+.02,i-.97),.92,.92,color=f,lw=0));ax.text(x+.48,i-.58,v,ha='center',va='center',fontsize=9.5,color=c)
        if ver(b[i])!=v:ax.text(x+.48,i-.26,'capa: '+ver(b[i]),ha='center',va='center',fontsize=7.4,color=c)
    ax.text(x+.48,7.3,f'{tot(a):.2f}'.replace('.',','),ha='center',va='center',fontsize=10,color=INK,weight='bold')
for i,h in enumerate(HU):ax.text(-.12,i+.48,h,ha='right',va='center',fontsize=9.6,color=INK)
ax.text(-.12,7.3,'Total (máximo 7)',ha='right',va='center',fontsize=9.6,color=INK,weight='bold');ax.set_xlim(-2.75,9.6);ax.set_ylim(7.6,-1.15);ax.axis('off')
fig.text(.02,.95,'Naibbe encadenada gana a la rejilla, pero no a barajar el Voynich por secciones',fontsize=13,weight='bold',color=INK);fig.text(.02,.02,'Validación cruzada por pliegos, 8 semillas. «capa»: veredicto si se añade la capa de escriba común.',fontsize=8.4,color=SUBT)
fig.subplots_adjust(left=.01,right=.995,top=.95,bottom=.05);fig.savefig('../duelo_huellas.png',facecolor=BG);plt.close()
f=lambda p,s:float(re.search(p,s)[1]);num=r'([+-]?\d*\.?\d+)'
celso=[(f('Ip '+num,l),f(r'E '+num,l)) for l in open('r41.txt') if ' claro ' in l and 'distintos' in l]
rej=[(f('Ip '+num,l),f('E '+num,l)) for l in open('r42.txt') if 'rejilla 300' in l]
t=open('r46.txt').read().split('Exceso de palabras')[1].splitlines();par=lambda l:[tuple(map(float,x.split()[-3:-1])) for x in l.split('|')]
for l in t:
    if l.startswith('rejilla/secc. '):rej+=par(l)
nai=[p for l in t if l.startswith('Naibbe encadenada') for p in par(l)]
cla=[]
for l in open('r49.txt'):
    if "'seccion')" in l:z=list(map(float,l.split('Ip,E')[1].split()));cla+=[(z[0],z[1]),(z[2],z[3])]
voy=[(f('Ip '+num,l),f('E '+num,l)) for l in open('r43.txt') if 'dudosos=espacio tercios' in l][:2]
fig,ax=plt.subplots(figsize=(9.2,5.6),dpi=150);fig.patch.set_facecolor(BG);ax.set_facecolor(BG)
for P,c,m,lb in((celso,'#2a78d6','o','Libros distintos de Celso (texto con significado)'),(rej,'#1baf7a','s','Rejilla por secciones (sin mensaje)'),(nai,'#eda100','^','Naibbe encadenada, misma clave'),(cla,'#eda100','v','Naibbe encadenada, clave nueva en cada sección')):
    ax.scatter(*zip(*P),s=62,c=c if m!='v' else BG,marker=m,edgecolors=BG if m!='v' else c,linewidths=1.2 if m!='v' else 2,label=lb,zorder=3)
ax.scatter(*zip(*voy),s=130,c=INK,marker='D',edgecolors=BG,linewidths=1.5,label='Voynich',zorder=4)
for (x,y),n in zip(voy,('A: Botánica / Farmacéutica','B: Botánica / Balnearia')):ax.annotate('Voynich '+n,(x,y),xytext=(9,-13) if n[0]=='A' else (10,6),textcoords='offset points',fontsize=9,color=INK)
ax.axhline(0,color='#c9c8c3',lw=1,zorder=1);ax.set_xlabel('Lo que dicen las piezas sobre la sección (bits por palabra)',color=SUBT);ax.set_ylabel('Lo que añade la palabra entera (bits por palabra)',color=SUBT)
co=plt.FuncFormatter(lambda v,_:f'{v:.2f}'.replace('.',','));ax.xaxis.set_major_formatter(co);ax.yaxis.set_major_formatter(co);ax.grid(color='#e9e8e4',lw=.7);ax.set_axisbelow(True);[s.set_visible(False) for s in ax.spines.values()];ax.tick_params(colors=SUBT,length=0);ax.set_ylim(-.006,.078)
ax.legend(frameon=False,fontsize=8.8,loc='upper left',labelcolor=INK);fig.text(.02,.955,'En el Voynich, el cambio de sección está casi todo en las piezas',fontsize=13,weight='bold',color=INK);fig.subplots_adjust(left=.085,right=.98,top=.93,bottom=.1);fig.savefig('../piezas_o_palabras.png',facecolor=BG);print(voy,len(celso),len(rej),nai,cla)
