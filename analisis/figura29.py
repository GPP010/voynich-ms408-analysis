"""Seccion 29: figura de las tres preguntas"""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from manos29 import *
plt.rcParams.update({'font.family':'Helvetica','font.size':10,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#0b0b0b','figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','savefig.facecolor':'#fcfcfb'})
N='#0b0b0b';G='#52514e';Z=pickle.load(open(INT+'manos29c.pkl','rb'));V=pickle.load(open(INT+'manos29v.pkl','rb'))['manos',None]
M=[('S1','S1, sin mensaje','#2a78d6'),('timm','Autocopia de Timm','#2a78d6'),('S2d','S2 desordenado','#eda100'),('S2','S2, con mensaje','#1baf7a'),('nbc','Celso cifrado (Naibbe)','#0f7a53'),('celso','Celso en claro','#0f7a53')]
f,ax=plt.subplots(1,3,figsize=(12.4,4.9),sharey=True);f.subplots_adjust(left=.155,right=.985,top=.70,bottom=.13,wspace=.07);g=np.random.default_rng(3);b=lambda o,q:sum(o[q]['g'])/sum(o['n'])*1000
for a,q,t in zip(ax,(('1',PRI),'2','3'),('1. Las familias','2. Las parejas concretas','3. El sentido')):
    x=b(V,q);p=V[q]['p'];s='SÍ' if si(V[q]) else 'NO';a.axvline(0,color='#c9c8c3',lw=1);a.axvline(x,color=N,lw=2.2)
    for j,(m,n,c) in enumerate(M):
        X=np.array([b(o,q) for k,o in Z if k[0]==m]);Y=len(M)-1-j;a.scatter(X,Y+g.uniform(-.2,.2,len(X)),s=18,color=c,alpha=.45,lw=0);a.plot([X.mean()]*2,[Y-.32,Y+.32],color=c,lw=3,solid_capstyle='round')
    a.set_title(f'{t}: {s}',fontsize=12,loc='left',weight='bold',pad=22);a.text(0,1.035,f'Voynich {x:.1f}, z {V[q]["z"]:+.1f}'.replace('.',','),transform=a.transAxes,color=G);a.set_yticks(range(len(M)-1,-1,-1));a.set_yticklabels([n for _,n,_ in M]);a.set_ylim(-.6,len(M)-.4);a.xaxis.set_major_formatter(FuncFormatter(lambda t,_:f'{t:g}'.replace('-','−')))
    for s in('top','right','left'):a.spines[s].set_visible(False)
    a.spines['bottom'].set_color('#c9c8c3');a.tick_params(length=0);a.grid(axis='x',color='#e8e7e3',lw=.8);a.set_axisbelow(True)
f.text(.57,.02,'Bits ganados por cada 1.000 parejas al predecir una mano con la otra (0 es puro azar; cada panel tiene su escala)',ha='center',color=G)
f.legend([plt.Line2D([],[],color=N,lw=2.2),plt.Line2D([],[],marker='o',ls='',ms=5,color=G,alpha=.5),plt.Line2D([],[],color=G,lw=3)],['Voynich','un texto','media'],loc='upper left',bbox_to_anchor=(.01,.915),ncol=3,frameon=False);f.text(.015,.97,'Una mano predice las familias y las parejas de la otra; el sentido no llega al corte',fontsize=14,weight='bold',va='top');f.savefig('../manos_cruzadas.png',dpi=160)
