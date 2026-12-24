"""Seccion 28: figura de las rimas"""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import sys
from rimas28 import *
plt.rcParams.update({'font.family':'Helvetica','font.size':10,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#0b0b0b','figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','savefig.facecolor':'#fcfcfb'})
N='#0b0b0b';G='#52514e';AZ='#2a78d6';VE='#1baf7a';me=lambda x,_=0:f'{x:+g}'.replace('.',',').replace('-','−') if x else '0'
def limpia(a,eje):
    for s in('top','right','left') if eje=='x' else('top','right'):a.spines[s].set_visible(False)
    for s in a.spines.values():s.set_color('#c9c8c3')
    a.tick_params(length=0);a.grid(axis=eje,color='#e8e7e3',lw=.8);a.set_axisbelow(True)
H=pickle.load(open(INT+'rim28v.pkl','rb'));C=pickle.load(open(INT+'rim28c.pkl','rb'));pc=lambda l:100*(2**np.asarray(l)-1)
f,ax=plt.subplots(1,3,figsize=(14,5.6),gridspec_kw=dict(width_ratios=[1.15,1,1]));f.subplots_adjust(left=.175,right=.985,top=.76,bottom=.13,wspace=.16)
a=ax[0];limpia(a,'x');a.axvline(0,color=G,lw=1);F=[('A, todo','A'),('  botánica, mano 1','A, botanica (mano 1)'),('  botánica y farmacia, mano 1','A, botanica y farmacia (mano 1)'),('B, todo','B'),('  botánica, mano 2','B, botanica (mano 2)'),('  balnearia, mano 2','B, balnearia (mano 2)'),('  estrellas, mano 3','B, estrellas (mano 3)')]
for i,(n,g) in enumerate(F):
    x,q=fila(H,g);Y=len(F)-1-i
    for k,dy,m in((0,.15,1),(1,-.15,0)):a.plot(pc(q[:,k]),[Y+dy]*2,color=N if m else '#9a9992',lw=2.4,solid_capstyle='round');a.scatter([pc(x[k])],[Y+dy],s=62,color=N if m else '#fcfcfb',ec=N if m else '#7d7c76',lw=1.8,zorder=3)
xc=[np.mean([pc(razon(suma(h),v,z,[1])) for (m,v_,s),h in C if m in('celso','cocina') and v_==v]) for v in 'AB' for z in(0,2)];a.axvspan(min(xc),max(xc),color=VE,alpha=.25,lw=0);a.text(np.mean(xc),len(F)-.42,'latín, dentro\ny al saltar',ha='center',va='bottom',fontsize=9,color=G)
a.set_yticks(range(len(F)-1,-1,-1));a.set_yticklabels([n for n,_ in F],ha='left');a.tick_params(axis='y',pad=160);a.set_ylim(-.5,len(F)-.45);a.set_xlim(-55,65);a.xaxis.set_major_formatter(FuncFormatter(lambda t,_:me(t)+' %'));a.set_xlabel('Rimas de más o de menos, a una palabra')
for a,v in zip(ax[1:],'AB'):
    limpia(a,'y');a.axhline(0,color=G,lw=1);o=suma(H);X=np.arange(1,7);y=[razon(o,v,0,[d]) for d in X];q=np.percentile(remuestra(H,lambda o:[razon(o,v,0,[d]) for d in X],1000),[2.5,97.5],0)
    for ms,c in((('celso','cocina'),VE),(('S1',),AZ)):D=np.mean([pc([razon(suma(h),v,0,[d]) for d in X]) for (m,v_,s),h in C if m in ms and v_==v],0);a.plot(X,D,color=c,lw=2)
    a.fill_between(X,pc(q[0]),pc(q[1]),color=N,alpha=.12,lw=0);a.plot(X,pc(y),color=N,lw=2.4,marker='o',ms=6,mec='#fcfcfb');a.set_ylim(-15,75);a.set_title(f'Currier {v}, dentro del renglón',fontsize=11,loc='left');a.set_xlabel('Distancia en palabras');a.yaxis.set_major_formatter(FuncFormatter(lambda t,_:me(t)+' %'))
ax[2].set_yticklabels([])
f.legend([plt.Line2D([],[],color=N,lw=2.4,marker='o'),plt.Line2D([],[],color='#7d7c76',lw=2.4,marker='o',mfc='#fcfcfb',mew=1.8),plt.Line2D([],[],color=VE,lw=2),plt.Line2D([],[],color=AZ,lw=2)],['Voynich, dentro del renglón','Voynich, al saltar de renglón','Latín en claro (Celso y recetario)','Modelo sin mensaje de la sección 27'],loc='upper left',bbox_to_anchor=(.01,.92),ncol=4,frameon=False)
f.text(.015,.975,'Las rimas del Voynich se cortan al saltar de renglón; las del latín no',fontsize=14,weight='bold',va='top');f.savefig('../rimas_salto.png',dpi=160)
