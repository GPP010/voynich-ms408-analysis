"""Figuras de la seccion 15 (lee intermedios/notas15.pkl, r41, r42, r46, r50, r52, r54)."""
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt,pickle
from salto15 import *
BG='#fcfcfb';INK='#0b0b0b';SUBT='#52514e';AZ='#2a78d6';VE='#1baf7a';AM='#eda100';N=pickle.load(open('intermedios/notas15.pkl','rb'))
co=plt.FuncFormatter(lambda v,_:f'{v:.2f}'.replace('.',',').replace('-','−'));co1=plt.FuncFormatter(lambda v,_:f'{v:.1f}'.replace('.',',').replace('-','−'))
def lim(ax):[s.set_visible(False) for s in ax.spines.values()];ax.tick_params(colors=SUBT,length=0);ax.set_axisbelow(True);ax.set_facecolor(BG)
A=sorted(N['A'],key=lambda t:t[3]);fig,ax=plt.subplots(figsize=(11.4,5.4),dpi=150);fig.patch.set_facecolor(BG);lim(ax)
x=0;X_=[];pc=None;lab=[]
for t in A:
    if t[1]!=pc:
        x+=0 if pc is None else 1.4;lab.append([x,x,t[1]]);pc=t[1]
    X_.append(x);lab[-1][1]=x;x+=1
for a,b,q in lab:ax.axvspan(a-.6,b+.6,color='#f0efec',lw=0,zorder=0);ax.text((a+b)/2,-1.42,q,ha='center',fontsize=10,color=SUBT)
for y,tx in((0,'Como la Botánica de A–G'),(1,'Como Farmacéutica')):ax.axhline(y,color='#b9b8b2',lw=1,zorder=1)
for s,c,m,l in(('H1',AZ,'o','Folio de Botánica'),('P1',AM,'s','Folio de Farmacéutica')):k=[i for i,t in enumerate(A) if t[2]==s];ax.scatter([X_[i] for i in k],[A[i][4] for i in k],s=[18+.32*A[i][5] for i in k],c=c,marker=m,edgecolors=BG,linewidths=1,zorder=3,label=l)
tar=[i for i,t in enumerate(A) if t[2]=='H1' and t[1] in 'OQ']
for i in tar:ax.annotate(A[i][0],(X_[i],A[i][4]),xytext=(0,-17) if A[i][0] in('f93','f87') else (0,10),textcoords='offset points',ha='center',fontsize=8.6,color=INK)
ax.set_ylim(-1.5,2.05);ax.set_xlim(-1.2,x+.4);ax.yaxis.set_major_formatter(co1);ax.set_xticks([]);ax.set_ylabel('Parecido de las piezas (0 = Botánica A–G, 1 = Farmacéutica)',color=SUBT);ax.set_xlabel('Cuadernos en orden de encuadernación; un punto por folio, tamaño según sus palabras',color=SUBT)
h=ax.legend(frameon=False,fontsize=9.4,loc='upper left',ncol=2,labelcolor=INK)
for q in h.legend_handles if hasattr(h,'legend_handles') else h.legendHandles:q.set_sizes([60])
fig.text(.015,.95,'La Botánica encuadernada junto a Farmacéutica usa las piezas de Farmacéutica',fontsize=13,weight='bold',color=INK);fig.subplots_adjust(left=.075,right=.99,top=.925,bottom=.07);fig.savefig('../deriva_o_salto.png',facecolor=BG);plt.close()
# plano
nu=r'([+-]?\d*\.?\d+)';g=lambda l:(float(re.search('Ip '+nu,l)[1]),float(re.search('E '+nu,l)[1]))
mis=[g(l) for l in open('r50.txt') if 'mismo libro' in l];otr=[g(l) for l in open('r50.txt') if 'otro libro' in l]
nai=[(l[:1],l,g(l)) for f in('r52.txt','r54.txt') for l in open(f) if re.match('[AB] mano',l)]
P={n:(a,b) for n,a,b,_,_ in N['plano']};fig,ax=plt.subplots(figsize=(10.4,6.2),dpi=150);fig.patch.set_facecolor(BG);lim(ax);ax.grid(color='#e9e8e4',lw=.7);ax.axhline(0,color='#c9c8c3',lw=1,zorder=1)
ax.scatter(*zip(*otr),s=60,c=AZ,edgecolors=BG,zorder=3,label='Celso, libros distintos');ax.scatter(*zip(*mis),s=54,facecolors=BG,edgecolors=AZ,linewidths=1.8,zorder=3,label='Celso, principio y final del mismo libro')
for v,ls in(('A','-'),('B','--')):
    s=[z for a,l,z in nai if a==v and any(q in l for q in(' igual ','28 de 78','36 de 78','44 de 78'))];s=sorted(s);ax.plot(*zip(*s),color=AM,lw=2,ls=ls,marker='^',ms=7,mec=BG,zorder=2,label=f'Naibbe encadenada, baraja cada vez más distinta (molde {v})')
D1=[('Botanica A / Farmaceutica','A: Botánica / Farmacéutica',(8,-13)),('Botanica B / Balnearia','B: Botánica / Balnearia',(9,4)),('Botanica A, cuadernos A-G / O y Q','A: Botánica A–G / Botánica O y Q',(9,5))];D2=[('Botanica A, primera / segunda mitad','Botánica A',(0,0)),('Balnearia, 1.a / 2.a mitad','Balnearia',(0,0)),('Recetas, 1.a / 2.a mitad','Recetas',(0,0)),('Botanica B, D-E / F-G','Botánica B',(0,0))]
ax.scatter(*zip(*[P[k] for k,_,_ in D1]),s=120,c=INK,marker='D',edgecolors=BG,linewidths=1.4,zorder=5,label='Voynich, entre bloques');ax.scatter(*zip(*[P[k] for k,_,_ in D2]),s=80,facecolors=BG,marker='D',edgecolors=INK,linewidths=1.8,zorder=5,label='Voynich, dos mitades de la misma sección')
for k,n,o in D1:ax.annotate(n,P[k],xytext=o,textcoords='offset points',fontsize=8.8,color=INK,ha='left' if o[0]>0 else 'right')
ax.xaxis.set_major_formatter(co);ax.yaxis.set_major_formatter(co);ax.set_ylim(-.0075,.056);ax.set_xlim(-.06,.2);ax.set_xlabel('Lo que dicen las piezas sobre el grupo (bits por palabra)',color=SUBT);ax.set_ylabel('Lo que añade la palabra entera (bits por palabra)',color=SUBT);ax.legend(frameon=False,fontsize=8.7,loc='upper left',labelcolor=INK)
fig.text(.02,.955,'Dentro de cada sección no hay cambio; el de A aparece también sin cambiar de dibujo',fontsize=13,weight='bold',color=INK);fig.subplots_adjust(left=.08,right=.985,top=.935,bottom=.085);fig.savefig('../piezas_o_palabras_15.png',facecolor=BG)
