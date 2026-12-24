"""Seccion 30: que sale frente al azar, y que efecto se habria visto"""
import json,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
plt.rcParams.update({'font.family':'Helvetica','font.size':10,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#0b0b0b','figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','savefig.facecolor':'#fcfcfb'})
N='#0b0b0b';G='#52514e';A='#2a78d6';V='#1baf7a';D=json.load(open('post30.json'))
F=[('Color del agua\n19 páginas de Balnearia','agua','p 0,88',13,20),('Anillo interior o exterior\n293 rótulos del Zodíaco','anillo','p 0,086',28,38),('Tocado de la ninfa\n239 rótulos, exploratoria','tocado','p 0,29',49,61),('Escena del dibujo\n18 páginas de Balnearia',None,'no medible: 36 repartos posibles, hacían falta 240',0,0),('Ninfa dentro de una tina\n292 rótulos',None,'no medible: solo una ninfa se aparta de su anillo',0,0)]
f,(a,b)=plt.subplots(1,2,figsize=(12.4,5.2),sharey=True,gridspec_kw={'width_ratios':[1.15,1]});f.subplots_adjust(left=.18,right=.975,top=.72,bottom=.13,wspace=.08)
for i,(n,k,t,w,h) in enumerate(F):
    y=len(F)-1-i
    if k:
        q=D[k]['q'];a.plot([q[0],q[2]],[y,y],color='#d9d8d3',lw=13,solid_capstyle='butt',zorder=1);a.plot([q[3]]*2,[y-.3,y+.3],color=N,lw=2,zorder=2);a.scatter(D[k]['obs'],y,s=85,color=A,edgecolor='#fcfcfb',lw=2,zorder=3);a.text(D[k]['obs'],y+.24,t,ha='center',color=N)
        b.barh(y+.17,w,.28,color=A);b.barh(y-.17,h,.28,color=V);b.text(w+1,y+.17,f'{w} %',va='center');b.text(h+1,y-.17,f'{h} %',va='center')
    else:a.text(-1.2,y,t,va='center',color=G,style='italic')
a.set_yticks(range(len(F)-1,-1,-1));a.set_yticklabels([x[0] for x in F]);a.set_ylim(-.6,len(F)-.4);a.set_xlim(-1.35,3.6);b.set_xlim(0,72)
a.xaxis.set_major_formatter(FuncFormatter(lambda t,_:f'{t:g}'.replace('-','−')));b.xaxis.set_major_formatter(FuncFormatter(lambda t,_:f'{t:g} %'))
a.set_title('Lo que sale',fontsize=12,loc='left',weight='bold',pad=10);b.set_title('El efecto que habríamos visto 8 de cada 10 veces',fontsize=12,loc='left',weight='bold',pad=10)
a.set_xlabel('Parecido de vocabulario dentro de cada clase, en desviaciones');b.set_xlabel('Parte de las palabras que tendría que depender del dibujo')
for x in(a,b):
    for s in('top','right','left'):x.spines[s].set_visible(False)
    x.spines['bottom'].set_color('#c9c8c3');x.tick_params(length=0);x.grid(axis='x',color='#e8e7e3',lw=.8);x.set_axisbelow(True)
L=plt.Line2D;f.legend([L([],[],marker='o',ls='',ms=8,color=A),L([],[],color='#d9d8d3',lw=9),L([],[],color=N,lw=2)],['Voynich','azar','corte sellado (p 0,0125)'],loc='upper left',bbox_to_anchor=(.17,.90),ncol=3,frameon=False)
f.legend([plt.Rectangle((0,0),1,1,color=A),plt.Rectangle((0,0),1,1,color=V)],['palabras propias de cada clase','comienzos propios'],loc='upper left',bbox_to_anchor=(.585,.90),ncol=2,frameon=False)
f.text(.015,.97,'Ningún rasgo medido de los dibujos se nota en el texto, y dos no se han podido medir',fontsize=14,weight='bold',va='top');f.savefig('../texto_y_dibujos.png',dpi=160)
