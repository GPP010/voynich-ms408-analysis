"""Seccion 31: cuantas veces se detecta el mensaje segun el tamano del texto (r178, r179 y r180, por hoja)"""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter,NullLocator
plt.rcParams.update({'font.family':'Helvetica','font.size':11,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#52514e','figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','savefig.facecolor':'#fcfcfb'})
G='#52514e';D=[('Celso cifrado (Naibbe)','#eda100',[(9,20),(19,22),(18,18)],(1.93,93,'right')),('S2, con mensaje','#1baf7a',[(5,20),(14,22),(16,16)],(2.1,58,'left')),('S1, sin mensaje','#2a78d6',[(1,12),(2,18),(4,17)],(2.1,4,'left'))]
f,a=plt.subplots(figsize=(9.6,5.4));f.subplots_adjust(left=.09,right=.97,top=.80,bottom=.13);X=[1,2,4]
a.axhline(80,color='#0b0b0b',lw=1.4);a.text(4.3,81.5,'puerta sellada, 80 %',ha='right',va='bottom');a.axvline(1.14,color='#c9c8c3',lw=1.4);a.text(1.16,25,'todo el texto\nde la variedad B',color=G,va='top')
for n,c,v,(x,y,h) in D:
    y_=[100*p/q for p,q in v];a.plot(X,y_,color=c,lw=2,zorder=3);a.scatter(X,y_,s=75,color=c,edgecolor='#fcfcfb',lw=2,zorder=4);a.text(x,y,n,ha=h,va='center',weight='bold')
    for xx,yy,(p,q) in zip(X,y_,v):
        if xx==1:a.text(.965,yy,f'{p}/{q}',ha='right',va='center',color=G)
a.set_xscale('log');a.set_xticks(X);a.set_xticklabels(['como el Voynich\n(dos manos)','2 veces','4 veces']);a.xaxis.set_minor_locator(NullLocator());a.set_xlim(.85,4.4);a.set_ylim(-2,106);a.yaxis.set_major_formatter(FuncFormatter(lambda t,_:f'{t:g} %'));a.set_xlabel('Cantidad de texto')
for s in('top','right','left'):a.spines[s].set_visible(False)
a.spines['bottom'].set_color('#c9c8c3');a.tick_params(length=0);a.grid(axis='y',color='#e8e7e3',lw=.8);a.set_axisbelow(True)
f.text(.015,.965,'El Voynich es demasiado corto para la prueba de tres palabras',fontsize=14,weight='bold',va='top');f.text(.015,.895,'Textos en los que la prueba detecta que la primera palabra ayuda a predecir la tercera',color=G,va='top');f.savefig('tres_palabras.png' if __import__('os').path.exists('informe_voynich.md') else '../tres_palabras.png',dpi=160)
