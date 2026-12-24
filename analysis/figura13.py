"""Tabla-figura: huella x modelo (puntuacion del protocolo sellado, reserva; en la huella 7 se anota la correccion posterior)."""
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from explora13 import *
R=ref();I=informativas(R);O=pickle.load(open(INT+'res13.pkl','rb'))['O']
CO=[('Voynich\n(ajuste)',None),('A1 Naibbe\noriginal',('A1','ita')),('A2 verbosa\nsin Voynich',('A2','ita')),('B sílabas\nitaliano',('B','ita')),('C sin vocales\nitaliano',('C','ita')),('D1 Timm\noriginal',('D1','-')),('D2 autocita\npropia',('D2','-')),('D3 rejilla',('D3','-')),('Palabras\nbarajadas',('barajado','-'))]
HU=['1  Entropía y posiciones','2  Espacios y uniones','3  Inicio según lo anterior','4  Pares prohibidos','5  Cierre de renglón','6  Variedades A y B','7  Vocabulario por sección'];CL={'cumple':('#1c5cab','#ffffff'),'parcial':('#9ec5f4','#0b0b0b'),'falla':('#f0efec','#52514e')}
fig,ax=plt.subplots(figsize=(11.4,5.3),dpi=150);fig.patch.set_facecolor('#fcfcfb');ax.set_facecolor('#fcfcfb')
for j,(n,q) in enumerate(CO):
    a=puntua(R['V']['aj','espacio'],R,'re')[1] if q is None else O[q[0],q[1],False][2];b=None if q is None else O[q[0],q[1],True][2];cc=None if q is None else corr(O[q[0],q[1],False][0],R,I);x=j+(.25 if j else 0)+(.25 if j==8 else 0)
    ax.text(x+.48,-.18,n,ha='center',va='bottom',fontsize=8.8,color='#0b0b0b')
    for i in range(1,8):
        v=ver(a[i]);f,c=CL[v];ax.add_patch(plt.Rectangle((x+.02,i-1+.03),.92,.92,color=f,lw=0));ax.text(x+.48,i-1+.42,v,ha='center',va='center',fontsize=9.5,color=c)
        if cc and i==7 and ver(cc[7])!=v:ax.text(x+.48,i-1+.74,'corregido: '+ver(cc[7]),ha='center',va='center',fontsize=7.4,color=c)
        elif b and ver(b[i])!=v:ax.text(x+.48,i-1+.74,'capa: '+ver(b[i]),ha='center',va='center',fontsize=7.4,color=c)
for i,h in enumerate(HU):ax.text(-.12,i+.48,h,ha='right',va='center',fontsize=9.6,color='#0b0b0b')
ax.set_xlim(-2.75,9.6);ax.set_ylim(7.05,-.95);ax.axis('off');fig.text(.02,.95,'Ningún modelo reproduce las siete huellas a la vez, y ninguno la tercera',fontsize=13,weight='bold',color='#0b0b0b');fig.text(.02,.022,'Pliegos reservados. «capa»: con una capa de escriba común a todos. «corregido»: sin una medida que en B no distingue nada. A1, D1–D3 y las barajadas parten del Voynich.',fontsize=8.3,color='#52514e')
fig.subplots_adjust(left=.01,right=.995,top=.93,bottom=.055);fig.savefig('../huellas_modelos.png',facecolor='#fcfcfb')
for h in range(1,8):print(h,[ver(O[q[0],q[1],False][2][h])+'/'+ver(O[q[0],q[1],True][2][h]) for _,q in CO if q])
